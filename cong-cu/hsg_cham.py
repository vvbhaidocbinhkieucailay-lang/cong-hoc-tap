"""Máy chấm tự luận theo ý (nhóm từ khóa). Bản Python dùng để tự kiểm dữ liệu khi tạo trang;
bản chạy trên trình duyệt nằm trong assets/hsg.js và phải cho cùng kết quả (kiểm ở hsg/kt/hsg_e2e.js).
Mỗi tiêu chí có "tk": danh sách nhóm ý. Một nhóm = các cách diễn đạt thay thế, ngăn bằng "|".
Trong một cách diễn đạt, dấu "+" nối các cụm phải cùng xuất hiện trong một câu (hoặc hai câu liền nhau)."""
import json, math, pathlib, re

_DN = json.loads((pathlib.Path(__file__).parent / "hsg" / "dong-nghia.json").read_text(encoding="utf-8"))["cap"]
_SUB = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
_SUP = {"⁰": "0", "¹": "1", "²": "2", "³": "3", "⁴": "4", "⁵": "5", "⁶": "6", "⁷": "7", "⁸": "8", "⁹": "9", "ⁿ": "n", "ˣ": "x", "ᵏ": "k", "ᵃ": "a", "⁺": "", "⁻": ""}
import unicodedata

def chuan(s):
    """Chữ thường, bỏ dấu, chỉ giữ chữ và số, quy các cách viết khác về một. Trả về chuỗi có dấu cách ở hai đầu."""
    s = str(s or "").lower().translate(_SUB)
    s = "".join((" " + _SUP[c]) if c in _SUP else c for c in s)
    s = re.sub("[\u0300-\u036f]", "", unicodedata.normalize("NFD", s)).replace("đ", "d")
    s = " " + re.sub(r"[^a-z0-9]+", " ", s).strip() + " "
    s = re.sub(r"([a-z]{3,})ase ", r"\1aza ", s)
    for a, b in _DN:
        a, b = f" {a} ", f" {b} "
        while a in s and a != b: s = s.replace(a, b)
    return s

def tach(bai): return [c for c in (chuan(x) for x in re.split(r"[.;!?]+(?=\s|$)|\n+", str(bai or ""))) if c.strip()]

def cham(tc, bai, de=""):
    """Trả về (điểm máy chấm, [nhóm ý nào đã thấy]). Câu nào của bài làm chỉ chép lại đề thì không được tính."""
    D = " ".join(x.strip() for x in tach(de)); D = f" {D} " if D else ""
    C = [c for c in tach(bai) if not (D and len(c) > 12 and c in D)]
    def co(alt):
        ps = [chuan(p) for p in alt.split("+")]; ps = [p for p in ps if p.strip()]
        if not ps: return False
        for i, c in enumerate(C):
            for v in (c, c + (C[i + 1] if i + 1 < len(C) else "")):
                if all(p in v for p in ps): return True
        return False
    kq = [any(co(a) for a in g.split("|")) for g in tc["tk"]]
    buoc = tc.get("buoc", 0.25)
    return math.floor(tc["diem"] * sum(kq) / len(kq) / buoc + 1e-9) * buoc, kq
