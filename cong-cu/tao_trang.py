#!/usr/bin/env python3
"""Tạo toàn bộ trang tĩnh của cổng thayhai.io.vn từ dữ liệu trong cong-cu/.
Chạy từ thư mục gốc của kho:  python cong-cu/tao_trang.py
Chạy lại nhiều lần cho cùng một kết quả; không xoá tệp nào ngoài các tệp do chính nó tạo."""
import json, html, pathlib, re, sys, unicodedata
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from so_do import SO_DO
G = pathlib.Path(__file__).resolve().parent.parent
CC = G / "cong-cu"
D = json.loads((CC / "du-lieu.json").read_text(encoding="utf-8"))
CH = D["cau_hinh"]
e = html.escape
PHONG = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&display=swap" rel="stylesheet">')
PB = "23"  # đổi khi sửa css/js để trình duyệt tải bản mới

# ---------- Đọc dữ liệu ----------
def doc(t): return sorted((json.loads(f.read_text(encoding="utf-8")) for f in (CC / t).glob("bai-*.json")), key=lambda b: b["so"])
BAI = {"10": doc("sinh10"), "11": doc("sinh11"), "12": doc("sinh12"), "cong-nghe": doc("cong-nghe-12")}
MON = {"10": dict(ten="Sinh học 10", ngan="Lớp 10", ma_bo="sinh10", ma_cau="S10", sach="SGK Sinh học 10, Kết nối tri thức với cuộc sống"),
       "11": dict(ten="Sinh học 11", ngan="Lớp 11", ma_bo="sinh11", ma_cau="S11", sach="SGK Sinh học 11, Kết nối tri thức với cuộc sống"),
       "12": dict(ten="Sinh học 12", ngan="Lớp 12", ma_bo="sinh12", ma_cau="S12", sach="SGK Sinh học 12, Kết nối tri thức với cuộc sống"),
       "cong-nghe": dict(ten="Công nghệ 12", ngan="Công nghệ 12", ma_bo="cn12", ma_cau="CN12", sach="SGK Công nghệ 12 Lâm nghiệp – Thuỷ sản, Kết nối tri thức với cuộc sống")}
MOC = {"10": {7: "Tuần 9: ôn tập và kiểm tra giữa học kì I.", 14: "Tuần 18: ôn tập và kiểm tra cuối học kì I.", 20: "Tuần 26: ôn tập và kiểm tra giữa học kì II.", 25: "Tuần 35: kiểm tra cuối học kì II."},
       "11": {9: "Ôn tập và kiểm tra giữa học kì I (tiết 19–20).", 15: "Ôn tập và kiểm tra cuối học kì I (tiết 35–36).", 20: "Tuần 26: ôn tập và kiểm tra giữa học kì II (tiết 51–52).", 29: "Tuần 35: ôn tập và kiểm tra cuối học kì II (tiết 69–70)."},
       "12": {}, "cong-nghe": {}}
GHI_LOP = {"10": "Sách Kết nối tri thức với cuộc sống. Thứ tự bài theo phân phối chương trình 70 tiết của trường.",
           "11": "Sách Kết nối tri thức với cuộc sống. Thứ tự bài theo phân phối chương trình của trường.",
           "12": "Sách Kết nối tri thức với cuộc sống. Chỉ gồm các bài lí thuyết, giữ số bài của sách. Cách chia học kì là tạm xếp theo phần của sách, chờ thầy chỉnh theo phân phối chương trình của trường.",
           "cong-nghe": "Tóm tắt theo sách Công nghệ 12 – Lâm nghiệp – Thuỷ sản, bộ Kết nối tri thức với cuộc sống. Sau khi học, em làm đề ở mục Luyện đề bên dưới."}
TEN_HK = {1: "Học kì I", 2: "Học kì II", 0: "Cả năm"}

def khong_dau(s):
    s = unicodedata.normalize("NFD", s.lower().replace("đ", "d"))
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", "".join(c for c in s if unicodedata.category(c) != "Mn"))).strip()
def hk_cua(lop, b):
    if lop == "cong-nghe": return 0
    return CH.get("hoc_ki_ghi_de", {}).get(f'{lop}-{b["so"]}', b.get("hoc_ki", 2))
def moi(b): return "goi_mo" in b          # bài soạn theo khung học kì I
def khoa(lop, b): return f'{lop}-{b["so"]}'
def ma_bo(lop, b): return f'{MON[lop]["ma_bo"]}-bai-{b["so"]:02d}'
def lich(b): return b.get("lich") or ([f'Tuần {b["tuan"]}'] if b.get("tuan") else [])
for lop in BAI:
    for b in BAI[lop]: b["_hk"] = hk_cua(lop, b); b["_loai"] = b.get("loai", "lt")
    if lop != "cong-nghe": BAI[lop].sort(key=lambda b: (b["_hk"], b["so"]))

# ---------- Câu hỏi ----------
def cau_cu(lop, b):
    """Câu tự kiểm tra của các bài soạn trước (học kì II, Công nghệ 12): giữ nguyên nội dung, thêm mã ổn định."""
    ds = []; ma = f'{MON[lop]["ma_cau"]}_B{b["so"]:02d}'
    for n, q in enumerate(b.get("tu_kiem_tra", []), 1):
        ds.append({"id": f"{ma}-TKT-{n:02d}", "loai": "nlc", "q": q["q"], "a": q["a"], "d": q["d"], "gt": q.get("gt", ""), "nguon": "Câu tự kiểm tra soạn theo " + MON[lop]["sach"], "tt": "chờ giáo viên duyệt"})
    for n, q in enumerate(b.get("dung_sai", []), 1):
        ds.append({"id": f"{ma}-DS-{n:02d}", "loai": "ds", "q": q["de"], "y": [x[0] for x in q["y"]], "d": [bool(x[1]) for x in q["y"]], "gty": [x[2] for x in q["y"]], "gt": "", "nguon": "Câu Đúng/Sai do trợ lí soạn theo " + MON[lop]["sach"], "tt": "chờ giáo viên duyệt"})
    return {"cau": ds, "nhanh": [q["id"] for q in ds]}
