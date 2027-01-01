#!/usr/bin/env python3
"""Tạo các trang tĩnh của cổng từ cong-cu/du-lieu.json.
Chạy: python3 cong-cu/tao_trang.py (từ thư mục gốc của kho)."""
import json, html, pathlib
G = pathlib.Path(__file__).resolve().parent.parent
D = json.loads((G / "cong-cu" / "du-lieu.json").read_text(encoding="utf-8"))
e = html.escape
PHONG = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&display=swap" rel="stylesheet">')
KY_HIEU = {"10": "10", "11": "11", "12": "12", "hsg": "HSG", "thi": "THI", "lab": "LAB", "english": "ENG"}

def dem(ma):
    return [h for h in D["hoc_lieu"] if ma in h["muc"]]

def dau(goc, hien=""):
    nav = "".join(
        f'<a href="{goc}{m["ma"]}/"{" aria-current=\"page\"" if m["ma"] == hien else ""}>{e(m["ten"])}</a>'
        for m in D["muc"])
    return (f'<a class="bo-qua" href="#noi-dung">Bỏ qua điều hướng</a>'
            f'<header class="dau"><div class="khung"><a class="ten-cong" href="{goc}">Sinh học <span>Thầy Hai</span></a>'
            f'<nav aria-label="Các khu học tập">{nav}</nav></div></header>')

CHAN = ('<footer class="chan"><div class="khung"><p>Giáo viên Võ Văn Bé Hai · Trường THPT Đốc Binh Kiều – Cai Lậy</p>'
        '<p>Cổng đang trong giai đoạn thử nghiệm, nội dung sẽ được bổ sung dần.</p></div></footer>')

def khung(tieu_de, mo_ta, goc, than):
    return (f'<!doctype html>\n<html lang="vi">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>{e(tieu_de)}</title>\n<meta name="description" content="{e(mo_ta)}">\n'
            f'<meta property="og:title" content="{e(tieu_de)}">\n<meta property="og:description" content="{e(mo_ta)}">\n'
            f'<meta name="theme-color" content="#0d7a4c">\n<link rel="icon" href="{goc}assets/bieu-tuong.svg" type="image/svg+xml">\n{PHONG}\n<link rel="stylesheet" href="{goc}assets/style.css">\n'
            f'</head>\n<body>\n{than}\n{CHAN}\n</body>\n</html>\n')

def the_muc(m, goc):
    n = len(dem(m["ma"]))
    phu = f"{n} học liệu" if n else "Đang chuẩn bị"
    lop = "the" + (" khac" if m["nhom"] == "khac" else "")
    return (f'<li><a class="{lop}" href="{goc}{m["ma"]}/"><span class="so" aria-hidden="true">{KY_HIEU[m["ma"]]}</span>'
            f'<span><b>{e(m["ten"])}</b><small>{e(m["mo_ta"])} {phu}.</small></span>'
            f'<span class="mui" aria-hidden="true">→</span></a></li>')

HINH = '''<svg viewBox="0 0 300 260" role="img" aria-label="Hình minh họa tế bào">
<ellipse cx="150" cy="130" rx="138" ry="112" fill="#ffffff" fill-opacity=".10" stroke="#ffffff" stroke-opacity=".55" stroke-width="3"/>
<ellipse cx="150" cy="130" rx="124" ry="99" fill="none" stroke="#ffffff" stroke-opacity=".25" stroke-width="2" stroke-dasharray="3 7"/>
<circle cx="128" cy="122" r="46" fill="#ffffff" fill-opacity=".16" stroke="#ffffff" stroke-opacity=".7" stroke-width="2.5"/>
<circle cx="118" cy="114" r="15" fill="#bff0d6"/>
<g fill="#9fe3c1" stroke="#ffffff" stroke-opacity=".6" stroke-width="1.5">
<ellipse cx="214" cy="88" rx="26" ry="13" transform="rotate(-24 214 88)"/>
<ellipse cx="226" cy="168" rx="24" ry="12" transform="rotate(32 226 168)"/>
<ellipse cx="96" cy="196" rx="22" ry="11" transform="rotate(-12 96 196)"/>
</g>
<g fill="none" stroke="#ffffff" stroke-opacity=".7" stroke-width="2" stroke-linecap="round">
<path d="M196 88c6-5 12 3 18-2s12 3 18-2"/><path d="M210 164c6 6 12-2 17 4s10-1 15 5"/><path d="M80 197c5-4 10 3 15-1s10 3 16-1"/>
<path d="M168 196c12-10 26-8 38 0M172 208c10-8 22-7 31 0"/>
</g>
<g fill="#ffffff" fill-opacity=".8"><circle cx="70" cy="96" r="4"/><circle cx="186" cy="136" r="4"/><circle cx="150" cy="58" r="4"/><circle cx="244" cy="128" r="4"/><circle cx="146" cy="206" r="4"/><circle cx="56" cy="150" r="4"/></g>
</svg>'''

