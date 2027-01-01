"""Sơ đồ SVG tự vẽ (không lấy từ SGK). Mỗi sơ đồ: (tiêu đề, svg, chú thích)."""
def _t(x, y, s, c="#14261D", w=600, z=15, a="middle"): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{z}" font-weight="{w}" fill="{c}">{s}</text>'
NHAN = ("So sánh tế bào nhân sơ và tế bào nhân thực",
 '<svg viewBox="0 0 640 300" role="img" aria-label="Sơ đồ so sánh: tế bào nhân sơ không có màng nhân, DNA nằm ở vùng nhân; tế bào nhân thực có nhân với màng nhân và các bào quan có màng.">'
 '<rect width="640" height="300" rx="16" fill="#F2F8F4"/>'
 + _t(160, 30, "Tế bào nhân sơ", "#07573A", 700, 17) + _t(480, 30, "Tế bào nhân thực", "#0B5FAE", 700, 17) +
 '<rect x="60" y="80" width="200" height="110" rx="55" fill="#DFF3E8" stroke="#07573A" stroke-width="5"/>'
 '<path d="M120 135c10-22 26 18 40-2s24 20 44 0" fill="none" stroke="#B3471B" stroke-width="4" stroke-linecap="round"/>'
 '<g fill="#07573A"><circle cx="95" cy="115" r="3.5"/><circle cx="110" cy="160" r="3.5"/><circle cx="215" cy="112" r="3.5"/><circle cx="225" cy="158" r="3.5"/><circle cx="170" cy="168" r="3.5"/></g>'
 '<path d="M260 135c20 0 24-16 40-12" fill="none" stroke="#07573A" stroke-width="3"/>'
 '<ellipse cx="480" cy="140" rx="135" ry="90" fill="#E3EEFA" stroke="#0B5FAE" stroke-width="4"/>'
 '<circle cx="450" cy="135" r="38" fill="#fff" stroke="#5B3FA6" stroke-width="4"/><path d="M432 135c8-14 18 12 28 0s10 8 14 2" fill="none" stroke="#B3471B" stroke-width="3.5" stroke-linecap="round"/>'
 '<ellipse cx="545" cy="105" rx="24" ry="12" fill="#FFD9B8" stroke="#B3471B" stroke-width="3" transform="rotate(-20 545 105)"/>'
 '<ellipse cx="540" cy="180" rx="24" ry="12" fill="#CDEBD3" stroke="#07573A" stroke-width="3" transform="rotate(18 540 180)"/>'
 '<path d="M385 175c12 8 12 18 0 26M397 172c12 9 12 22 0 32" fill="none" stroke="#0B5FAE" stroke-width="3"/>'
 '<g fill="#0B5FAE"><circle cx="400" cy="90" r="3.5"/><circle cx="500" cy="200" r="3.5"/><circle cx="585" cy="145" r="3.5"/></g>'
 + _t(160, 225, "① vùng nhân: DNA vòng, không màng bao", z=13, w=500) + _t(160, 245, "② ribosome · ③ thành, màng, lông/roi", z=13, w=500)
 + _t(480, 252, "④ nhân có màng nhân · ⑤ ti thể", z=13, w=500) + _t(480, 270, "⑥ lục lạp (ở thực vật) · ⑦ lưới nội chất, Golgi…", z=13, w=500) + '</svg>',
 "Sơ đồ nguyên lí do trợ lí vẽ, không theo tỉ lệ và không thay cho hình trong sách giáo khoa. Điểm phân biệt chính: có hay không có màng nhân và bào quan có màng.")