BO = {}
for lop in BAI:
    for b in BAI[lop]:
        f = CC / "cau-hoi" / f'sinh{lop}-bai-{b["so"]:02d}.json'
        if moi(b) and f.exists():
            d = json.loads(f.read_text(encoding="utf-8")); bo = {"cau": d["cau"], "nhanh": d["nhanh"]}
        else: bo = cau_cu(lop, b)
        bo.update(bo=ma_bo(lop, b), ten=f'Bài {b["so"]}. {b["ten"]}', lop=lop, hk=b["_hk"], k=khoa(lop, b), url=f'{lop}/bai-{b["so"]}/', pb=CH.get("phien_ban_cau_hoi", 1), che="hoc")
        BO[bo["bo"]] = bo; b["_bo"] = bo
def xen(bo):
    """Thứ tự lấy câu cho bộ tổng hợp: xen kẽ các dạng câu."""
    nh = {"nlc": [], "tln": [], "ds": []}
    for q in bo["cau"]: nh[q["loai"]].append(q["id"])
    out = []
    while any(nh.values()):
        for k in ("nlc", "nlc", "tln", "ds"):
            if nh[k]: out.append(nh[k].pop(0))
    return out
def tong_hop(ma, ten, lop, hk, ds_bai, n, che, dot=""):
    nguon = [(BO[ma_bo(lop, b)], xen(BO[ma_bo(lop, b)])) for b in BAI[lop] if b["so"] in ds_bai and b["_hk"] == hk]
    tc = []; v = 0
    while len(tc) < n and any(len(x) > v for _, x in nguon):
        for bo, x in nguon:
            if len(x) > v and len(tc) < n: tc.append([bo["bo"], x[v]])
        v += 1
    BO[ma] = {"bo": ma, "ten": ten, "lop": lop, "hk": hk, "pb": CH.get("phien_ban_cau_hoi", 1), "che": che, "dot": dot, "tham_chieu": tc, "url": ""}
    return BO[ma]
TONG_HOP = [tong_hop(t["bo"], f'{t["ten"]} – {MON[t["lop"]]["ten"]}', t["lop"], t["hk"], t["bai"], t["so_cau"], "de", t.get("dot", "")) for t in CH.get("on_tong_hop", [])]
CHUONG = {}
for lop in ("10", "11", "12"):
    for hk in (1, 2):
        ten_ch = []
        for b in BAI[lop]:
            if b["_hk"] == hk and b["chuong"] not in ten_ch: ten_ch.append(b["chuong"])
        for i, c in enumerate(ten_ch, 1):
            ds = [b["so"] for b in BAI[lop] if b["_hk"] == hk and b["chuong"] == c]
            if len(ds) > 1: CHUONG[(lop, hk, c)] = tong_hop(f'{MON[lop]["ma_bo"]}-hk{hk}-chu-de-{i}', f'Ôn tổng hợp: {c} – {MON[lop]["ten"]}', lop, hk, ds, 12, "hoc")

# ---------- Khung trang ----------
def S(d): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
BT = {"tim": S('<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.8-3.8"/>'), "menu": S('<path d="M4 7h16M4 12h16M4 17h16"/>'), "xuong": S('<path d="M6 9l6 6 6-6"/>'),
      "mui": S('<path d="M5 12h14M13 6l6 6-6 6"/>'), "sach": S('<path d="M12 6c-2-1.5-5-2-8-1.5v13c3-.5 6 0 8 1.5 2-1.5 5-2 8-1.5v-13c-3-.5-6 0-8 1.5ZM12 6v13"/>'),
      "de": S('<rect x="5" y="4" width="14" height="17" rx="2.5"/><path d="M9 4V3h6v1M8.5 13l2.5 2.5 4.5-5"/>'), "lai": S('<path d="M4 12a8 8 0 1 0 2.6-5.9M4 4v5h5"/>'),
      "cup": S('<path d="M8 4h8v5a4 4 0 0 1-8 0V4ZM8 6H5c0 3 1.5 4 3 4M16 6h3c0 3-1.5 4-3 4M12 13v4M8.5 20h7"/><path d="M12 6.5l.8 1.6 1.7.2-1.3 1.2.4 1.7-1.6-.9-1.6.9.4-1.7-1.3-1.2 1.7-.2.8-1.6Z" fill="currentColor" stroke="none"/>'),
      "x": S('<path d="M6 6l12 12M18 6L6 18"/>')}
# "Học sinh giỏi" nằm cùng hàng với ba lớp ở trang chủ và trên thanh điều hướng, nên không lặp lại trong nhóm "Khám phá".
KP = [m for m in D["muc"] if m["nhom"] == "khac" and m["ma"] != "hsg"]
KP.sort(key=lambda m: ["thi", "lab", "cong-nghe", "english"].index(m["ma"]))
def dem(ma, hk=None): return [h for h in D["hoc_lieu"] if ma in h["muc"] and (hk is None or h.get("hoc_ki") in (None, hk))]