def trang_chu():
    lop = "".join(the_muc(m, "") for m in D["muc"] if m["nhom"] == "lop")
    khac = "".join(the_muc(m, "") for m in D["muc"] if m["nhom"] == "khac")
    than = (dau("") +
        '<div class="mo-dau"><div class="khung"><div><p class="truong">Trường THPT Đốc Binh Kiều – Cai Lậy</p>'
        '<h1>Cổng học tập Sinh học Thầy Hai</h1>'
        '<p>Nơi tập hợp học liệu, bài ôn tập và đề luyện môn Sinh học cho học sinh lớp 10, 11 và 12.</p></div>'
        f'{HINH}</div></div>'
        '<main id="noi-dung"><div class="khung">'
        '<section aria-labelledby="chon-lop"><h2 id="chon-lop">Chọn lớp của em</h2>'
        '<p class="ghi">Mỗi lớp có trang riêng, mở được trên điện thoại và máy tính.</p>'
        f'<ul class="luoi">{lop}</ul></section>'
        '<section aria-labelledby="khu-khac"><h2 id="khu-khac">Các khu khác</h2>'
        '<p class="ghi">Bồi dưỡng, luyện thi, thí nghiệm và tiếng Anh.</p>'
        f'<ul class="luoi bon">{khac}</ul></section>'
        '</div></main>')
    mt = "Cổng học tập Sinh học Thầy Hai: học liệu, bài ôn tập và đề luyện cho học sinh lớp 10, 11, 12 Trường THPT Đốc Binh Kiều – Cai Lậy."
    (G / "index.html").write_text(khung("Cổng học tập Sinh học Thầy Hai", mt, "", than), encoding="utf-8")

def trang_muc(m):
    ds = dem(m["ma"])
    if ds:
        muc = "".join(
            f'<li><a class="the" href="{D["goc_cu"]}{h["kho"]}/" target="_blank" rel="noopener">'
            f'<span><span class="nhan">{e(h["loai"])}</span><b>{e(h["ten"])}</b><small>{e(h["mo_ta"])}</small></span>'
            f'<span class="mui" aria-hidden="true">↗</span><span class="bo-qua"> (mở ở thẻ mới)</span></a></li>' for h in ds)
        noi = (f'<h2>Học liệu hiện có</h2><p class="ghi">Mỗi học liệu mở ở một thẻ mới, theo đường dẫn cũ của nó.</p>'
               f'<ul class="ds">{muc}</ul>')
    else:
        noi = '<div class="trong"><b>Chưa có học liệu</b>Khu này đang được chuẩn bị. Thầy sẽ cập nhật sau.</div>'
    than = (dau("../", m["ma"]) +
        f'<div class="tieu-de-trang"><div class="khung"><a href="../">← Trang chủ</a><h1>{e(m["ten"])}</h1><p>{e(m["mo_ta"])}</p></div></div>'
        f'<main id="noi-dung"><div class="khung">{noi}</div></main>')
    p = G / m["ma"]; p.mkdir(exist_ok=True)
    (p / "index.html").write_text(khung(f'{m["ten"]} · Cổng học tập Sinh học Thầy Hai', m["mo_ta"], "../", than), encoding="utf-8")

def trang_404():
    than = (dau("/") + '<div class="tieu-de-trang"><div class="khung"><h1>Không tìm thấy trang</h1>'
            '<p>Đường dẫn này không có trong cổng.</p></div></div>'
            '<main id="noi-dung"><div class="khung"><a href="/">← Về trang chủ</a></div></main>')
    (G / "404.html").write_text(khung("Không tìm thấy trang · Cổng học tập Sinh học Thầy Hai", "Không tìm thấy trang.", "/", than), encoding="utf-8")

trang_chu(); [trang_muc(m) for m in D["muc"]]; trang_404()
print("Đã tạo", 2 + len(D["muc"]), "trang")