QH = ("Quang hợp và hô hấp ở thực vật diễn ra khi nào?",
 '<svg viewBox="0 0 640 270" role="img" aria-label="Sơ đồ: quang hợp chỉ diễn ra khi có ánh sáng; hô hấp diễn ra cả ngày lẫn đêm.">'
 '<rect width="640" height="270" rx="16" fill="#F2F8F4"/><rect x="20" y="50" width="295" height="200" rx="14" fill="#FFF6DC"/><rect x="325" y="50" width="295" height="200" rx="14" fill="#DDE6F2"/>'
 + _t(167, 35, "Ban ngày (có ánh sáng)", "#14261D", 700, 16) + _t(472, 35, "Ban đêm (không có ánh sáng)", "#14261D", 700, 16) +
 '<rect x="40" y="70" width="255" height="74" rx="12" fill="#fff" stroke="#07573A" stroke-width="3"/>' + _t(167, 98, "Quang hợp: CÓ", "#07573A", 700, 16) + _t(167, 124, "CO₂ + H₂O → chất hữu cơ + O₂", z=14, w=500) +
 '<rect x="40" y="158" width="255" height="74" rx="12" fill="#fff" stroke="#0B5FAE" stroke-width="3"/>' + _t(167, 186, "Hô hấp: CÓ", "#0B5FAE", 700, 16) + _t(167, 212, "chất hữu cơ + O₂ → CO₂ + H₂O + ATP", z=14, w=500) +
 '<rect x="345" y="70" width="255" height="74" rx="12" fill="#fff" stroke="#8A9A92" stroke-width="3" stroke-dasharray="7 6"/>' + _t(472, 98, "Quang hợp: KHÔNG", "#5A6B62", 700, 16) + _t(472, 124, "thiếu ánh sáng cho pha sáng", z=14, w=500) +
 '<rect x="345" y="158" width="255" height="74" rx="12" fill="#fff" stroke="#0B5FAE" stroke-width="3"/>' + _t(472, 186, "Hô hấp: VẪN CÓ", "#0B5FAE", 700, 16) + _t(472, 212, "chất hữu cơ + O₂ → CO₂ + H₂O + ATP", z=14, w=500) + '</svg>',
 "Sơ đồ do trợ lí vẽ. Cây hô hấp suốt ngày đêm; ban ngày quang hợp thường mạnh hơn hô hấp nên cây hấp thụ CO₂ và thải O₂ ra ngoài, dễ làm ta tưởng cây chỉ hô hấp ban đêm.")
DM = ("Chiều dòng máu trong hệ tuần hoàn kép",
 '<svg viewBox="0 0 640 330" role="img" aria-label="Sơ đồ hai vòng tuần hoàn: tâm thất phải đẩy máu lên phổi rồi về tâm nhĩ trái; tâm thất trái đẩy máu đi khắp cơ thể rồi về tâm nhĩ phải.">'
 '<defs><marker id="mt-d" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto"><path d="M0 0l9 4.5L0 9z" fill="#B3261E"/></marker><marker id="mt-x" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto"><path d="M0 0l9 4.5L0 9z" fill="#0B5FAE"/></marker></defs>'
 '<rect width="640" height="330" rx="16" fill="#F2F8F4"/>'
 '<rect x="240" y="16" width="160" height="50" rx="12" fill="#fff" stroke="#14261D" stroke-width="2.5"/>' + _t(320, 47, "Mao mạch phổi", z=15) +
 '<rect x="220" y="264" width="200" height="50" rx="12" fill="#fff" stroke="#14261D" stroke-width="2.5"/>' + _t(320, 295, "Mao mạch các cơ quan", z=15) +
 '<rect x="210" y="112" width="110" height="52" fill="#DCE9F8" stroke="#0B5FAE" stroke-width="2.5"/><rect x="210" y="164" width="110" height="52" fill="#DCE9F8" stroke="#0B5FAE" stroke-width="2.5"/>'
 '<rect x="320" y="112" width="110" height="52" fill="#FBE0DD" stroke="#B3261E" stroke-width="2.5"/><rect x="320" y="164" width="110" height="52" fill="#FBE0DD" stroke="#B3261E" stroke-width="2.5"/>'
 + _t(265, 143, "Tâm nhĩ phải", z=13) + _t(265, 195, "Tâm thất phải", z=13) + _t(375, 143, "Tâm nhĩ trái", z=13) + _t(375, 195, "Tâm thất trái", z=13) +
 '<g fill="none" stroke-width="4">'
 '<path d="M210 190H130V41h104" stroke="#0B5FAE" marker-end="url(#mt-x)"/><path d="M400 41h110v97h-74" stroke="#B3261E" marker-end="url(#mt-d)"/>'
 '<path d="M430 190h140v99H426" stroke="#B3261E" marker-end="url(#mt-d)"/><path d="M220 289H70V138h134" stroke="#0B5FAE" marker-end="url(#mt-x)"/>'
 '<path d="M265 166v-1" stroke="#0B5FAE"/></g>'
 + _t(124, 84, "① động mạch phổi", "#0B5FAE", 600, 13, "end") + _t(516, 84, "② tĩnh mạch phổi", "#B3261E", 600, 13, "start") + _t(576, 240, "③ động mạch chủ", "#B3261E", 600, 13, "start")
 + _t(64, 240, "④ tĩnh mạch chủ", "#0B5FAE", 600, 13, "end") + '</svg>',
 "Sơ đồ nguyên lí do trợ lí vẽ, không theo hình dạng thật của tim. Màu đỏ: máu giàu O₂; màu xanh: máu nghèo O₂. Vòng tuần hoàn phổi: tâm thất phải → ① → phổi → ② → tâm nhĩ trái. Vòng tuần hoàn hệ thống: tâm thất trái → ③ → cơ quan → ④ → tâm nhĩ phải.")
SO_DO = {"nhan_so_thuc": NHAN, "quang_hop_ho_hap": QH, "dong_mau": DM}