def dau(goc, hien=""):
    cur = lambda m: ' aria-current="page"' if m == hien else ""
    lop = "".join(f'<a href="{goc}{m}/"{cur(m)}>Lớp {m}</a>' for m in ("10", "11", "12")) + f'<a href="{goc}hsg/"{cur("hsg")}>Học sinh giỏi</a>'
    kp = "".join(f'<a href="{goc}{m["ma"]}/"{cur(m["ma"])}>{e(m["ten"])}</a>' for m in KP)
    return (f'<a class="bo-qua" href="#noi-dung">Bỏ qua điều hướng</a><header class="dau"><div class="khung">'
            f'<a class="ten-cong" href="{goc}"><img src="{goc}assets/bieu-tuong.svg" alt="" width="40" height="40"><b>Sinh học <span>Thầy Hai</span></b></a>'
            f'<nav class="nav-may" aria-label="Điều hướng chính">{lop}<div class="kp"><button type="button" class="kp-nut" aria-expanded="false" aria-controls="kp-menu">Khám phá {BT["xuong"]}</button>'
            f'<div class="kp-menu" id="kp-menu" hidden>{kp}</div></div></nav>'
            f'<button type="button" class="nut-bt" data-mo-tim aria-label="Tìm bài học">{BT["tim"]}</button>'
            f'<button type="button" class="nut-bt chi-dt" id="nut-dm" aria-expanded="false" aria-controls="dm" aria-label="Danh mục">{BT["menu"]}</button></div>'
            f'<nav class="dm" id="dm" hidden aria-label="Danh mục"><div class="khung"><button type="button" class="dm-tim" data-mo-tim>{BT["tim"]} Tìm bài học</button><p>Lớp học</p>{lop}<p>Khám phá</p>{kp}<a href="{goc}luyen-tap/?bo=cau-sai">Ôn câu sai</a></div></nav></header>'
            f'<dialog class="tim" id="tim" aria-label="Tìm bài học"><form method="dialog" class="tim-dau"><label for="tim-o" class="bo-qua">Tìm bài học</label>'
            f'<input id="tim-o" type="search" placeholder="Tên bài, số bài, chủ đề, từ khoá…" autocomplete="off"><button class="nut-bt" aria-label="Đóng tìm kiếm">{BT["x"]}</button></form>'
            f'<p class="tim-goi" id="tim-goi">Gõ có dấu hoặc không dấu, ví dụ: “bai 10”, “quang hop”, “enzyme”.</p><ul class="tim-kq" id="tim-kq"></ul></dialog>'
            f'<div class="canh-bao" id="cb-luu" hidden role="status">Trình duyệt đang chặn lưu dữ liệu. Em vẫn học và làm bài được, nhưng tiến độ sẽ mất khi đóng trang.</div>')
CHAN = ('<footer class="chan"><div class="khung"><p><b>Cổng học tập Sinh học Thầy Hai</b></p>'
        '<p>Giáo viên Võ Văn Bé Hai · Trường THPT Đốc Binh Kiều – Cai Lậy</p>'
        '<p>Cổng đang trong giai đoạn thử nghiệm, nội dung sẽ được bổ sung dần.</p>'
        '<p class="luu-chu">Tiến độ và kết quả luyện tập chỉ lưu trên trình duyệt của máy này, không gửi cho thầy và không kèm thông tin cá nhân. Đổi máy hoặc xoá dữ liệu trình duyệt thì tiến độ sẽ mất. '
        '<button type="button" id="xoa-du-lieu">Xoá tiến độ trên máy này</button></p></div></footer>')
def khung(tieu_de, mo_ta, goc, than, js=(), lop_body="", css=()):
    sc = "".join(f'<script src="{goc}assets/{j}?v={PB}" defer></script>\n' for j in ("du-lieu/muc-luc.js", "cong.js") + tuple(js))
    return (f'<!doctype html>\n<html lang="vi" data-goc="{goc}">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>{e(tieu_de)}</title>\n<meta name="description" content="{e(mo_ta)}">\n<meta property="og:title" content="{e(tieu_de)}">\n<meta property="og:description" content="{e(mo_ta)}">\n'
            f'<meta name="theme-color" content="#07573a">\n<link rel="icon" href="{goc}assets/bieu-tuong.svg" type="image/svg+xml">\n{PHONG}\n<link rel="stylesheet" href="{goc}assets/style.css?v={PB}">\n' + "".join(f'<link rel="stylesheet" href="{goc}assets/{c}?v={PB}">\n' for c in css) +
            f'</head>\n<body class="{lop_body}">\n{than}\n{CHAN}\n{sc}</body>\n</html>\n')
def ghi(duong, noi):
    p = G / duong; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(noi, encoding="utf-8")
def so_bai(lop, hk=None): return len([b for b in BAI.get(lop, []) if hk is None or b["_hk"] == hk])
def chon_hk(): return ('<div class="hk" role="group" aria-label="Chọn học kì"><button type="button" data-hk="1" aria-pressed="false">Học kì I</button>'
                       '<button type="button" data-hk="2" aria-pressed="false">Học kì II</button></div>')

# ---------- Trang chủ ----------
HINH_LOP = {"10": ("lop10-te-bao.webp", 440, 267), "11": ("lop11-cay-non.webp", 435, 267), "12": ("lop12-adn.webp", 439, 267)}
def the_lop(lop):
    f, w, h = HINH_LOP[lop]; out = []
    for hk in (1, 2):
        nb, nl = so_bai(lop, hk), len(dem(lop, hk))
        img = f'<img src="assets/hinh/{f}" alt="" width="{w}" height="{h}" loading="eager">'
        if nb or nl:
            ct = " · ".join(x for x in (f"{nb} bài học" if nb else "", f"{nl} học liệu" if nl else "") if x)
            out.append(f'<a class="lop l{lop}" data-khi-hk="{hk}" href="{lop}/?hk={hk}">{img}<span class="lop-chu"><b>Sinh học {lop}</b><small>{ct}</small></span><span class="mui-tron" aria-hidden="true">{BT["mui"]}</span></a>')
        else:
            out.append(f'<div class="lop l{lop} cho" data-khi-hk="{hk}">{img}<span class="lop-chu"><b>Sinh học {lop}</b><small class="vien">Đang chuẩn bị</small></span></div>')
    return "<li>" + "".join(out) + "</li>"
def the_hsg():
    """Thẻ Học sinh giỏi đứng cùng hàng với ba lớp; không phụ thuộc học kì."""
    img = '<img src="assets/hinh/lop-hsg.webp" alt="" width="440" height="267" loading="eager">'
    if not HSG: return f'<li><div class="lop lhsg cho">{img}<span class="lop-chu"><b>Học sinh giỏi</b><small class="vien">Đang chuẩn bị</small></span></div></li>'
    c = HSG[0]; ct = (f'{len(c["co"])} bài · {c["tl"]["de"]} đề tự luận' if len(HSG) == 1 else f"{len(HSG)} chuyên đề")
    return f'<li><a class="lop lhsg" href="{"hsg/" + c["ma"] + "/" if len(HSG) == 1 else "hsg/"}">{img}<span class="lop-chu"><b>Học sinh giỏi</b><small>{ct}</small></span><span class="mui-tron" aria-hidden="true">{BT["mui"]}</span></a></li>'
