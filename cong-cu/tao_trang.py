#!/usr/bin/env python3
"""Tạo các trang tĩnh của cổng từ cong-cu/du-lieu.json.
Chạy: python3 cong-cu/tao_trang.py (từ thư mục gốc của kho)."""
import json, html, pathlib, random, re
G = pathlib.Path(__file__).resolve().parent.parent
D = json.loads((G / "cong-cu" / "du-lieu.json").read_text(encoding="utf-8"))
e = html.escape
PHONG = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&display=swap" rel="stylesheet">')
KY_HIEU = {"10": "10", "11": "11", "12": "12", "hsg": "HSG", "thi": "THI", "lab": "LAB", "english": "ENG"}


def doc_bai(lop): return [json.loads(f.read_text(encoding="utf-8")) for f in sorted((G / "cong-cu" / f"sinh{lop}").glob("bai-*.json"))]
def doc_thu_muc(t): return sorted((json.loads(f.read_text(encoding="utf-8")) for f in (G / "cong-cu" / t).glob("bai-*.json")), key=lambda b: b["so"])
BAI = {"10": doc_bai("10"), "11": doc_bai("11"), "cong-nghe": doc_thu_muc("cong-nghe-12")}
# Mỗi khu có bài học: (tên môn, nhãn quay lại, tiêu đề danh sách, cụm đếm bài, tên sách)
MON = {"10": ("Sinh học 10", "Lớp 10", "Bài học học kì II", "bài học kì II", "SGK Kết nối tri thức"),
       "11": ("Sinh học 11", "Lớp 11", "Bài học học kì II", "bài học kì II", "SGK Kết nối tri thức"),
       "cong-nghe": ("Công nghệ 12", "Công nghệ 12", "Kiến thức nền theo từng bài", "bài kiến thức nền", "SGK Công nghệ 12 Lâm nghiệp – Thuỷ sản (Kết nối tri thức)")}
MOC = {"cong-nghe": {}, "10": {20: "Tuần 26: ôn tập và kiểm tra giữa học kì II.", 25: "Tuần 35: kiểm tra cuối học kì II."}}
GHI_LOP = {"10": "Sách Kết nối tri thức với cuộc sống. Chỉ gồm các bài lí thuyết; các bài thực hành (Bài 18, 23) học trên lớp. Lịch ghi theo từng nhóm lớp.",
           "cong-nghe": "Tóm tắt theo sách Công nghệ 12 – Lâm nghiệp – Thuỷ sản, bộ Kết nối tri thức với cuộc sống. Mỗi bài có câu tự kiểm tra và câu hỏi vận dụng. Sau khi học, em làm đề ở mục Luyện đề bên dưới.",
           "11": "Sách Kết nối tri thức với cuộc sống. Chỉ gồm các bài lí thuyết; các bài thực hành (Bài 21, 23, 26) học trên lớp."}
def lich(b): return b.get("lich") or ([f'Tuần {b["tuan"]}'] if b.get("tuan") else [])
MOC["11"] = {20: "Tuần 26: ôn tập và kiểm tra giữa học kì II (tiết 51–52).", 29: "Tuần 35: ôn tập và kiểm tra cuối học kì II (tiết 69–70)."}

