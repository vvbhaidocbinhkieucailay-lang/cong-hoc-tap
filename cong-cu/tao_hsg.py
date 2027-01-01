"""Tạo các trang Học sinh giỏi từ dữ liệu trong cong-cu/hsg/<mã chuyên đề>/.
Được gọi từ tao_trang.py:  tao_hsg.chay(globals()).  Không chạy riêng.
Dữ liệu một chuyên đề: chuyen-de.json, bai-NN.json, cau/bai-NN.json, ngu-canh.json,
dau-vao.json, de-1.json, de-2.json, tiet-mau.json, hinh/*.svg.  Thiếu bài nào thì bài đó hiện "Đang soạn"."""
import json, html, pathlib, re

e = html.escape
MAU = ["#0d7a4c", "#0b5fae", "#c98a00", "#8a3ffc"]

def _doc(f): return json.loads(f.read_text(encoding="utf-8"))
def _so(x): return ("%g" % x).replace(".", ",")
def dam(t): return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", e(t))

# ---------- Biểu đồ tự vẽ ----------
def bieu_do(b):
    """Biểu đồ cột (có thể kèm sai số) hoặc đường. Luôn có tên trục và đơn vị."""
    W, H, L, R, T, B = 720, 400, 78, 20, 46, 92
    day, nhan = b["day"], b["nhan"]
    dong = max(len(str(nh).split("|")) for nh in nhan) if b["loai"] == "cot" else 1   # nhãn cột nhiều dòng: nới đáy để tên trục không đè nhãn
    H += 17 * (dong - 1); B += 17 * (dong - 1); pw, ph = W - L - R, H - T - B
    mx = b.get("max") or max(v + (d.get("ss") or [0] * len(nhan))[i] for d in day for i, v in enumerate(d["gt"])) * 1.15
    buoc = b.get("buoc") or mx / 5
    y = lambda v: T + ph - ph * v / mx
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{e(b["td"])}"><title>{e(b["td"])}</title>'
         f'<rect width="{W}" height="{H}" fill="#fff"/><text x="{W / 2}" y="24" text-anchor="middle" font-size="17" font-weight="600" fill="#14261d">{e(b["td"])}</text>']
    v = 0
    while v <= mx + 1e-9:
        o.append(f'<line x1="{L}" y1="{y(v):.1f}" x2="{W - R}" y2="{y(v):.1f}" stroke="#d5e5db"/><text x="{L - 8}" y="{y(v) + 5:.1f}" text-anchor="end" font-size="14" fill="#455a4f">{_so(round(v, 4))}</text>')
        v += buoc
    o.append(f'<line x1="{L}" y1="{T}" x2="{L}" y2="{T + ph}" stroke="#14261d" stroke-width="1.5"/><line x1="{L}" y1="{T + ph}" x2="{W - R}" y2="{T + ph}" stroke="#14261d" stroke-width="1.5"/>')
    o.append(f'<text transform="translate(20 {T + ph / 2}) rotate(-90)" text-anchor="middle" font-size="15" fill="#14261d">{e(b["truc_y"])}</text>')
    o.append(f'<text x="{L + pw / 2}" y="{H - 34}" text-anchor="middle" font-size="15" fill="#14261d">{e(b["truc_x"])}</text>')
    n = len(nhan)
    if b["loai"] == "cot":
        o_nhom = pw / n; rc = min(70, o_nhom * 0.72 / len(day))
        for i, nh in enumerate(nhan):
            cx = L + o_nhom * (i + .5)
            for k, t in enumerate(str(nh).split("|")): o.append(f'<text x="{cx:.1f}" y="{T + ph + 20 + 17 * k}" text-anchor="middle" font-size="14" fill="#14261d">{e(t)}</text>')
            for j, d in enumerate(day):
                x = cx - rc * len(day) / 2 + rc * j; g = d["gt"][i]
                o.append(f'<rect x="{x + 2:.1f}" y="{y(g):.1f}" width="{rc - 4:.1f}" height="{T + ph - y(g):.1f}" fill="{MAU[j]}"/>')
                ss = (d.get("ss") or [0] * n)[i]
                if ss:
                    xm = x + rc / 2
                    o.append(f'<path d="M{xm:.1f} {y(g + ss):.1f}V{y(g - ss):.1f}M{xm - 6:.1f} {y(g + ss):.1f}h12M{xm - 6:.1f} {y(g - ss):.1f}h12" stroke="#14261d" stroke-width="1.5" fill="none"/>')
                o.append(f'<text x="{x + rc / 2:.1f}" y="{y(g + ss) - 6:.1f}" text-anchor="middle" font-size="14" font-weight="600" fill="#14261d">{_so(g)}</text>')
    else:
        xs = b.get("x") or list(range(n)); x0, x1 = min(xs), max(xs)
        X = lambda v: L + pw * (v - x0) / (x1 - x0)
        for i, nh in enumerate(nhan): o.append(f'<line x1="{X(xs[i]):.1f}" y1="{T + ph}" x2="{X(xs[i]):.1f}" y2="{T + ph + 5}" stroke="#14261d"/><text x="{X(xs[i]):.1f}" y="{T + ph + 21}" text-anchor="middle" font-size="14" fill="#14261d">{e(str(nh))}</text>')
        for vx, ten in b.get("moc", []):
            o.append(f'<line x1="{X(vx):.1f}" y1="{T}" x2="{X(vx):.1f}" y2="{T + ph}" stroke="#b3261e" stroke-dasharray="5 4"/><text x="{min(X(vx), W - 6 - 3.6 * len(ten)):.1f}" y="{T - 7}" text-anchor="middle" font-size="13" fill="#b3261e">{e(ten)}</text>')
        for j, d in enumerate(day):
            pts = " ".join(f"{X(xs[i]):.1f},{y(g):.1f}" for i, g in enumerate(d["gt"]))
            o.append(f'<polyline points="{pts}" fill="none" stroke="{MAU[j]}" stroke-width="3"{" stroke-dasharray=\"9 5\"" if j else ""}/>')
            for i, g in enumerate(d["gt"]): o.append(f'<circle cx="{X(xs[i]):.1f}" cy="{y(g):.1f}" r="4.5" fill="{MAU[j]}"/>')
    if len(day) > 1 or day[0].get("ten"):
        x = L
        for j, d in enumerate(day):
            o.append(f'<rect x="{x}" y="{H - 20}" width="16" height="12" fill="{MAU[j]}"/><text x="{x + 22}" y="{H - 9}" font-size="14" fill="#14261d">{e(d.get("ten", ""))}</text>')
            x += 40 + 8.2 * len(d.get("ten", ""))
    o.append("</svg>")
    return "".join(o)