def the_kp(m):
    ma = m["ma"]; nl = len(dem(ma)) + (len(TONG_HOP) if ma == "thi" else 0); nb = so_bai(ma)
    img = f'<img src="assets/hinh/kp-{ma}.webp" alt="" width="190" height="154" loading="lazy">'
    ncd = len(HSG) if ma == "hsg" else 0
    if nb or nl or ncd:
        ct = " · ".join(x for x in (f"{ncd} chuyên đề" if ncd else "", f"{nb} bài" if nb else "", f"{nl} học liệu" if nl else "") if x)
        return f'<li><a class="kp-the" href="{ma}/">{img}<b>{e(m["ten"])}</b><small>{ct}</small><span class="mui-nho" aria-hidden="true">{BT["mui"]}</span></a></li>'
    return f'<li><div class="kp-the cho">{img}<b>{e(m["ten"])}</b><small class="vien">Đang chuẩn bị</small></div></li>'
def trang_chu():
    than = (dau("") + '<main id="noi-dung"><div class="khung">'
        '<section class="banner" aria-labelledby="hom-nay"><div><p>Trường THPT Đốc Binh Kiều – Cai Lậy</p><h1 id="hom-nay">Hôm nay em học gì?</h1></div>'
        '<img src="assets/hinh/banner-adn-la.webp" alt="" width="440" height="193"></section>'
        f'<section class="dang-hoc" id="dang-hoc" hidden aria-label="Bài đang học"><span class="dh-bt">{BT["sach"]}</span><b id="dh-nhan">Bài đang học</b><span id="dh-ten"></span><a class="nut vang" id="dh-nut" href="#">Học tiếp {BT["mui"]}</a></section>'
        f'<section aria-labelledby="chon-lop"><div class="dau-muc"><h2 id="chon-lop">Chọn lớp của em</h2>{chon_hk()}</div>'
        f'<ul class="luoi-lop">{"".join(the_lop(l) for l in ("10", "11", "12"))}{the_hsg()}</ul></section>'
        '<section aria-label="Luyện tập nhanh"><ul class="nhanh">'
        f'<li><a href="thi/" data-can-lop="thi">{BT["de"]}<b>Luyện đề</b></a></li>'
        f'<li><a href="luyen-tap/?bo=cau-sai" class="xanh">{BT["lai"]}<b>Ôn câu sai</b><i id="dem-sai" hidden></i></a></li>'
        f'<li><a href="luyen-tap/?bo=thu-thach" data-can-lop="thu-thach" class="vang-bt">{BT["cup"]}<b>Thử thách hôm nay</b></a></li></ul>'
        '<div class="hoi-lop" id="hoi-lop" hidden role="group" aria-label="Chọn lớp"><b>Em học lớp nào?</b><button type="button" data-lop="10">Sinh học 10</button><button type="button" data-lop="11">Sinh học 11</button><button type="button" data-lop="12">Sinh học 12</button></div></section>'
        f'<section aria-labelledby="kham-pha"><h2 id="kham-pha">Khám phá thêm</h2><ul class="luoi-kp">{"".join(the_kp(m) for m in KP)}</ul></section>'
        '</div></main>')
    mt = "Cổng học tập Sinh học Thầy Hai: bài học, luyện tập và ôn câu sai cho học sinh lớp 10, 11, 12 Trường THPT Đốc Binh Kiều – Cai Lậy."
    ghi("index.html", khung("Cổng học tập Sinh học Thầy Hai", mt, "", than, lop_body="chu"))

# ---------- Trang lớp / khu ----------
def ds_bai(lop, hk):
    out, chuong = [], None; ds = [b for b in BAI[lop] if b["_hk"] == hk]
    for i, b in enumerate(ds):
        if b["chuong"] != chuong:
            chuong = b["chuong"]; out.append(f'<h3 class="chuong">{e(chuong)}</h3><ul class="bai-ds">')
        phu = [e(x) for x in lich(b)] + ([f'{b["tiet"]} tiết'] if b.get("tiet") else [])
        if b.get("trang"): phu.append(f'SGK tr. {"–".join(str(x) for x in b["trang"])}')
        n = len(b["_bo"]["cau"]); phu.append(f"{n} câu luyện tập" if n else "chưa có câu luyện tập")
        nhan = '<span class="nhan th">Thực hành</span>' if b["_loai"] == "th" else ""
        if b.get("du_phong"): nhan += '<span class="nhan">Chuẩn bị riêng theo lịch 70 tiết</span>'
        out.append(f'<li data-bai="{khoa(lop, b)}" data-loai="{b["_loai"]}" data-tim="{e(khong_dau("bai %s %s %s" % (b["so"], b["ten"], b["chuong"])))}"><a class="the-bai" href="bai-{b["so"]}/"><span class="so-bai" aria-hidden="true">{b["so"]}</span>'
                   f'<span class="tb-chu"><b>Bài {b["so"]}. {e(b["ten"])}</b>{nhan}<span class="phu-de">{"".join(f"<span>{x}</span>" for x in phu)}</span></span>'
                   f'<span class="tt" data-tt hidden></span><span class="mui" aria-hidden="true">{BT["mui"]}</span></a></li>')
        if b["so"] in MOC[lop]: out.append(f'<li class="moc">{e(MOC[lop][b["so"]])}</li>')
        ke = ds[i + 1] if i + 1 < len(ds) else None
        if not ke or ke["chuong"] != chuong:
            th = CHUONG.get((lop, hk, chuong))
            if th and th["tham_chieu"]: out.append(f'<li class="on-chu-de"><a href="../luyen-tap/?bo={th["bo"]}">{BT["lai"]} Ôn tổng hợp chủ đề này · {len(th["tham_chieu"])} câu</a></li>')
            out.append("</ul>")
    return "".join(out)
def ds_hoc_lieu(ds, goc="../"):
    return "".join(f'<li{" data-khi-hk=%s" % h["hoc_ki"] if h.get("hoc_ki") else ""}><a class="the-hl" href="{h.get("url") or D["goc_cu"] + h["kho"] + "/"}" target="_blank" rel="noopener">'
                   f'<span><span class="nhan">{e(h["loai"])}</span><b>{e(h["ten"])}</b><small>{e(h["mo_ta"])}</small></span><span class="mui" aria-hidden="true">↗</span><span class="bo-qua"> (mở ở thẻ mới)</span></a></li>' for h in ds)