def S(d): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
BT = {
 "10": S('<ellipse cx="12" cy="12" rx="9" ry="7.5"/><circle cx="10" cy="11.5" r="3"/><path d="M16 9.5c1 .6 1 1.6 0 2.2M15.5 15h.01M7 16h.01"/>'),
 "11": S('<path d="M5 19c0-8 5-13 14-14 0 9-5 14-14 14Z"/><path d="M5 19c3-5 6-8 10-10M9 14h4M11 11V8"/>'),
 "12": S('<path d="M7 3c0 5 10 5 10 9s-10 4-10 9M17 3c0 5-10 5-10 9s10 4 10 9M8.5 6h7M8.5 18h7M9 12h6"/>'),
 "hsg": S('<path d="M8 4h8v5a4 4 0 0 1-8 0V4ZM8 6H5c0 3 1.5 4 3 4M16 6h3c0 3-1.5 4-3 4M12 13v4M8.5 20h7M10 17h4"/>'),
 "thi": S('<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V3h6v1M8.5 10l1.5 1.5L12.5 9M8.5 15.5l1.5 1.5 2.5-2.5M15 10.5h1.5M15 16h1.5"/>'),
 "lab": S('<path d="M9.5 3h5M10.5 3v6L5.5 18a2 2 0 0 0 1.8 3h9.4a2 2 0 0 0 1.8-3l-5-9V3M8 15h8"/>'),
 "english": S('<path d="M4 6a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-6l-4 4v-4H6a2 2 0 0 1-2-2V6Z"/><path d="M9 12l1.5-4 1.5 4M9.5 11h2M14.5 8v4M14.5 10c1.5-1 2.5 0 2.5 1"/>'),
 "cong-nghe": S('<path d="M12 21V11M12 11l-5 3M12 11l5 3M12 3l6 8H6l6-8Z"/><path d="M3 19c1.5-1.5 3-1.5 4.5 0M16.5 19c1.5-1.5 3-1.5 4.5 0"/>'),
 "muc": S('<path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.3 6-5.4-3.1-5.4 3.1 1.3-6L3.4 9.3l6-.7L12 3Z"/>'),
 "sach": S('<path d="M4 5a2 2 0 0 1 2-2h5v17H6a2 2 0 0 0-2 2V5ZM20 5a2 2 0 0 0-2-2h-5v17h5a2 2 0 0 1 2 2V5Z"/>'),
 "khoa": S('<circle cx="8" cy="12" r="4"/><path d="M12 12h9M17 12v3M20 12v2"/>'),
 "hoi": S('<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.6 2.2c-.7.4-1.1 1-1.1 1.8M12 17h.01"/>'),
 "but": S('<path d="M4 20l1-4L16 5l3 3L8 19l-4 1ZM14 7l3 3"/>'),
}

def dem(ma):
    return [h for h in D["hoc_lieu"] if ma in h["muc"]]

def dau(goc, hien=""):
    nav = "".join(
        f'<a href="{goc}{m["ma"]}/"{" aria-current=\"page\"" if m["ma"] == hien else ""}>{e(m["ten"])}</a>'
        for m in D["muc"])
    return (f'<a class="bo-qua" href="#noi-dung">Bỏ qua điều hướng</a>'
            f'<header class="dau"><div class="khung"><a class="ten-cong" href="{goc}"><img src="{goc}assets/bieu-tuong.svg" alt="" width="34" height="34">'
            f'<b>Sinh học <span>Thầy Hai</span></b></a>'
            f'<nav aria-label="Các khu học tập">{nav}</nav></div></header>')

CHAN = ('<footer class="chan"><div class="khung"><p><b>Cổng học tập Sinh học Thầy Hai</b></p>'
        '<p>Giáo viên Võ Văn Bé Hai · Trường THPT Đốc Binh Kiều – Cai Lậy</p>'
        '<p>Cổng đang trong giai đoạn thử nghiệm, nội dung sẽ được bổ sung dần.</p></div></footer>')

def khung(tieu_de, mo_ta, goc, than, js=""):
    return (f'<!doctype html>\n<html lang="vi">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>{e(tieu_de)}</title>\n<meta name="description" content="{e(mo_ta)}">\n'
            f'<meta property="og:title" content="{e(tieu_de)}">\n<meta property="og:description" content="{e(mo_ta)}">\n'
            f'<meta name="theme-color" content="#0d7a4c">\n<link rel="icon" href="{goc}assets/bieu-tuong.svg" type="image/svg+xml">\n{PHONG}\n<link rel="stylesheet" href="{goc}assets/style.css">\n'
            f'</head>\n<body>\n{than}\n{CHAN}\n{js}</body>\n</html>\n')

def so_luong(ma):
    n = len(dem(ma))
    if ma in BAI: return f"{len(BAI[ma])} {MON[ma][3]}" + (f", {n} học liệu" if n else "")
    return f"{n} học liệu" if n else "Đang chuẩn bị"