class ChuyenDe:
    def __init__(self, thu_muc, T):
        self.T, self.tm = T, thu_muc
        self.cd = _doc(thu_muc / "chuyen-de.json"); self.ma = self.cd["ma"]
        self.nc_goc = _doc(thu_muc / "ngu-canh.json") if (thu_muc / "ngu-canh.json").exists() else {}
        self.bai = {}; self.cau = []; self.de = {}; self.loi = []
        for b in self.cd["bai"]:
            f = thu_muc / f'bai-{b["so"]:02d}.json'
            if f.exists():
                d = _doc(f); assert d["so"] == b["so"], f
                self.bai[b["so"]] = d
                for q in _doc(thu_muc / "cau" / f'bai-{b["so"]:02d}.json'): q.update(bo="luyen", bai=b["so"]); self.cau.append(q)
        for ma, tep in (("dau-vao", "dau-vao.json"), ("thi-1", "de-1.json"), ("thi-2", "de-2.json")):
            f = thu_muc / tep
            if not f.exists(): continue
            d = _doc(f); d["ma"] = ma
            for m in d["muc"]:
                for q in m["cau"]: q["bo"] = ma; self.cau.append(q)
                m["cau"] = [q["id"] for q in m["cau"]]
            self.de[ma] = d
        self.tiet = _doc(thu_muc / "tiet-mau.json") if (thu_muc / "tiet-mau.json").exists() else None
        for q in self.cau: q.setdefault("tt", "chờ giáo viên duyệt"); q.setdefault("diem", 1)

    # ----- Hình, bảng -----
    def hinh(self, h):
        if "bieu_do" in h: svg = bieu_do(h["bieu_do"])
        else:
            f = self.tm / "hinh" / h["tep"]; assert f.exists(), f"Thiếu hình {f}"
            svg = re.sub(r"<\?xml.*?\?>\s*", "", f.read_text(encoding="utf-8")).strip()
        return {"svg": svg, "td": h.get("td", ""), **({"ghi": h["ghi"]} if h.get("ghi") else {})}
    def du_lieu(self, x):
        if not x: return None
        r = {k: x[k] for k in ("van", "bang", "mo_phong") if x.get(k)}
        if x.get("hinh"): r["hinh"] = [self.hinh(h) for h in x["hinh"]]
        return r
    @staticmethod
    def bang_html(b):
        dau = "".join(f'<th scope="col">{e(c)}</th>' for c in b["cot"])
        than = "".join("<tr>" + "".join((f'<th scope="row">{e(str(c))}</th>' if i == 0 else f"<td>{e(str(c))}</td>") for i, c in enumerate(r)) + "</tr>" for r in b["dong"])
        return (f'<figure class="hsg-dl">' + (f'<figcaption class="hsg-dl-td">{e(b["td"])}</figcaption>' if b.get("td") else "") +
                f'<div class="bang"><table><thead><tr>{dau}</tr></thead><tbody>{than}</tbody></table></div>' + (f'<p class="nho">{e(b["ghi"])}</p>' if b.get("ghi") else "") + "</figure>")
    @staticmethod
    def hinh_html(h):
        return (f'<figure class="hsg-dl hsg-hinh"><button type="button" class="hsg-zoom" data-tinh aria-label="Phóng to hình"><div class="hsg-svg">{h["svg"]}</div></button>'
                f'<figcaption class="nho">{e(h["td"])} Bấm vào hình để phóng to.</figcaption>' + (f'<p class="nho">{e(h["ghi"])}</p>' if h.get("ghi") else "") + "</figure>")
    def dl_html(self, x):
        d = self.du_lieu(x)
        if not d: return ""
        o = f'<p class="hsg-nc">{e(d["van"])}</p>' if d.get("van") else ""
        o += "".join(self.bang_html(b) for b in d.get("bang", [])) + "".join(self.hinh_html(h) for h in d.get("hinh", []))
        if d.get("mo_phong"): o += '<p class="nho">Số liệu mô phỏng do trợ lí soạn để luyện tập, không phải kết quả đo thật.</p>'
        return o

    # ----- Kiểm tra dữ liệu -----
    def kiem(self):
        L = self.loi.append; cd = self.cd; ids = set(); KY = cd["ky"]
        for q in self.cau:
            i = q.get("id", "?")
            if i in ids: L(f"Trùng mã {i}")
            ids.add(i)
            for k in ("id", "kn", "ky", "dk", "loai", "q", "gt", "nguon", "bai"):
                if q.get(k) in (None, ""): L(f"{i}: thiếu {k}")
            if q.get("kn") not in cd["kn"]: L(f"{i}: kỹ năng {q.get('kn')}")
            if q.get("ky") not in KY or KY[q["ky"]]["kn"] != q.get("kn"): L(f"{i}: kỹ năng con {q.get('ky')} không thuộc {q.get('kn')}")
            lo = q.get("loai")
            if lo == "nlc":
                if len(q.get("a", [])) != 4 or q.get("d") not in range(4) or len(set(q["a"])) != 4: L(f"{i}: phương án")
            elif lo == "ds":
                if not (len(q.get("y", [])) == len(q.get("d", [])) == len(q.get("gty", [])) >= 2) or not all(isinstance(x, bool) for x in q["d"]): L(f"{i}: ý đúng/sai")
            elif lo == "tln":
                if not isinstance(q.get("d"), (int, float)) or "dv" not in q: L(f"{i}: đáp số hoặc đơn vị")
            else: L(f"{i}: loại {lo}")
            if q["bo"] == "luyen" and not q.get("goi_y"): L(f"{i}: thiếu gợi ý")
            if not (q.get("loi") or q.get("loi_chung")): L(f"{i}: thiếu lỗi thường gặp")
            if q.get("nc") and q["nc"] not in self.nc_goc: L(f"{i}: ngữ cảnh {q['nc']}")
            if q.get("on"):
                m = re.match(r"bai-(\d\d)/#([\w-]+)$", q["on"])
                if not m or int(m.group(1)) not in self.bai: L(f"{i}: liên kết ôn {q['on']} chưa có bài")
                elif m.group(2) not in self.neo(int(m.group(1))): L(f"{i}: neo {q['on']} không tồn tại")
            elif q["bai"] in self.bai: L(f"{i}: thiếu liên kết ôn")
        for so in self.bai:
            ds = [q for q in self.cau if q["bo"] == "luyen" and q["bai"] == so]
            if len(ds) != 10: L(f"Bài {so}: {len(ds)} câu luyện, cần 10")
            if not any("du-lieu" in q.get("the", []) for q in ds): L(f"Bài {so}: chưa có câu đọc dữ liệu")
            if not any("gioi-han" in q.get("the", []) for q in ds): L(f"Bài {so}: chưa có câu giới hạn kết luận")
            for s in self.bai[so].get("sinh10", []):
                if not (self.T["G"] / s["url"] / "index.html").exists(): L(f"Bài {so}: liên kết Sinh 10 {s['url']} không tồn tại")
        Q = {q["id"]: q for q in self.cau}
        if "dau-vao" in self.de:
            ds = [Q[i] for m in self.de["dau-vao"]["muc"] for i in m["cau"]]
            if len(ds) != 16 or any(sum(q["kn"] == k for q in ds) != 4 for k in "ABCD"): L("Đầu vào: cần 16 câu, 4 câu mỗi kỹ năng")
        for ma in ("thi-1", "thi-2"):
            d = self.de.get(ma)
            if not d: continue
            if [m["diem"] for m in d["muc"]] != [3, 2, 2.5, 2.5]: L(f"{ma}: cơ cấu điểm phải là 3 + 2 + 2,5 + 2,5")
            for m in d["muc"]:
                if abs(sum(Q[i]["diem"] for i in m["cau"]) - m["diem"]) > 1e-9: L(f'{ma}: mục "{m["ten"]}" cộng điểm không khớp')
            tl = d.get("tu_luan")
            if tl:
                tong = 0
                for c in tl["cau"]:
                    s = sum(t["diem"] for t in c["tieu_chi"]); tong += s
                    if abs(s - c["diem"]) > 1e-9: L(f'{ma}: tiêu chí {c["ma"]} cộng {s}, cần {c["diem"]}')
                    for t in c["tieu_chi"]:
                        if t.get("buoc", 0.25) not in (0.25, 0.5) or abs(t["diem"] / t.get("buoc", 0.25) - round(t["diem"] / t.get("buoc", 0.25))) > 1e-9 or not t.get("can_cu"): L(f'{ma}: tiêu chí {t["y"]}')
                if abs(tong - 10) > 1e-9: L(f"{ma}: tự luận cộng {tong}, cần 10")
        if self.loi: raise SystemExit("LỖI DỮ LIỆU HSG:\n- " + "\n- ".join(self.loi))

    def neo(self, so):
        b = self.bai[so]
        return {"muc-tieu", "mo-dau", "cot-loi", "phan-tich", "vi-du", "tu-giai", "loi", "luyen", "nguon"} | {c["ma"] for c in b["cot_loi"]} | {p["ma"] for p in b.get("phan_tich", [])}

    # ----- Khung trang -----
    def trang(self, duong, tieu_de, mo_ta, duong_dan, h1, phu, than, trang, js=("du-lieu/hsg-%s.js", "hsg.js"), chip=True):
        T = self.T; sau = duong.count("/") ; goc = "../" * sau
        dd = "".join(f'<a href="{goc}{u}">{e(t)}</a><span aria-hidden="true">›</span>' for t, u in duong_dan)
        ch = '<div class="chip-day"><span class="chip">Học sinh giỏi</span><span class="chip tt-bai">Chờ giáo viên duyệt</span></div>' if chip else ""
        html_ = (T["dau"](goc, "hsg") + f'<div class="tieu-de-trang gon"><div class="khung"><nav class="duong-dan" aria-label="Đường dẫn"><a href="{goc}">Trang chủ</a><span aria-hidden="true">›</span>{dd}<span>{e(h1[0])}</span></nav>'
                 f'<h1 id="hsg-ten">{e(h1[1])}</h1><p id="hsg-phu">{e(phu)}</p>{ch}</div></div>'
                 f'<main id="noi-dung" data-trang="{trang}"><div class="khung">{than}</div></main>'
                 '<dialog class="phong-to" id="phong-to" aria-label="Hình phóng to"><form method="dialog"><button class="nut-bt" aria-label="Đóng hình phóng to">' + T["BT"]["x"] + '</button></form><div id="phong-to-noi"></div></dialog>')
        T["ghi"](duong + "index.html", T["khung"](tieu_de + " · Học sinh giỏi · Cổng học tập Sinh học Thầy Hai", mo_ta, goc, html_, js=tuple(j % self.ma if "%s" in j else j for j in js), css=("hsg.css",)))

    THU = ('<p class="thu-nghiem"><b>Bản thử nghiệm, chờ giáo viên duyệt.</b> Bài học, hình, số liệu mô phỏng, câu hỏi và lời giải trong mục này do trợ lí soạn theo trình tự bài giảng của thầy và đã đối chiếu với tài liệu nguồn ghi ở từng mục. '
           'Thầy chưa duyệt. Em luôn đối chiếu với bài giảng trên lớp.</p>')

    def ten_bai(self, b): return f'Bài {b["so"]:02d}. {b["ten"]}'

    # ----- Trang chuyên đề -----
    def trang_chuyen_de(self):
        cd = self.cd; g = f"hsg/{self.ma}/"; dau_tien = min(self.bai) if self.bai else None
        the = lambda href, ten, phu, lop="", id_="": f'<li><a class="{lop}" href="{href}"{f" id={id_}" if id_ else ""}><b>{ten}</b><small>{phu}</small></a></li>'
        luoi = ""
        if "dau-vao" in self.de: luoi += the("luyen/?de=dau-vao", "Kiểm tra đầu vào", "16 câu · 4 câu mỗi kỹ năng · không tính giờ")
        if dau_tien: luoi += the(f"bai-{dau_tien:02d}/", "Học tiếp", e(self.ten_bai(self.bai[dau_tien])), "chinh", "hsg-hoc-tiep")
        luoi += the("luyen/", "Luyện theo kỹ năng", "Bốn nhóm kỹ năng A–D · có gợi ý và phản hồi từng câu")
        if "thi-1" in self.de: luoi += the("#thi-thu", "Thi thử", f'{sum(1 for k in self.de if k.startswith("thi"))} đề · 25 phút · 10 điểm')
        luoi += the("tien-bo/", "Xem tiến bộ", "Theo chủ đề và theo kỹ năng · lưu trên máy của em")
        luoi += the("trinh-chieu/", "Trình chiếu", "Chữ lớn, toàn màn hình, hiện dần gợi ý và lời giải", "tc")
        ds = ""
        for b in cd["bai"]:
            so = b["so"]
            if so in self.bai:
                ds += (f'<li data-hsg-bai="{so}"><a class="the-hl" href="bai-{so:02d}/"><span><b>{e(self.ten_bai(b))}</b><small>{e(self.bai[so]["tom_tat"])}</small></span>'
                       f'<span class="hsg-tt">10 câu luyện</span><span class="mui" aria-hidden="true">{self.T["BT"]["mui"]}</span></a></li>')
            else:
                ds += f'<li><div class="the-hl cho"><span><b>{e(self.ten_bai(b))}</b><small>{e(b.get("mo_ta", ""))}</small></span><span class="hsg-tt">Đang soạn</span></div></li>'
        thi = ""
        for ma in ("thi-1", "thi-2"):
            d = self.de.get(ma)
            if d: thi += (f'<li><div class="the-hl"><span><b>{e(d["ten"])}</b><small>{e(d["tom_tat"])}</small></span></div><div class="cau-nut"><a class="nut chinh" href="luyen/?de={ma}">Bản tự luyện (chấm tự động)</a>'
                          + (f'<a class="nut phu" href="luyen/?de={ma}&amp;kieu=tl">Bản tự luận (viết, gửi thầy)</a>' if d.get("tu_luan") else "") + '</div></li>')
        than = (self.THU + f'<section class="khoi" aria-labelledby="bd"><h2 id="bd">Bắt đầu từ đâu</h2><div class="hsg-goi" id="hsg-goi"><p>{e(cd["gioi_thieu"])}</p></div><ul class="hsg-luoi">{luoi}</ul></section>'
                f'<section class="khoi" aria-labelledby="ds-bai"><h2 id="ds-bai">{len(cd["bai"])} bài của chuyên đề</h2><p class="nho">Đã có {len(self.bai)} bài: {", ".join(f"{s:02d}" for s in sorted(self.bai)) or "chưa có"}. Các bài còn lại đang soạn, chưa mở.</p><ul class="hsg-bai-ds">{ds}</ul></section>')
        if thi: than += (f'<section class="khoi" id="thi-thu" aria-labelledby="tt"><h2 id="tt">Thi thử</h2><p>Mỗi đề gồm 2 câu liên kết trong một tình huống, làm trong 25 phút, thang 10 điểm: Câu 1 giải thích cơ chế 3 điểm; Câu 2 gồm xử lí số liệu 2 điểm, đánh giá nhận định 2,5 điểm và đề xuất kiểm chứng 2,5 điểm.</p>'
                         f'<p class="nho">Bản tự luyện chấm tự động từng ý. Bản tự luận để em viết lập luận đầy đủ; máy không chấm bài viết, điểm chính thức do giáo viên xác nhận. Đáp án nằm trong dữ liệu trang nên đây là đề luyện, không dùng làm đề kiểm tra chính thức.</p><ul class="hsg-bai-ds">{thi}</ul></section>')
        if self.tiet: than += (f'<section class="khoi" aria-labelledby="tm"><h2 id="tm">Tiết mẫu 45 phút</h2><p>{e(self.tiet["tom_tat"])}</p>'
                               '<div class="cau-nut"><a class="nut chinh" href="trinh-chieu/?tiet=mau">Trình chiếu tiết mẫu</a><a class="nut phu" href="tiet-mau/">Xem kế hoạch từng phút</a></div></section>')
        than += ('<section class="khoi" aria-labelledby="kn"><h2 id="kn">Bốn nhóm kỹ năng</h2><ul>' + "".join(f"<li><b>{k}.</b> {e(v)}</li>" for k, v in cd["kn"].items()) +
                 '</ul><p class="nho">Kết quả chỉ lưu trên thiết bị của em và chưa tự gửi cho thầy. Trang không yêu cầu họ tên hay thông tin cá nhân.</p></section>')
        self.trang(g, cd["ten"], cd["mo_ta"], [("Học sinh giỏi", "hsg/")], (cd["ten"], "Chuyên đề " + cd["ten"]), cd["mo_ta"], than, "hsg-cd")

    # ----- Trang bài -----
    def khoi(self, ma, ten, noi): return f'<section class="khoi" id="{ma}"><h2>{e(ten)}</h2>{noi}</section>'
    def nguon_p(self, s): return f'<p class="nguon">Căn cứ: {e(s)}</p>' if s else ""
    def hoi_dap(self, hd, nhan="Đáp án gợi ý"): return "".join(f'<details class="hoi-dap"><summary><b>{e(x["hoi"])}</b></summary><p><b>{nhan}.</b> {dam(x["dap"])}</p></details>' for x in hd)
    def trang_bai(self, b, truoc, sau):
        so = b["so"]; g = f"hsg/{self.ma}/bai-{so:02d}/"
        ml = [("muc-tieu", "Mục tiêu"), ("mo-dau", "Tình huống mở đầu"), ("cot-loi", "Kiến thức cốt lõi"), ("phan-tich", "Hình và bảng phân tích"), ("vi-du", "Ví dụ làm mẫu"), ("tu-giai", "Bài tương tự tự giải"), ("loi", "Lỗi dễ mắc"), ("luyen", "Luyện tập"), ("nguon", "Nguồn đối chiếu")]
        noi = self.THU + '<nav class="loc" aria-label="Mục lục bài"><div class="loc-nhom">' + "".join(f'<a class="nut phu nho-nut" href="#{m}">{t}</a>' for m, t in ml) + "</div></nav>"
        s10 = "".join(f'<li><a href="../../../{s["url"]}">{e(s["ten"])}</a></li>' for s in b.get("sinh10", []))
        noi += self.khoi("muc-tieu", "Mục tiêu", "<p>Học xong bài này, em làm được:</p><ol>" + "".join(f"<li>{dam(x)}</li>" for x in b["muc_tieu"]) + "</ol>" +
                         (f'<p class="nho">Kiến thức nền ở lớp 10 (nên xem lại trước):</p><ul class="nho">{s10}</ul>' if s10 else "") +
                         f'<div class="cau-nut"><a class="nut phu" href="../trinh-chieu/?bai={so}">Trình chiếu bài này</a><a class="nut phu" href="#luyen">Tới phần luyện tập</a></div>')
        m = b["mo_dau"]
        noi += self.khoi("mo-dau", "Tình huống mở đầu", "".join(f"<p>{dam(x)}</p>" for x in m["tinh_huong"]) + self.dl_html(m.get("dl")) +
                         f'<p class="goi-mo">Em dự đoán trước: {dam(m["du_doan"])}</p>' + self.hoi_dap([{"hoi": "Sau khi đã viết dự đoán, em mở để đối chiếu", "dap": m["goi_mo"]}], "Gợi mở") + self.nguon_p(m.get("nguon")))
        cl = ""
        for c in b["cot_loi"]:
            cl += (f'<div class="y-nho" id="{c["ma"]}"><h3>{e(c["td"])}</h3>' + "".join(f"<p>{dam(x)}</p>" for x in c.get("doan", [])) + (("<ul>" + "".join(f"<li>{dam(x)}</li>" for x in c["y"]) + "</ul>") if c.get("y") else "") +
                   self.dl_html(c.get("dl")) + (f'<p class="nhan-gv">{dam(c["luu_y"])}</p>' if c.get("luu_y") else "") + self.nguon_p(c.get("nguon")) + "</div>")
        noi += self.khoi("cot-loi", "Kiến thức cốt lõi", cl)
        pt = ""
        for p in b["phan_tich"]:
            pt += f'<div class="y-nho" id="{p["ma"]}"><h3>{e(p["td"])}</h3>' + self.dl_html(p["dl"]) + self.hoi_dap(p["hoi"]) + self.nguon_p(p.get("nguon")) + "</div>"
        noi += self.khoi("phan-tich", "Hình và bảng phân tích", pt)
        v = b["vi_du"]
        noi += self.khoi("vi-du", "Ví dụ làm mẫu", '<p class="nho">Cách trình bày theo các bước trong bài giảng của thầy; lời giải do trợ lí soạn, chờ thầy duyệt.</p>' +
                         f'<p class="cau-de">{e(v["de"])}</p>' + self.dl_html(v.get("dl")) + '<div class="hsg-mau"><h3>Các bước giải</h3><ol>' + "".join(f'<li><b>{e(x["td"])}.</b> {dam(x["nd"])}</li>' for x in v["buoc"]) + "</ol></div>" + self.nguon_p(v.get("nguon")))
        t = b["tu_giai"]
        noi += self.khoi("tu-giai", "Bài tương tự em tự giải", f'<p class="cau-de">{e(t["de"])}</p>' + self.dl_html(t.get("dl")) + "<p>Em viết bài làm ra giấy trước, rồi mới mở gợi ý và lời giải.</p>" +
                         self.hoi_dap([{"hoi": "Gợi ý", "dap": t["goi_y"]}], "Gợi ý") + self.hoi_dap([{"hoi": "Lời giải", "dap": t["loi_giai"]}], "Lời giải") + self.nguon_p(t.get("nguon")))
        noi += self.khoi("loi", "Lỗi dễ mắc", "".join(f'<div class="de-nham" style="margin:8px 0"><b>Dễ sai</b><span>{dam(x["sai"])}<br><strong>Sửa lại:</strong> {dam(x["dung"])}</span></div>' for x in b["loi"]))
        noi += self.khoi("luyen", "Luyện tập", '<p>10 câu tự chấm. Em có thể xem gợi ý trước khi kiểm tra; câu có xem gợi ý được ghi riêng và không tính vào điểm kỹ năng. Lời giải hiện sau khi em bấm “Kiểm tra”.</p>'
                         f'<div id="hsg-luyen" data-bai="{so}"><noscript><p class="trong">Phần luyện tập cần bật JavaScript.</p></noscript></div>')
        noi += self.khoi("nguon", "Nguồn đã đối chiếu", '<p class="nho">Tệp nguồn là tài liệu riêng của thầy, không đăng trên cổng. Trang Campbell ghi theo hai cách: trang trong tệp tách và trang PDF gốc.</p><div class="bang"><table class="hsg-tk hsg-nguon-bang"><thead><tr><th scope="col">Tệp</th><th scope="col">Vị trí đã kiểm</th><th scope="col">Dùng cho</th></tr></thead><tbody>' +
                         "".join(f'<tr><th scope="row">{e(x["tep"])}</th><td>{e(x["vi_tri"])}</td><td>{e(x["noi_dung"])}</td></tr>' for x in b["nguon"]) + "</tbody></table></div>")
        ch = '<nav class="chuyen" aria-label="Bài trước và bài sau">'
        ch += f'<a href="../bai-{truoc["so"]:02d}/"><small>Bài trước</small>{e(self.ten_bai(truoc))}</a>' if truoc else f'<a href="../"><small>Quay lại</small>Chuyên đề {e(self.cd["ten"])}</a>'
        ch += f'<a class="sau" href="../bai-{sau["so"]:02d}/"><small>Bài kế tiếp</small>{e(self.ten_bai(sau))}</a>' if sau else f'<a class="sau" href="../tien-bo/"><small>Tiếp theo</small>Xem tiến bộ</a>'
        noi += ch + "</nav>"
        self.trang(g, self.ten_bai(b), b["tom_tat"], [("Học sinh giỏi", "hsg/"), (self.cd["ten"], f"hsg/{self.ma}/")], (f'Bài {so:02d}', self.ten_bai(b)), b["tom_tat"], f'<div class="bai-than" style="margin:0 auto;max-width:860px">{noi}</div>', "hsg-bai")

    # ----- Trình chiếu -----
    def tc_trang(self, nhan, td, than="", buoc=(), nguon="", phut=None):
        h = f'<span class="tc-nhan">{e(nhan)}{f" · {phut} phút" if phut else ""}</span><h1>{e(td)}</h1>{than}'
        for x in buoc:
            h += f'<div class="tc-buoc {"goi" if x["loai"] == "goi" else ""}" data-nut="{e(x.get("nut") or ("Hiện gợi ý" if x["loai"] == "goi" else "Hiện lời giải"))}" hidden><b>{e(x["td"])}</b><p>{dam(x["nd"])}</p></div>'
        if nguon: h += f'<p class="tc-nguon">Căn cứ: {e(nguon)} · Học liệu chờ giáo viên duyệt.</p>'
        return {"td": td, "html": h}
    def cau_tc(self, q, nhan):
        than = (self.dl_html(self.nc_goc[q["nc"]]) if q.get("nc") else "") + f'<p style="white-space:pre-line">{e(q["q"])}</p>' + self.dl_html(q.get("dl"))
        if q["loai"] == "nlc": than += "<ol type=\"A\">" + "".join(f"<li>{e(a)}</li>" for a in q["a"]) + "</ol>"; da = "ABCD"[q["d"]] + ". " + q["a"][q["d"]]
        elif q["loai"] == "ds": than += "<ol type=\"a\">" + "".join(f"<li>{e(a)}</li>" for a in q["y"]) + "</ol>"; da = "\n".join(f'{"abcdef"[i]}) {"Đúng" if d else "Sai"}. {q["gty"][i]}' for i, d in enumerate(q["d"]))
        else: than += f'<p class="tc-du-doan">Điền số{" (" + e(q["dv"]) + ")" if q["dv"] else ""}.</p>'; da = _so(q["d"]) + (" " + q["dv"] if q["dv"] else "")
        bu = ([{"loai": "goi", "td": "Gợi ý", "nd": q["goi_y"]}] if q.get("goi_y") else []) + [{"loai": "giai", "td": "Đáp án", "nd": da, "nut": "Hiện đáp án"}, {"loai": "giai", "td": "Cách suy luận", "nd": q["gt"], "nut": "Hiện cách suy luận"}]
        if q.get("nghi_them"): bu.append({"loai": "goi", "td": "Nghĩ thêm: " + q["nghi_them"]["hoi"], "nd": q["nghi_them"]["dap"], "nut": "Hiện câu nghĩ thêm"})
        return self.tc_trang(f'{nhan} · Kỹ năng {q["kn"]} · {q["id"]}', "Em trả lời trước khi xem gợi ý", than, bu, q["nguon"])
    def tc_bai(self, b):
        so = b["so"]; tr = []; ten = self.ten_bai(b)
        tr.append(self.tc_trang("Mục tiêu", ten, "<ol>" + "".join(f"<li>{dam(x)}</li>" for x in b["muc_tieu"]) + "</ol>"))
        m = b["mo_dau"]
        tr.append(self.tc_trang("Tình huống mở đầu", "Em dự đoán trước", "".join(f"<p>{dam(x)}</p>" for x in m["tinh_huong"]) + self.dl_html(m.get("dl")) + f'<p class="tc-du-doan">{dam(m["du_doan"])}</p>', [{"loai": "giai", "td": "Gợi mở", "nd": m["goi_mo"], "nut": "Hiện gợi mở"}], m.get("nguon", "")))
        for c in b["cot_loi"]:
            tr.append(self.tc_trang("Kiến thức cốt lõi", c["td"], "".join(f"<p>{dam(x)}</p>" for x in c.get("doan", [])[:1]) + (("<ul>" + "".join(f"<li>{dam(x)}</li>" for x in c["y"]) + "</ul>") if c.get("y") else "") + self.dl_html(c.get("dl")), [], c.get("nguon", "")))
        for p in b["phan_tich"]:
            tr.append(self.tc_trang("Phân tích hình và bảng", p["td"], self.dl_html(p["dl"]) + "<ol>" + "".join(f'<li>{e(x["hoi"])}</li>' for x in p["hoi"]) + "</ol>",
                                    [{"loai": "giai", "td": f"Câu {i + 1}", "nd": x["dap"], "nut": f"Hiện đáp án câu {i + 1}"} for i, x in enumerate(p["hoi"])], p.get("nguon", "")))
        v = b["vi_du"]
        tr.append(self.tc_trang("Ví dụ làm mẫu", "Cả lớp cùng giải", f'<p style="white-space:pre-line">{e(v["de"])}</p>' + self.dl_html(v.get("dl")), [{"loai": "giai", "td": f'Bước {i + 1}. {x["td"]}', "nd": x["nd"], "nut": f"Hiện bước {i + 1}"} for i, x in enumerate(v["buoc"])], v.get("nguon", "")))
        t = b["tu_giai"]
        tr.append(self.tc_trang("Bài tương tự", "Em tự giải", f'<p style="white-space:pre-line">{e(t["de"])}</p>' + self.dl_html(t.get("dl")), [{"loai": "goi", "td": "Gợi ý", "nd": t["goi_y"]}, {"loai": "giai", "td": "Lời giải", "nd": t["loi_giai"]}], t.get("nguon", "")))
        tr.append(self.tc_trang("Lỗi dễ mắc", "Em đã từng mắc lỗi nào?", "<ul>" + "".join(f"<li>{dam(x['sai'])}</li>" for x in b["loi"]) + "</ul>", [{"loai": "giai", "td": f"Sửa lỗi {i + 1}", "nd": x["dung"], "nut": f"Hiện cách sửa lỗi {i + 1}"} for i, x in enumerate(b["loi"])]))
        ds = [q for q in self.cau if q["bo"] == "luyen" and q["bai"] == so]
        for i, q in enumerate(ds): tr.append(self.cau_tc(q, f"Luyện tập {i + 1}/{len(ds)}"))
        return {"ten": ten, "ve": f"bai-{so:02d}/", "trang": tr}
    def tc_tiet(self):
        t = self.tiet; tr = []
        for i, s in enumerate(t["trang"]):
            than = "".join(f"<p>{dam(x)}</p>" for x in s.get("nd", [])) + (("<ul>" + "".join(f"<li>{dam(x)}</li>" for x in s["y"]) + "</ul>") if s.get("y") else "") + self.dl_html(s.get("dl"))
            if s.get("du_doan"): than += f'<p class="tc-du-doan">{dam(s["du_doan"])}</p>'
            tr.append(self.tc_trang(f'{s["phan"]} · trang {i + 1}/{len(t["trang"])}', s["td"], than, s.get("buoc", []), s.get("nguon", ""), s.get("phut")))
        return {"ten": t["ten"], "ve": "tiet-mau/", "trang": tr}
    def trang_tiet_mau(self):
        t = self.tiet; tong = sum(s.get("phut", 0) for s in t["trang"]); assert tong == 45, f"Tiết mẫu cộng {tong} phút, cần 45"
        dong = "".join(f'<tr><th scope="row">{i + 1}</th><td>{s["phut"]}</td><td><b>{e(s["td"])}</b><br><span class="nho">{e(s["phan"])}</span></td><td>{dam(s["gv"]["hoi"])}</td><td>{dam(s["gv"]["du_kien"])}</td><td>{dam(s["gv"]["loi"])}</td></tr>' for i, s in enumerate(t["trang"]))
        than = (self.THU + self.khoi("tong-quan", "Tổng quan", "".join(f"<p>{dam(x)}</p>" for x in t["mo_ta"]) + '<div class="cau-nut"><a class="nut chinh" href="../trinh-chieu/?tiet=mau">Trình chiếu tiết mẫu</a><a class="nut phu" href="../">Về chuyên đề</a></div>') +
                self.khoi("ke-hoach", f"Kế hoạch {tong} phút", '<div class="bang"><table class="hsg-tk hsg-nguon-bang"><thead><tr><th scope="col">Trang</th><th scope="col">Phút</th><th scope="col">Hoạt động</th><th scope="col">Câu hỏi cho cả lớp</th><th scope="col">Dự kiến câu trả lời</th><th scope="col">Lỗi thường gặp</th></tr></thead><tbody>' + dong + "</tbody></table></div>") +
                self.khoi("nguon", "Nguồn đã đối chiếu", "<ul>" + "".join(f"<li>{e(x)}</li>" for x in t["nguon"]) + "</ul>"))
        self.trang(f"hsg/{self.ma}/tiet-mau/", t["ten"], t["tom_tat"], [("Học sinh giỏi", "hsg/"), (self.cd["ten"], f"hsg/{self.ma}/")], ("Tiết mẫu", t["ten"]), t["tom_tat"], than, "hsg-tiet")
    def trang_trinh_chieu(self, bo):
        T = self.T; goc = "../../../"; PB = T["PB"]
        ghi = (f'<!doctype html>\n<html lang="vi" data-goc="{goc}">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>Trình chiếu · {e(self.cd["ten"])} · Học sinh giỏi · Cổng học tập Sinh học Thầy Hai</title>\n'
               f'<meta name="description" content="Chế độ trình chiếu các bài Học sinh giỏi chuyên đề {e(self.cd["ten"])}: chữ lớn, toàn màn hình, hiện dần gợi ý và lời giải.">\n<meta name="theme-color" content="#07573a">\n<link rel="icon" href="{goc}assets/bieu-tuong.svg" type="image/svg+xml">\n{T["PHONG"]}\n'
               f'<link rel="stylesheet" href="{goc}assets/style.css?v={PB}">\n<link rel="stylesheet" href="{goc}assets/hsg.css?v={PB}">\n</head>\n<body class="tc">\n<main class="tc-khung" id="tc" data-ve="../"><noscript><p class="tc-chon">Chế độ trình chiếu cần bật JavaScript. <a href="../">Về chuyên đề</a></p></noscript></main>\n'
               '<dialog class="phong-to" id="phong-to" aria-label="Hình phóng to"><form method="dialog"><button class="nut-bt" aria-label="Đóng hình phóng to">' + T["BT"]["x"] + '</button></form><div id="phong-to-noi"></div></dialog>\n'
               f'<script src="{goc}assets/du-lieu/hsg-{self.ma}-tc.js?v={PB}" defer></script>\n<script src="{goc}assets/hsg-tc.js?v={PB}" defer></script>\n</body>\n</html>\n')
        T["ghi"](f"hsg/{self.ma}/trinh-chieu/index.html", ghi)
        (T["G"] / "assets" / "du-lieu" / f"hsg-{self.ma}-tc.js").write_text("window.THAYHAI_HSG_TC=" + json.dumps({"ten": self.cd["ten"], "bo": bo}, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")

    # ----- Dữ liệu cho trình duyệt -----
    def du_lieu_js(self):
        cd = self.cd; bo = ("the",)
        cau = []
        for q in self.cau:
            x = {k: v for k, v in q.items() if k not in bo}
            if x.get("dl"): x["dl"] = self.du_lieu(x["dl"])
            cau.append(x)
        de = {}
        for ma, d in self.de.items(): de[ma] = {k: v for k, v in d.items() if k != "tom_tat"}
        D = {"ma": self.ma, "ten": cd["ten"], "bai": [{"so": b["so"], "ten": b["ten"], "co": b["so"] in self.bai, "url": f'bai-{b["so"]:02d}/'} for b in cd["bai"]],
             "kn": cd["kn"], "ky": {k: v["ten"] for k, v in cd["ky"].items()}, "nguong": cd["nguong"], "nc": {k: self.du_lieu(v) for k, v in self.nc_goc.items()}, "cau": cau, "de": de}
        (self.T["G"] / "assets" / "du-lieu" / f"hsg-{self.ma}.js").write_text("window.THAYHAI_HSG=" + json.dumps(D, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")

    def chay(self):
        self.kiem(); cd = self.cd; g = f"hsg/{self.ma}/"
        self.trang_chuyen_de()
        co = [b for b in cd["bai"] if b["so"] in self.bai]
        for i, b in enumerate(co):
            d = self.bai[b["so"]]; self.trang_bai(d, self.bai[co[i - 1]["so"]] if i else None, self.bai[co[i + 1]["so"]] if i + 1 < len(co) else None)
        nos = '<noscript><p class="trong">Trang này cần bật JavaScript.</p></noscript>'
        self.trang(g + "luyen/", "Luyện tập " + cd["ten"], "Phòng luyện Học sinh giỏi: luyện theo kỹ năng, theo bài, kiểm tra đầu vào và thi thử chuyên đề " + cd["ten"] + ".", [("Học sinh giỏi", "hsg/"), (cd["ten"], g)], ("Luyện tập", "Luyện tập"), "", f'<div id="hsg-pl">{nos}</div>', "hsg-luyen")
        self.trang(g + "tien-bo/", "Tiến bộ " + cd["ten"], "Kết quả trên các bài em đã làm trong chuyên đề " + cd["ten"] + ", theo chủ đề và theo bốn kỹ năng.", [("Học sinh giỏi", "hsg/"), (cd["ten"], g)], ("Tiến bộ", "Tiến bộ của em"), "Kết quả trên các bài đã làm, lưu trên máy này", f'<div id="hsg-tb">{nos}</div>', "hsg-tb")
        bo = {f'bai-{b["so"]}': self.tc_bai(self.bai[b["so"]]) for b in co}
        if self.tiet: bo["tiet-mau"] = self.tc_tiet(); self.trang_tiet_mau()
        self.trang_trinh_chieu(bo); self.du_lieu_js()
        n = lambda k: sum(1 for q in self.cau if q["bo"] == k)
        return {"ma": self.ma, "ten": cd["ten"], "mo_ta": cd["mo_ta"], "so_bai": len(cd["bai"]), "co": sorted(self.bai), "cau": {k: n(k) for k in ("luyen", "dau-vao", "thi-1", "thi-2")}, "trang": 5 + len(co) + (1 if self.tiet else 0),
                "tim": [{"so": b["so"], "ten": b["ten"], "url": f'{g}bai-{b["so"]:02d}/', "ch": "Học sinh giỏi · " + cd["ten"], "tk": self.T["khong_dau"](" ".join([cd["ten"], "hoc sinh gioi hsg"] + [c["td"] for c in self.bai[b["so"]]["cot_loi"]]))} for b in co]}

def chay(T):
    """Trả về danh sách tóm tắt các chuyên đề để trang chủ, trang mục và chỉ mục tìm kiếm dùng."""
    goc = T["CC"] / "hsg"; kq = []
    for d in sorted(p for p in goc.iterdir() if (p / "chuyen-de.json").exists()) if goc.exists() else []:
        kq.append(ChuyenDe(d, T).chay())
    return kq