THU_NGHIEM = '<p class="thu-nghiem"><b>Bản thử nghiệm.</b> Nội dung và câu hỏi đang chờ thầy rà soát, chưa được duyệt. Em luôn đối chiếu với sách giáo khoa và bài giảng trên lớp.</p>'
def trang_muc(m):
    ma = m["ma"]; ds = dem(ma); noi = ""; js = ()
    if ma in ("10", "11", "12"):
        loc = ('<div class="loc"><label class="loc-tim"><span class="bo-qua">Tìm trong danh sách</span><input type="search" id="loc-tim" placeholder="Tìm bài trong lớp này…" autocomplete="off"></label>'
               '<div class="loc-nhom" role="group" aria-label="Lọc theo loại bài"><button type="button" data-loai="" aria-pressed="true">Tất cả</button><button type="button" data-loai="lt" aria-pressed="false">Lí thuyết</button><button type="button" data-loai="th" aria-pressed="false">Thực hành</button></div>'
               '<div class="loc-nhom" role="group" aria-label="Lọc theo trạng thái"><button type="button" data-tt="" aria-pressed="true">Mọi trạng thái</button><button type="button" data-tt="chua" aria-pressed="false">Chưa học</button><button type="button" data-tt="dang" aria-pressed="false">Đang học</button><button type="button" data-tt="xong" aria-pressed="false">Hoàn thành</button></div></div>')
        noi += f'<div class="dau-muc"><h2>Bài học</h2>{chon_hk()}</div><p class="ghi">{e(GHI_LOP[ma])}</p>{THU_NGHIEM}{loc}'
        for hk in (1, 2):
            n = so_bai(ma, hk)
            noi += f'<section data-khi-hk="{hk}" aria-label="{TEN_HK[hk]}"><p class="dem-bai"><b>{TEN_HK[hk]}</b> · {n} bài học</p>' + (ds_bai(ma, hk) if n else '<div class="trong"><b>Đang chuẩn bị</b>Học kì này chưa có bài. Em chọn học kì còn lại ở trên.</div>') + '</section>'
        noi += '<p class="trong" id="loc-trong" hidden><b>Không có bài phù hợp</b>Em thử bỏ bớt điều kiện lọc hoặc đổi học kì.</p>'
    elif ma in BAI:
        noi += f'<h2>Kiến thức nền theo từng bài</h2><p class="ghi">{e(GHI_LOP[ma])}</p>{THU_NGHIEM}' + ds_bai(ma, 0)
    if ma == "thi":
        the = "".join(f'<li data-lop="{t["lop"]}" data-khi-hk="{t["hk"]}"><a class="the-hl" href="../luyen-tap/?bo={t["bo"]}"><span><span class="nhan">{e(t["dot"])} · {TEN_HK[t["hk"]]}</span><b>{e(t["ten"])}</b>'
                      f'<small>{len(t["tham_chieu"])} câu lấy từ các bài đã có trên cổng. Đáp án chỉ hiện sau khi nộp. Đây là bộ ôn tập, không phải đề kiểm tra chính thức của trường.</small></span><span class="mui" aria-hidden="true">{BT["mui"]}</span></a></li>' for t in TONG_HOP)
        noi += (f'<div class="dau-muc"><h2>Bộ ôn tập tổng hợp</h2>{chon_hk()}</div>'
                '<div class="loc"><div class="loc-nhom" role="group" aria-label="Chọn lớp"><button type="button" data-lop="" aria-pressed="true">Tất cả lớp</button><button type="button" data-lop="10" aria-pressed="false">Sinh học 10</button><button type="button" data-lop="11" aria-pressed="false">Sinh học 11</button><button type="button" data-lop="12" aria-pressed="false">Sinh học 12</button></div></div>'
                f'{THU_NGHIEM}<ul class="ds" id="ds-de">{the}</ul><p class="trong" id="de-trong" hidden><b>Chưa có bộ ôn tập cho lựa chọn này</b>Em thử đổi lớp hoặc học kì, hoặc vào trang lớp để luyện theo từng bài.</p>')
    if ma == "hsg" and HSG:
        the = "".join(f'<li><a class="the-hl" href="{c["ma"]}/"><span><span class="nhan">Chuyên đề</span><b>{e(c["ten"])}</b><small>{e(c["mo_ta"])} Đã có {len(c["co"])}/{c["so_bai"]} bài lí thuyết từ cơ bản đến nâng cao, {c["tl"]["cau"]} câu tự luận theo bài và {c["tl"]["de"]} đề tự luận có máy chấm theo ý; '
                      f'thêm {c["cau"]["luyen"]} câu trắc nghiệm, bài kiểm tra đầu vào {c["cau"]["dau-vao"]} câu.</small></span>'
                      f'<span class="mui" aria-hidden="true">{BT["mui"]}</span></a></li>' for c in HSG)
        nhanh = "".join(f'<div class="cau-nut"><a class="nut chinh" href="{c["ma"]}/">Học lí thuyết</a><a class="nut phu" href="{c["ma"]}/tu-luan/">Luyện đề tự luận</a><a class="nut phu" href="{c["ma"]}/luyen/">Trắc nghiệm</a><a class="nut phu" href="{c["ma"]}/tien-bo/">Tiến bộ</a></div>' for c in HSG[:1])
        noi += ('<h2>Chuyên đề bồi dưỡng</h2><p class="thu-nghiem"><b>Bản thử nghiệm, chờ giáo viên duyệt.</b> Học liệu do trợ lí soạn theo bài giảng của thầy, chưa được thầy duyệt.</p>'
                f'<ul class="ds">{the}</ul>{nhanh}<p class="ghi">Câu hỏi học sinh giỏi dùng ngân hàng riêng, không trộn vào bài luyện lớp 10, 11, 12.</p>')
    if ds:
        noi += (f'<h2>Học liệu hiện có</h2><p class="ghi">Mỗi học liệu mở ở một thẻ mới, theo đường dẫn cũ của nó và giữ tiến độ riêng.</p><ul class="ds" id="ds-hl">{ds_hoc_lieu(ds)}</ul>')
    if not noi:
        noi = '<div class="trong"><b>Đang chuẩn bị</b>Khu này chưa có học liệu. Thầy sẽ cập nhật sau. Trong lúc chờ, em có thể vào lớp 10 hoặc lớp 11 để học và luyện tập.</div>'
    ten = MON[ma]["ten"] if ma in ("10", "11", "12") else m["ten"]
    than = (dau("../", ma) + f'<div class="tieu-de-trang"><div class="khung"><nav class="duong-dan" aria-label="Đường dẫn"><a href="../">Trang chủ</a><span aria-hidden="true">›</span><span>{e(ten)}</span></nav><h1>{e(ten)}</h1><p>{e(m["mo_ta"])}</p></div></div>'
            f'<main id="noi-dung" data-trang="muc" data-ma="{ma}"><div class="khung">{noi}</div></main>')
    ghi(f"{ma}/index.html", khung(f'{ten} · Cổng học tập Sinh học Thầy Hai', m["mo_ta"], "../", than))