def the_muc(m, goc):
    lop = "the" + (" khac" if m["nhom"] == "khac" else "")
    return (f'<li><a class="{lop}" href="{goc}{m["ma"]}/"><span class="bt">{BT[m["ma"]]}</span>'
            f'<span><b>{e(m["ten"])}</b><small>{e(m["mo_ta"])} {so_luong(m["ma"])}.</small></span>'
            f'<span class="mui" aria-hidden="true">→</span></a></li>')

HINH = """<svg class="hinh" viewBox="0 0 340 300" role="img" aria-label="Hình minh họa: lá cây, chuỗi DNA và tế bào">
<g class="noi"><ellipse cx="120" cy="120" rx="96" ry="80" fill="#fff" fill-opacity=".12" stroke="#fff" stroke-opacity=".6" stroke-width="3"/>
<ellipse cx="120" cy="120" rx="84" ry="69" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="2" stroke-dasharray="3 7"/>
<circle cx="104" cy="114" r="32" fill="#fff" fill-opacity=".18" stroke="#fff" stroke-opacity=".75" stroke-width="2.5"/><circle cx="97" cy="108" r="11" fill="#ffc94d"/>
<g fill="#9fe3c1" stroke="#fff" stroke-opacity=".6" stroke-width="1.5"><ellipse cx="166" cy="90" rx="19" ry="9" transform="rotate(-24 166 90)"/><ellipse cx="170" cy="150" rx="18" ry="9" transform="rotate(32 170 150)"/><ellipse cx="82" cy="170" rx="16" ry="8" transform="rotate(-12 82 170)"/></g></g>
<g class="noi b" fill="none" stroke-linecap="round"><path d="M238 40c0 38 60 38 60 76s-60 38-60 76 60 38 60 76" stroke="#fff" stroke-width="4"/><path d="M298 40c0 38-60 38-60 76s60 38 60 76-60 38-60 76" stroke="#ffc94d" stroke-width="4"/>
<g stroke="#fff" stroke-opacity=".7" stroke-width="3"><path d="M246 62h44M246 94h44M252 138h32M246 170h44M246 214h44M252 246h32"/></g></g>
<g class="noi c"><path d="M40 270c0-46 28-74 80-80 0 52-28 80-80 80Z" fill="#bff0d6" fill-opacity=".9"/><path d="M40 270c18-30 36-46 60-58M62 244h22M76 228v-16" fill="none" stroke="#07573a" stroke-width="2.5" stroke-linecap="round"/></g>
<g fill="#fff" fill-opacity=".8"><circle cx="200" cy="30" r="4"/><circle cx="24" cy="70" r="5"/><circle cx="206" cy="236" r="6"/><circle cx="150" cy="268" r="3"/></g></svg>"""
SONG = '<svg class="song" viewBox="0 0 1200 36" preserveAspectRatio="none" aria-hidden="true"><path d="M0 18c150 22 300 22 450 4s300-22 450-4 200 14 300 6v12H0Z" fill="#f2f8f4"/></svg>'

def trang_chu():
    lop = "".join(the_muc(m, "") for m in D["muc"] if m["nhom"] == "lop")
    khac = "".join(the_muc(m, "") for m in D["muc"] if m["nhom"] == "khac")
    than = (dau("") +
        '<div class="mo-dau"><div class="khung"><div><p class="truong">Trường THPT Đốc Binh Kiều – Cai Lậy</p>'
        '<h1>Cổng học tập <em>Sinh học</em> Thầy Hai</h1>'
        '<p>Học liệu, bài ôn tập và đề luyện môn Sinh học cho học sinh lớp 10, 11 và 12, kèm khu ôn thi Công nghệ 12. Mở được trên điện thoại và máy tính.</p>'
        '<div class="nut-day"><a class="nut chinh" href="#chon-lop">Chọn lớp của em</a><a class="nut phu" href="10/">Sinh học 10 · học kì II</a><a class="nut phu" href="11/">Sinh học 11 · học kì II</a></div></div>'
        f'{HINH}</div>{SONG}</div>'
        '<main id="noi-dung"><div class="khung">'
        '<section aria-labelledby="chon-lop"><h2 id="chon-lop">Chọn lớp của em</h2>'
        '<p class="ghi">Mỗi lớp có trang riêng.</p>'
        f'<ul class="luoi">{lop}</ul></section>'
        '<section aria-labelledby="khu-khac"><h2 id="khu-khac">Các khu khác</h2>'
        '<p class="ghi">Bồi dưỡng, luyện thi, thí nghiệm và tiếng Anh.</p>'
        f'<ul class="luoi bon">{khac}</ul></section>'
        '</div></main>')
    mt = "Cổng học tập Sinh học Thầy Hai: học liệu, bài ôn tập và đề luyện cho học sinh lớp 10, 11, 12 Trường THPT Đốc Binh Kiều – Cai Lậy."
    (G / "index.html").write_text(khung("Cổng học tập Sinh học Thầy Hai", mt, "", than), encoding="utf-8")