# ---------- Trang bài ----------
def dam(t): return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", e(t))
def ul(ds, lop=""): return (f'<ul class="{lop}">' if lop else "<ul>") + "".join(f"<li>{dam(x)}</li>" for x in ds) + "</ul>" if ds else ""
def bang(b):
    if not b: return ""
    return ('<div class="bang" tabindex="0" role="region" aria-label="Bảng, cuộn ngang nếu cần"><table><thead><tr>' + "".join(f'<th scope="col">{e(c)}</th>' for c in b["cot"]) +
            "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{dam(c)}</td>" for c in r) + "</tr>" for r in b["dong"]) + "</tbody></table></div>")
def muc(ma, so, ten, noi, them=""): return f'<section class="khoi {them}" id="{ma}"><h2><span class="stt">{so}</span>{ten}</h2>{noi}</section>'
def trang_bai(lop, b):
    goc = "../../"; M = MON[lop]; DS = [x for x in BAI[lop] if x["_hk"] == b["_hk"]]; i = DS.index(b); th = b.get("thuc_hanh"); bo = b["_bo"]
    ml = []; than = []; stt = [0]
    def them(ma, ten, noi, lop_css=""):
        stt[0] += 1; s = f"{stt[0]:02d}"; than.append(muc(ma, s, ten, noi, lop_css)); ml.append(f'<a href="#{ma}"><i>{s}</i>{ten}</a>')
    them("can-dat", "Em cần đạt gì?", ul(b["muc_tieu"]))
    them("khoi-dong", "Khởi động", f'<p class="goi-mo">{e(b.get("goi_mo") or b.get("mo_dau", ""))}</p><p class="nho">Em thử trả lời trong đầu hoặc ghi ra vở trước khi học tiếp.</p>')
    kp = []
    if th:
        kp.append(f'<div class="y-nho"><h3>Mục đích</h3><p>{dam(th["muc_dich"])}</p></div><div class="y-nho"><h3>Các yếu tố trong thí nghiệm</h3>{ul(th["bien"])}</div>'
                  f'<div class="y-nho du-doan"><h3>Dự đoán trước khi làm</h3><p>{dam(th["du_doan"])}</p></div>')
    for k, p in enumerate(b["phan"]):
        ng = ""
        if p.get("trang"): ng = f'<p class="nguon">SGK trang {e(str(p["trang"]))}' + (f' · xem {e(p["hinh"])}' if p.get("hinh") else "") + '</p>'
        dn = f'<p class="de-nham"><b>Dễ nhầm:</b><span>{dam(p["de_nham"])}</span></p>' if p.get("de_nham") else ""
        gc = f'<p class="luu-y">{dam(p["ghi_chu"])}</p>' if p.get("ghi_chu") else ""
        truoc = p.get("y", []) if p.get("y2") or p.get("bang_sau") or not p.get("bang") else []
        sau = p.get("y2", []) if p.get("y2") else ([] if truoc or not p.get("bang") else p.get("y", []))
        hd = "".join(f'<details class="hoi-dap"><summary><b>Dừng lại và trả lời:</b> {dam(q)}</summary><p><b>Đối chiếu:</b> {dam(a)}</p></details>' for q, a in p.get("hoi", []))
        kp.append(f'<div class="y-nho" id="phan-{k+1}"><h3>{e(p["tieu_de"])}</h3>{ng}{ul(truoc)}{bang(p.get("bang"))}{ul(sau)}{dn}{gc}{hd}</div>')
    if th:
        kp.append(f'<div class="y-nho"><h3>Đọc bảng kết quả</h3><p>{dam(th["doc_bang"])}</p></div><div class="y-nho"><h3>Nguồn sai số thường gặp</h3>{ul(th["sai_so"])}</div>'
                  f'<div class="y-nho gv"><h3>Phần cần giáo viên hướng dẫn</h3><p>{dam(th["gv"])}</p></div>')
    if b.get("tu_giai_thich"):
        kp.append(f'<div class="y-nho tu-gt"><h3>Tự giải thích</h3><p>{dam(b["tu_giai_thich"])}</p><p class="nho">Làm xong, em đối chiếu với phần Ghi nhớ bên dưới.</p></div>')
    them("kham-pha", "Thực hành" if th else "Khám phá kiến thức", "".join(kp))
    gn = ul(b.get("doc_nhanh", []), "cot-loi")
    if b.get("so_do"):
        t, svg, cg = SO_DO[b["so_do"]]
        gn += f'<figure class="so-do"><button type="button" class="phong" aria-label="Phóng to sơ đồ: {e(t)}">{svg}</button><figcaption><b>{e(t)}.</b> {e(cg)}</figcaption></figure>'
    if b.get("de_nham") and isinstance(b["de_nham"], list): gn += '<h3>Điểm dễ nhầm</h3>' + "".join(f'<p class="de-nham"><b>Dễ nhầm:</b><span>{dam(x)}</span></p>' for x in b["de_nham"])
    gn += '<h3>Thuật ngữ then chốt</h3><ul class="tn">' + "".join(f"<li><b>{e(a)}</b><span>{e(c)}</span></li>" for a, c in b["thuat_ngu"]) + "</ul>"
    them("ghi-nho", "Ghi nhớ", gn)
    nn = len(bo["nhanh"]); nc = len(bo["cau"])
    if nc:
        lt = (f'<p class="nho">Chọn câu trả lời rồi bấm “Kiểm tra”. Kết quả chỉ lưu trên máy này và không tính điểm. Các câu đang chờ thầy duyệt.</p><div id="luyen" data-bo="{bo["bo"]}"><p class="nho">Cần bật JavaScript để làm phần luyện tập.</p></div>'
              + (f'<p class="them-luyen"><a class="nut phu" href="{goc}luyen-tap/?bo={bo["bo"]}">Ôn theo bài · {nc} câu {BT["mui"]}</a></p>' if nc > nn else ""))
    else: lt = '<p class="trong"><b>Chưa có câu luyện tập</b>Bài này chưa có câu hỏi hợp lệ trong ngân hàng.</p>'
    them("luyen-tap", "Luyện tập", lt)
    vd = b["van_dung"]
    if isinstance(vd, dict):
        v = (f'<p class="vd-cau">{dam(vd["cau"])}</p><label class="vd-o"><span>Ghi nhanh ý của em (không lưu, không gửi đi):</span><textarea rows="3" id="vd-nhap"></textarea></label>'
             f'<button type="button" class="nut phu" id="vd-nut" aria-expanded="false" aria-controls="vd-goi-y">Em đã thử trả lời · xem gợi ý</button><p class="goi-y" id="vd-goi-y" hidden><b>Gợi ý:</b> {dam(vd["goi_y"])}</p>')
    else: v = '<p class="nho">Làm vào vở, trao đổi với bạn và thầy trên lớp.</p><ol class="vd-ds">' + "".join(f"<li>{e(x)}</li>" for x in vd) + "</ol>"
    them("van-dung", "Vận dụng", v)
    tr = DS[i - 1] if i else None; sa = DS[i + 1] if i + 1 < len(DS) else None
    tdg = ('<p id="tdg-kq" class="tdg-kq">Em chưa làm phần Luyện tập của bài này.</p><div class="tdg-nut"><a class="nut phu" href="#kham-pha">Xem lại kiến thức</a>'
           f'<a class="nut phu" id="tdg-sai" hidden href="{goc}luyen-tap/?bo=cau-sai&amp;tu={bo["bo"]}">Ôn câu sai của bài này</a>'
           + (f'<a class="nut phu" href="../bai-{sa["so"]}/">Bài tiếp theo: Bài {sa["so"]} {BT["mui"]}</a>' if sa else "") +
           '</div><p class="xong-dong"><button type="button" class="nut vang" id="nut-xong" aria-pressed="false">Em đã học xong bài này</button><span class="nho">Mở bài chưa tính là hoàn thành. Em tự xác nhận khi đã học xong; có thể bỏ xác nhận bất cứ lúc nào.</span></p>')
    them("tu-danh-gia", "Tự đánh giá", tdg)
    ch = '<nav class="chuyen" aria-label="Chuyển bài">'
    if tr: ch += f'<a href="../bai-{tr["so"]}/"><small>← Bài trước</small><b>Bài {tr["so"]}. {e(tr["ten"])}</b></a>'
    if sa: ch += f'<a class="sau" href="../bai-{sa["so"]}/"><small>Bài tiếp →</small><b>Bài {sa["so"]}. {e(sa["ten"])}</b></a>'
    ch += "</nav>"
    chip = [TEN_HK[b["_hk"]]] if b["_hk"] else []
    if b["_loai"] == "th": chip.append("Bài thực hành")
    if b.get("tiet"): chip.append(f'{b["tiet"]} tiết' + (f' (tiết {b["tiet_ppct"]})' if b.get("tiet_ppct") else ""))
    chip += lich(b)
    chip.append(f'SGK trang {"–".join(str(x) for x in b["trang"])}' if b.get("trang") else "Chưa ghi trang SGK")
    if b.get("theo_sgk"):
        ghi_gv = ('<p class="thu-nghiem"><b>Bản thử nghiệm, chưa được thầy duyệt.</b> Nội dung do trợ lí tóm tắt theo sách giáo khoa (có ghi trang). Hình vẽ em xem trực tiếp trong sách. Em luôn đối chiếu với sách giáo khoa và bài giảng trên lớp.</p>'
                  '<p class="nhan-gv"><b>Ghi chú cho giáo viên:</b> sách nguồn là bản quét, chữ được máy nhận dạng nên có thể sót lỗi. Toàn bộ câu luyện tập của bài này do trợ lí soạn, không phải câu gốc từ ngân hàng của thầy, chờ thầy duyệt.</p>')
    elif moi(b):
        ghi_gv = ('<p class="thu-nghiem"><b>Bản thử nghiệm, chưa được thầy duyệt.</b> Nội dung do trợ lí soạn bám yêu cầu cần đạt của bài. Em luôn đối chiếu với sách giáo khoa và bài giảng trên lớp.</p>'
                  '<p class="nhan-gv"><b>Ghi chú cho giáo viên · Thiếu nguồn:</b> bài này chưa đối chiếu từng trang, hình và số liệu với sách giáo khoa; chưa ghi số trang. Câu luyện tập lấy từ ngân hàng tham khảo, đáp án đọc từ tệp nguồn, chờ thầy duyệt.'
                  + (' Bài chuẩn bị riêng từ tệp dự phòng, xếp theo lịch 70 tiết.' if b.get("du_phong") else "") + '</p>')
    else: ghi_gv = '<p class="thu-nghiem"><b>Bản thử nghiệm.</b> Nội dung tóm tắt theo sách giáo khoa, đang chờ thầy rà soát. Hình vẽ xem trực tiếp trong sách.</p>'
    dd = f'<nav class="duong-dan" aria-label="Đường dẫn"><a href="{goc}">Trang chủ</a><span aria-hidden="true">›</span><a href="../{"?hk=%d" % b["_hk"] if b["_hk"] else ""}" id="ve-lop">{M["ten"]}{" · " + TEN_HK[b["_hk"]] if b["_hk"] else ""}</a><span aria-hidden="true">›</span><span>Bài {b["so"]}</span></nav>'
    html_ = (dau(goc, lop) + f'<div class="tieu-de-trang"><div class="khung">{dd}<h1>Bài {b["so"]}. {e(b["ten"])}</h1><p>{e(b["chuong"])}</p>'
             f'<div class="chip-day">{"".join(f"<span class=chip>{e(x)}</span>" for x in chip)}<span class="chip tt-bai" id="tt-bai" hidden></span></div></div></div>'
             f'<div class="ve-lam" id="ve-lam" hidden><div class="khung"><a class="nut vang" href="#">← Trở về làm lại câu hỏi</a></div></div>'
             f'<main id="noi-dung" data-trang="bai" data-k="{khoa(lop, b)}" data-bo="{bo["bo"]}" data-ten="Bài {b["so"]}. {e(b["ten"])}"><div class="khung">{ghi_gv}'
             f'<div class="bai"><nav class="muc-luc" aria-label="Mục lục bài"><button type="button" class="ml-nut" aria-expanded="false" aria-controls="ml-ds">Trong bài này {BT["xuong"]}</button><div class="ml-ds" id="ml-ds">{"".join(ml)}</div>'
             f'<div class="ml-td"><span id="ml-td-chu">Tiến độ đọc</span><span class="thanh"><i id="ml-td"></i></span></div></nav><div class="bai-than">{"".join(than)}{ch}</div></div></div></main>'
             '<dialog class="phong-to" id="phong-to" aria-label="Hình phóng to"><form method="dialog"><button class="nut-bt" aria-label="Đóng hình phóng to">' + BT["x"] + '</button></form><div id="phong-to-noi"></div></dialog>')
    mt = f'{M["ten"]}, Bài {b["so"]}. {b["ten"]}: kiến thức cốt lõi, điểm dễ nhầm, luyện tập và vận dụng.'
    ghi(f'{lop}/bai-{b["so"]}/index.html', khung(f'Bài {b["so"]}. {b["ten"]} · {M["ten"]}', mt, goc, html_, (f'du-lieu/bo/{bo["bo"]}.js', "cau.js", "bai-hoc.js")))

# ---------- Phòng luyện ----------
def trang_luyen():
    than = (dau("../") + '<div class="tieu-de-trang gon"><div class="khung"><nav class="duong-dan" aria-label="Đường dẫn"><a href="../">Trang chủ</a><span aria-hidden="true">›</span><span>Phòng luyện</span></nav><h1 id="pl-ten">Phòng luyện</h1><p id="pl-phu"></p></div></div>'
            '<main id="noi-dung" data-trang="luyen"><div class="khung"><div id="pl" class="pl"><p class="nho">Cần bật JavaScript để luyện tập.</p></div></div></main>'
            '<dialog class="phong-to" id="phong-to" aria-label="Hình phóng to"><form method="dialog"><button class="nut-bt" aria-label="Đóng hình phóng to">' + BT["x"] + '</button></form><div id="phong-to-noi"></div></dialog>')
    ghi("luyen-tap/index.html", khung("Phòng luyện · Cổng học tập Sinh học Thầy Hai", "Luyện theo bài, ôn tập tổng hợp, ôn câu sai và thử thách hôm nay.", "../", than, ("cau.js", "luyen.js")))

def trang_404():
    than = (dau("/") + '<div class="tieu-de-trang"><div class="khung"><h1>Không tìm thấy trang</h1><p>Đường dẫn này không có trong cổng.</p></div></div>'
            '<main id="noi-dung"><div class="khung"><a class="nut phu" href="/">← Về trang chủ</a></div></main>')
    ghi("404.html", khung("Không tìm thấy trang · Cổng học tập Sinh học Thầy Hai", "Không tìm thấy trang.", "/", than))