def ds_bai(lop):
    out, chuong = [], None
    for b in BAI[lop]:
        if b["chuong"] != chuong:
            if chuong: out.append("</ul>")
            chuong = b["chuong"]; out.append(f'<h3 class="chuong">{e(chuong)}</h3><ul class="bai-ds">')
        out.append(f'<li><a class="the" href="bai-{b["so"]}/"><span class="so-bai" aria-hidden="true">{b["so"]}</span>'
                   f'<span><b>Bài {b["so"]}. {e(b["ten"])}</b><span class="phu-de">{"".join(f"<span>{e(x)}</span>" for x in lich(b))}{f'<span>{b["tiet"]} tiết</span>' if b.get("tiet") else ""}'
                   f'<span>SGK tr. {b["trang"][0]}–{b["trang"][1]}</span><span>{len(b["tu_kiem_tra"])} câu tự kiểm tra</span></span></span>'
                   f'<span class="mui" aria-hidden="true">→</span></a></li>')
        if b["so"] in MOC[lop]: out.append(f'<li class="moc">{e(MOC[lop][b["so"]])}</li>')
    out.append("</ul>")
    return (f'<h2>{e(MON[lop][2])}</h2><p class="ghi">' + e(GHI_LOP[lop]) + '</p>'
            '<p class="thu-nghiem"><b>Bản thử nghiệm.</b> Nội dung tóm tắt theo sách giáo khoa, đang chờ thầy rà soát. Em luôn đối chiếu với sách và bài giảng trên lớp.</p>'
            + "".join(out))

def trang_muc(m):
    ds = dem(m["ma"]); noi = ""
    if m["ma"] in BAI: noi += ds_bai(m["ma"])
    if ds:
        muc = "".join(
            f'<li><a class="the" href="{h.get("url") or D["goc_cu"] + h["kho"] + "/"}" target="_blank" rel="noopener">'
            f'<span><span class="nhan">{e(h["loai"])}</span><b>{e(h["ten"])}</b><small>{e(h["mo_ta"])}</small></span>'
            f'<span class="mui" aria-hidden="true">↗</span><span class="bo-qua"> (mở ở thẻ mới)</span></a></li>' for h in ds)
        noi += (f'<h2>Học liệu hiện có</h2><p class="ghi">Mỗi học liệu mở ở một thẻ mới, theo đường dẫn cũ của nó.</p>'
               f'<ul class="ds">{muc}</ul>')
    if not noi:
        noi = '<div class="trong"><b>Chưa có học liệu</b>Khu này đang được chuẩn bị. Thầy sẽ cập nhật sau.</div>'
    than = (dau("../", m["ma"]) +
        f'<div class="tieu-de-trang"><div class="khung"><a href="../">← Trang chủ</a><h1>{e(m["ten"])}</h1><p>{e(m["mo_ta"])}</p></div></div>'
        f'<main id="noi-dung"><div class="khung">{noi}</div></main>')
    p = G / m["ma"]; p.mkdir(exist_ok=True)
    (p / "index.html").write_text(khung(f'{m["ten"]} · Cổng học tập Sinh học Thầy Hai', m["mo_ta"], "../", than), encoding="utf-8")

def dam(t): return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", e(t))
def ul(ds): return "<ul>" + "".join(f"<li>{dam(x)}</li>" for x in ds) + "</ul>" if ds else ""
def bang(b):
    if not b: return ""
    return ('<div class="bang" tabindex="0" role="region" aria-label="Bảng tóm tắt"><table><thead><tr>' + "".join(f'<th scope="col">{e(c)}</th>' for c in b["cot"]) +
            "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{dam(c)}</td>" for c in r) + "</tr>" for r in b["dong"]) + "</tbody></table></div>")

def trang_bai(lop, i, b):
    goc = "../../"; DS = BAI[lop]; rd = random.Random(b["so"])
    ml = ['<a href="#muc-tieu">Yêu cầu cần đạt</a>']; than = []
    than.append(f'<section class="khoi mo-bai"><p>{e(b["mo_dau"])}</p></section>')
    than.append(f'<section class="khoi" id="muc-tieu"><h2><span class="bd">{BT["muc"]}</span>Yêu cầu cần đạt</h2>{ul(b["muc_tieu"])}</section>')
    for k, p in enumerate(b["phan"]):
        ng = f'SGK trang {p["trang"]}' + (f' · xem {p["hinh"]}' if p.get("hinh") else "")
        dn = f'<p class="de-nham"><b>Dễ nhầm:</b><span>{dam(p["de_nham"])}</span></p>' if p.get("de_nham") else ""
        gc = f'<p class="luu-y">{dam(p["ghi_chu"])}</p>' if p.get("ghi_chu") else ""
        truoc = p.get("y", []) if p.get("y2") or p.get("bang_sau") or not p.get("bang") else []
        sau = p.get("y2", []) if p.get("y2") else ([] if truoc or not p.get("bang") else p.get("y", []))
        than.append(f'<section class="khoi" id="phan-{k+1}"><h2><span class="bd">{BT["sach"]}</span>{e(p["tieu_de"])}</h2><p class="nguon">{e(ng)}</p>'
                    f'{ul(truoc)}{bang(p.get("bang"))}{ul(sau)}{dn}{gc}</section>')
        ml.append(f'<a href="#phan-{k+1}">{e(p["tieu_de"])}</a>')
    tn = "".join(f"<li><b>{e(a)}</b><span>{e(c)}</span></li>" for a, c in b["thuat_ngu"])
    than.append(f'<section class="khoi" id="thuat-ngu"><h2><span class="bd">{BT["khoa"]}</span>Thuật ngữ then chốt</h2><ul class="tn">{tn}</ul></section>')
    ml.append('<a href="#thuat-ngu">Thuật ngữ then chốt</a>')
    cau = []
    for n, q in enumerate(b["tu_kiem_tra"], 1):
        tt = list(range(len(q["a"]))); rd.shuffle(tt)
        lc = "".join(f'<button type="button" data-d="{1 if j == q["d"] else 0}"><b>{"ABCD"[v]}.</b><span>{e(q["a"][j])}</span></button>' for v, j in enumerate(tt))
        cau.append(f'<fieldset class="cau"><legend><i>{n}</i>{e(q["q"])}</legend><div class="lc">{lc}</div>'
                   f'<p class="gt" role="status"><b class="kq"></b>{e(q["gt"])}</p></fieldset>')
    for ds in b.get("dung_sai", []):
        cau.append(f'<p class="ds-de"><b>Câu Đúng/Sai ôn chủ đề.</b> {e(ds["de"])} Với mỗi ý, em chọn Đúng hoặc Sai.</p>')
        for k, (t, d, g) in enumerate(ds["y"]):
            lc = f'<button type="button" data-d="{1 if d else 0}"><span>Đúng</span></button><button type="button" data-d="{0 if d else 1}"><span>Sai</span></button>'
            cau.append(f'<fieldset class="cau"><legend><i>{"abcd"[k]}</i>{e(t)}</legend><div class="lc ds">{lc}</div><p class="gt" role="status"><b class="kq"></b>{e(g)}</p></fieldset>')
    than.append(f'<section class="khoi" id="tu-kiem-tra"><h2><span class="bd">{BT["hoi"]}</span>Tự kiểm tra</h2>'
                f'<p class="nguon">Chọn một đáp án để xem kết quả ngay. Bài làm không được lưu và không tính điểm.</p>{"".join(cau)}'
                f'<div class="diem"><span id="so-dung" aria-live="polite"></span><span class="thanh"><i id="thanh"></i></span><button type="button" id="lam-lai">Làm lại</button></div></section>')
    ml.append('<a href="#tu-kiem-tra">Tự kiểm tra</a>')
    than.append(f'<section class="khoi" id="van-dung"><h2><span class="bd">{BT["but"]}</span>Câu hỏi vận dụng</h2><p class="nguon">Làm vào vở, trao đổi với bạn và thầy trên lớp.</p><ol>{"".join(f"<li>{e(x)}</li>" for x in b["van_dung"])}</ol></section>')
    ml.append('<a href="#van-dung">Câu hỏi vận dụng</a>')
    tr = DS[i-1] if i else None; sa = DS[i+1] if i + 1 < len(DS) else None
    ch = '<nav class="chuyen" aria-label="Chuyển bài">'
    if tr: ch += f'<a href="../bai-{tr["so"]}/"><small>← Bài trước</small><b>Bài {tr["so"]}. {e(tr["ten"])}</b></a>'
    if sa: ch += f'<a class="sau" href="../bai-{sa["so"]}/"><small>Bài tiếp →</small><b>Bài {sa["so"]}. {e(sa["ten"])}</b></a>'
    ch += "</nav>"
    chip_lich = "" if not (b.get("lich") or b.get("tuan")) else (f'<span class="chip">{b["tiet"]} tiết</span>' + "".join(f'<span class="chip">{e(x)}</span>' for x in b["lich"])) if b.get("lich") else f'<span class="chip">{b["tiet"]} tiết (tiết {b["tiet_ppct"]})</span><span class="chip">Tuần {b["tuan"]}</span>'
    html_ = (dau(goc, lop) +
        f'<div class="tieu-de-trang"><div class="khung"><a href="../">← {MON[lop][1]}</a><h1>Bài {b["so"]}. {e(b["ten"])}</h1><p>{e(b["chuong"])}</p>'
        f'<div class="chip-day"><span class="chip">{MON[lop][4]} · trang {b["trang"][0]}–{b["trang"][1]}</span>{chip_lich}</div></div></div>'
        f'<main id="noi-dung"><div class="khung"><p class="thu-nghiem"><b>Bản thử nghiệm.</b> Nội dung tóm tắt theo sách giáo khoa, đang chờ thầy rà soát. Hình vẽ xem trực tiếp trong sách.</p>'
        f'<div class="bai"><nav class="muc-luc" aria-label="Mục lục bài"><b>Trong bài này</b>{"".join(ml)}</nav><div>{"".join(than)}{ch}</div></div></div></main>')
    p = G / lop / f'bai-{b["so"]}'; p.mkdir(parents=True, exist_ok=True)
    mt = f'{MON[lop][0]}, Bài {b["so"]}. {b["ten"]}: tóm tắt kiến thức, thuật ngữ, câu hỏi tự kiểm tra.'
    (p / "index.html").write_text(khung(f'Bài {b["so"]}. {b["ten"]} · {MON[lop][0]}', mt, goc, html_, f'<script src="{goc}assets/bai-hoc.js" defer></script>\n'), encoding="utf-8")

def trang_404():
    than = (dau("/") + '<div class="tieu-de-trang"><div class="khung"><h1>Không tìm thấy trang</h1>'
            '<p>Đường dẫn này không có trong cổng.</p></div></div>'
            '<main id="noi-dung"><div class="khung"><a href="/">← Về trang chủ</a></div></main>')
    (G / "404.html").write_text(khung("Không tìm thấy trang · Cổng học tập Sinh học Thầy Hai", "Không tìm thấy trang.", "/", than), encoding="utf-8")

trang_chu(); [trang_muc(m) for m in D["muc"]]; [trang_bai(l, i, b) for l in BAI for i, b in enumerate(BAI[l])]; trang_404()
print("Đã tạo", 2 + len(D["muc"]) + sum(len(x) for x in BAI.values()), "trang")