# ---------- Dữ liệu cho trình duyệt ----------
def du_lieu_js():
    bo_dir = G / "assets" / "du-lieu" / "bo"; bo_dir.mkdir(parents=True, exist_ok=True)
    for f in bo_dir.glob("*.js"): f.unlink()
    for ma, bo in BO.items():
        (bo_dir / f"{ma}.js").write_text("THAYHAI_NAP(" + json.dumps(bo, ensure_ascii=False, separators=(",", ":")) + ");\n", encoding="utf-8")
    bai = []
    for lop in BAI:
        for b in BAI[lop]:
            tk = " ".join([b["chuong"]] + [t[0] for t in b["thuat_ngu"]] + [p["tieu_de"] for p in b["phan"]])
            bai.append({"k": khoa(lop, b), "lop": lop, "hk": b["_hk"], "so": b["so"], "ten": b["ten"], "ch": b["chuong"], "loai": b["_loai"], "url": f'{lop}/bai-{b["so"]}/', "bo": b["_bo"]["bo"],
                        "ids": [q["id"] for q in b["_bo"]["cau"] if CH.get("dung_cau_cho_duyet") or q.get("tt") == "đã duyệt"], "tk": khong_dau(tk)})
    ml = {"ch": {"hk": CH.get("hoc_ki_mac_dinh", 1), "pb": CH.get("phien_ban_cau_hoi", 1), "thu_nghiem": bool(CH.get("dung_cau_cho_duyet"))},
          "mon": {k: v["ten"] for k, v in MON.items()}, "bai": bai, "hsg": [t for c in HSG for t in c["tim"]],
          "th": [{"bo": t["bo"], "ten": t["ten"], "lop": t["lop"], "hk": t["hk"], "n": len(t["tham_chieu"])} for t in list(TONG_HOP) + list(CHUONG.values())]}
    (G / "assets" / "du-lieu" / "muc-luc.js").write_text("window.THAYHAI_ML=" + json.dumps(ml, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")

import tao_hsg
HSG = tao_hsg.chay(globals())
trang_chu(); [trang_muc(m) for m in D["muc"]]; [trang_bai(l, b) for l in BAI for b in BAI[l]]; trang_luyen(); trang_404(); du_lieu_js()
print("Đã tạo", 3 + len(D["muc"]) + sum(len(x) for x in BAI.values()), "trang;", len(BO), "bộ câu hỏi;",
      {l: {hk: (so_bai(l, hk), sum(len(b["_bo"]["cau"]) for b in BAI[l] if b["_hk"] == hk)) for hk in sorted({b["_hk"] for b in BAI[l]})} for l in BAI})
for c in HSG: print("HSG", c["ten"], "· bài đã có:", c["co"], "· câu:", c["cau"], "· tự luận:", c["tl"], "·", c["trang"], "trang")
