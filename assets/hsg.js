// Học sinh giỏi: chấm điểm, phòng luyện, kiểm tra đầu vào, thi thử, tiến bộ. Dữ liệu riêng trong TH.S.hsg, không dùng chung với câu phổ thông.
(function () {
  'use strict';
  var TH = window.TH, D = window.THAYHAI_HSG; if (!TH || !D) return;
  var h = TH.h, Q = {}, GOC = TH.goc + 'hsg/' + D.ma + '/';
  D.cau.forEach(function (q) { Q[q.id] = q; });
  var S = TH.S.hsg; if (!S || typeof S !== 'object') S = TH.S.hsg = {};
  ['kq', 'on', 'dang', 'tl'].forEach(function (k) { if (!S[k] || typeof S[k] !== 'object') S[k] = {}; });
  if (!Array.isArray(S.luot)) S.luot = [];
  function luu() { TH.luu(); }
  var HSG = TH.HSG = { D: D, Q: Q, S: S };

  // ----- Tiện ích -----
  function so(x) { var t = String(x == null ? '' : x).trim().replace(/\s+/g, '').replace(/%$/, '').replace(',', '.'); return /^-?\d+(\.\d+)?$/.test(t) ? parseFloat(t) : null; }
  function vn(x, n) { var s = (Math.round(x * 100) / 100).toFixed(n == null ? 2 : n); if (n == null) s = s.replace(/\.?0+$/, ''); return s.replace('.', ','); }
  function ngay(t) { var d = new Date(t), z = function (v) { return (v < 10 ? '0' : '') + v; }; return z(d.getDate()) + '/' + z(d.getMonth() + 1) + '/' + d.getFullYear() + ' ' + z(d.getHours()) + ':' + z(d.getMinutes()); }
  function tenBai(n) { for (var i = 0; i < D.bai.length; i++) if (D.bai[i].so === n) return D.bai[i]; return null; }
  function url(q) { return GOC + 'luyen/?' + q; }
  HSG.so = so; HSG.vn = vn;

  // ----- Chấm điểm -----
  function trong(q, tl) {
    if (tl == null) return true;
    if (q.loai === 'ds') return !tl.some(function (x) { return x === true || x === false; });
    if (q.loai === 'tln') return String(tl).trim() === '';
    return false;
  }
  // Trả {d: điểm đạt, m: điểm tối đa, tt: dung | phan | sai | trong, y: [đúng/sai từng ý]}
  function cham(q, tl) {
    var m = q.diem || 1;
    if (trong(q, tl)) return { d: 0, m: m, tt: 'trong' };
    if (q.loai === 'nlc') return { d: tl === q.d ? m : 0, m: m, tt: tl === q.d ? 'dung' : 'sai' };
    if (q.loai === 'ds') {
      var ts = q.ts || q.y.map(function () { return 1; }), tong = 0, dat = 0, y = [], k = 0;
      q.d.forEach(function (dd, i) { var ok = tl[i] === dd; y.push(ok); tong += ts[i]; if (ok) { dat += ts[i]; k++; } });
      return { d: m * dat / tong, m: m, tt: k === q.d.length ? 'dung' : k ? 'phan' : 'sai', y: y, k: k };
    }
    var a = so(tl); if (a == null) return { d: 0, m: m, tt: 'sai', kso: 1 };
    var ok2 = Math.abs(a - q.d) <= (q.ss || 0) + 1e-9;
    return { d: ok2 ? m : 0, m: m, tt: ok2 ? 'dung' : 'sai' };
  }
  function diemY(q, i) { var ts = q.ts || q.y.map(function () { return 1; }), t = ts.reduce(function (a, b) { return a + b; }, 0); return (q.diem || 1) * ts[i] / t; }
  HSG.cham = cham; HSG.trong = trong;
  // Lần trả lời đầu tiên được giữ nguyên để tính kỹ năng; các lần sau chỉ cập nhật "sau khi ôn".
  function ghi(q, kq, goiY, nguon) {
    var r = S.kq[q.id];
    if (!r) r = S.kq[q.id] = { f: kq.d, m: kq.m, h: goiY ? 1 : 0, tr: kq.tt === 'trong' ? 1 : 0, t: Date.now(), n: 0, ng: nguon };
    r.n++; r.l = kq.d; r.lt = Date.now(); if (goiY) r.hn = (r.hn || 0) + 1;
    if (kq.d >= kq.m - 1e-9) delete S.on[q.id]; else S.on[q.id] = 1;
    luu();
  }
  function moTa(q, tl) {
    if (trong(q, tl)) return 'Bỏ trống';
    if (q.loai === 'nlc') return q.a[tl];
    if (q.loai === 'ds') return tl.map(function (x, i) { return 'abcdef'[i] + ') ' + (x === true ? 'Đúng' : x === false ? 'Sai' : 'bỏ trống'); }).join('; ');
    return String(tl) + (q.dv && so(tl) != null ? ' ' + q.dv : '');
  }
  function dapAn(q) {
    if (q.loai === 'nlc') return q.a[q.d];
    if (q.loai === 'ds') return q.d.map(function (x, i) { return 'abcdef'[i] + ') ' + (x ? 'Đúng' : 'Sai'); }).join('; ');
    return vn(q.d) + (q.dv ? ' ' + q.dv : '') + (q.ss ? ' (chấp nhận sai lệch ±' + vn(q.ss) + ')' : '');
  }

  // ----- Dữ liệu kèm câu hỏi: bảng, hình tự vẽ -----
  function veBang(b) {
    var t = h('table'), hd = h('tr'); b.cot.forEach(function (c) { hd.appendChild(h('th', { scope: 'col', text: c })); });
    t.appendChild(h('thead', {}, [hd])); var tb = h('tbody');
    b.dong.forEach(function (r) { var tr = h('tr'); r.forEach(function (c, i) { tr.appendChild(h(i ? 'td' : 'th', i ? { text: String(c) } : { scope: 'row', text: String(c) })); }); tb.appendChild(tr); });
    t.appendChild(tb);
    var f = h('figure', { class: 'hsg-dl' }, [b.td ? h('figcaption', { class: 'hsg-dl-td', text: b.td }) : null, h('div', { class: 'bang' }, [t])]);
    if (b.ghi) f.appendChild(h('p', { class: 'nho', text: b.ghi }));
    return f;
  }
  function phongTo(nd) {
    var d = document.getElementById('phong-to'), n = document.getElementById('phong-to-noi'); if (!d) return;
    n.innerHTML = ''; n.appendChild(nd.cloneNode(true)); if (d.showModal) d.showModal(); else d.setAttribute('open', '');
  }
  function veHinh(x) {
    var khung = h('div', { class: 'hsg-svg', html: x.svg }), nut = h('button', { type: 'button', class: 'hsg-zoom', 'aria-label': 'Phóng to hình', onclick: function () { phongTo(khung); } }, [khung]);
    var f = h('figure', { class: 'hsg-dl' }, [nut, h('figcaption', { class: 'nho', text: (x.td || '') + ' Bấm vào hình để phóng to.' })]);
    if (x.ghi) f.appendChild(h('p', { class: 'nho', text: x.ghi }));
    return f;
  }
  function veDuLieu(x, el) { if (!x) return; if (x.van) el.appendChild(h('p', { class: 'hsg-nc', text: x.van })); (x.bang || []).forEach(function (b) { el.appendChild(veBang(b)); }); (x.hinh || []).forEach(function (g) { el.appendChild(veHinh(g)); }); if (x.mo_phong) el.appendChild(h('p', { class: 'nho', text: 'Số liệu mô phỏng do trợ lí soạn để luyện tập, không phải kết quả đo thật.' })); }
  HSG.veDuLieu = veDuLieu; HSG.veBang = veBang; HSG.veHinh = veHinh; HSG.phongTo = phongTo;

  // ----- Vẽ một câu -----
  var dem = 0, LOAI = { nlc: 'Chọn một đáp án', ds: 'Đúng/Sai · chấm từng ý', tln: 'Trả lời ngắn · điền số' };
  // o: {nhan, tl, khoa, muc (0 chưa chấm, 2 hiện đáp án), onDoi, anNc}
  function veCau(q, o) {
    var id = 'hq' + (++dem), tl = o.tl, khoa = !!o.khoa, muc = o.muc || 0;
    var el = h('div', { class: 'cau hsg-cau', 'data-id': q.id });
    el.appendChild(h('div', { class: 'cau-dau' }, [h('b', { text: o.nhan || 'Câu hỏi' }), h('span', { text: LOAI[q.loai] }), h('span', { class: 'hsg-the', text: 'Kỹ năng ' + q.kn }), h('span', { text: vn(q.diem || 1) + ' điểm' })]));
    if (q.nc && D.nc[q.nc] && !o.anNc) { var nc = h('details', { class: 'hsg-ngu-canh', open: true }, [h('summary', { text: 'Tình huống và dữ liệu dùng cho câu này' })]); veDuLieu(D.nc[q.nc], nc); el.appendChild(nc); }
    el.appendChild(h('p', { class: 'cau-de', id: id + 'd', text: q.q }));
    veDuLieu(q.dl, el);
    function doi(v) { tl = v; if (o.onDoi) o.onDoi(v); }
    if (q.loai === 'nlc') {
      var lc = h('div', { class: 'lc', role: 'radiogroup', 'aria-labelledby': id + 'd' });
      q.a.forEach(function (t, j) {
        var inp = h('input', { type: 'radio', name: id, checked: tl === j, disabled: khoa, onchange: function () { doi(j); } });
        var lb = h('label', {}, [inp, h('b', { text: 'ABCDEF'[j] + '.' }), h('span', { text: t })]);
        if (muc === 2 && tl === j) lb.className = j === q.d ? 'dung' : 'sai';
        if (muc === 2 && j === q.d) lb.className = 'dung';
        lc.appendChild(lb);
      });
      el.appendChild(lc);
    } else if (q.loai === 'ds') {
      var cur = (tl && tl.slice()) || q.y.map(function () { return null; });
      el.appendChild(h('p', { class: 'nho', text: 'Mỗi ý chấm riêng: ' + q.y.map(function (_, i) { return 'abcdef'[i] + ') ' + vn(diemY(q, i)) + ' điểm'; }).join(' · ') + '.' }));
      q.y.forEach(function (t, i) {
        var nh = h('div', { class: 'ds-chon', role: 'radiogroup', 'aria-label': 'Ý ' + 'abcdef'[i] });
        [true, false].forEach(function (gt) {
          var inp = h('input', { type: 'radio', name: id + '_' + i, checked: cur[i] === gt, disabled: khoa, onchange: function () { cur[i] = gt; doi(cur.slice()); } });
          nh.appendChild(h('label', {}, [inp, gt ? 'Đúng' : 'Sai']));
        });
        var y = h('div', { class: 'ds-y' }, [h('span', { text: 'abcdef'[i] + ') ' + t }), nh]);
        if (muc === 2) {
          var ok = cur[i] === q.d[i], bo = cur[i] !== true && cur[i] !== false; y.classList.add(ok ? 'dung' : 'sai');
          y.appendChild(h('span', { class: 'nho', text: (bo ? 'Em bỏ trống. ' : ok ? 'Em chọn đúng. ' : 'Em chọn chưa đúng. ') + 'Đáp án: ' + (q.d[i] ? 'Đúng' : 'Sai') + (q.gty && q.gty[i] ? '. ' + q.gty[i] : '') }));
        }
        el.appendChild(y);
      });
    } else {
      var inp2 = h('input', { type: 'text', inputmode: 'decimal', autocomplete: 'off', 'aria-labelledby': id + 'd', value: tl == null ? '' : tl, disabled: khoa, placeholder: 'Nhập số', oninput: function () { doi(inp2.value); } });
      if (muc === 2 && !trong(q, tl)) inp2.className = cham(q, tl).tt === 'dung' ? 'dung' : 'sai';
      el.appendChild(h('div', { class: 'tln-o' }, [inp2, q.dv ? h('span', { text: q.dv }) : null]));
      el.appendChild(h('p', { class: 'nho', text: 'Dùng dấu phẩy hoặc dấu chấm thập phân đều được' + (q.dv ? '; đơn vị: ' + q.dv : '') + (q.ss ? '; chấp nhận sai lệch ±' + vn(q.ss) : '; cần đúng giá trị') + '.' }));
    }
    return el;
  }
  HSG.veCau = veCau;

  // ----- Chọn câu -----
  function luyen() { return D.cau.filter(function (q) { return q.bo === 'luyen'; }); }
  function xepUuTien(ds) { // chưa làm → đang sai → đã đúng; giữ thứ tự ngân hàng
    function hang(q) { var r = S.kq[q.id]; return !r ? 0 : S.on[q.id] ? 1 : 2; }
    return ds.map(function (q, i) { return { q: q, i: i, g: hang(q) }; }).sort(function (a, b) { return a.g - b.g || a.i - b.i; }).map(function (x) { return x.q; });
  }
  function tuongTu(q) {
    var ds = luyen().filter(function (x) { return x.id !== q.id && (q.ky ? x.ky === q.ky : x.kn === q.kn); });
    if (!ds.length && q.ky) ds = luyen().filter(function (x) { return x.id !== q.id && x.kn === q.kn; });
    ds = xepUuTien(ds); var cung = ds.filter(function (x) { return x.bai === q.bai && !S.kq[x.id]; });
    return cung[0] || ds[0] || null;
  }
  HSG.tuongTu = tuongTu;

  // ----- Trả bài một câu -----
  function loiRieng(q, tl) {
    if (!q.loi || trong(q, tl)) return null;
    if (q.loai === 'nlc') return q.loi[String(tl)] || null;
    if (q.loai === 'tln') { var a = so(tl); return a == null ? 'Câu này cần một con số; em nhập lại bằng chữ số.' : (q.loi[String(a)] || q.loi['*'] || null); }
    return null;
  }
  function traBai(q, tl, kq, o) {
    o = o || {};
    var lop = kq.tt === 'dung' ? 'dung' : kq.tt === 'trong' ? 'trung' : 'sai';
    var td = kq.tt === 'dung' ? 'Đúng.' : kq.tt === 'phan' ? 'Đúng một phần.' : kq.tt === 'trong' ? 'Em bỏ trống câu này.' : 'Chưa đúng.';
    var p = h('div', { class: 'ph hsg-tra ' + lop, role: 'status' }, [h('b', { text: td + ' ' + vn(kq.d) + '/' + vn(kq.m) + ' điểm' })]);
    var dl = h('dl');
    function dong(t, v) { if (v) { dl.appendChild(h('dt', { text: t })); dl.appendChild(typeof v === 'string' ? h('dd', { text: v }) : h('dd', {}, [v])); } }
    dong('Bài làm của em', moTa(q, tl)); dong('Đáp án', dapAn(q));
    dong('Cách suy luận', q.gt || 'Chưa có lời giải; chờ thầy bổ sung.');
    if (kq.tt !== 'dung') dong('Bước cần sửa', loiRieng(q, tl) || q.loi_chung || null);
    if (q.nghi_them) { var tra = h('p', { hidden: true, text: q.nghi_them.dap }); dong('Nghĩ thêm', h('div', {}, [h('p', { text: q.nghi_them.hoi }), h('button', { type: 'button', class: 'nut phu nho-nut', text: 'Xem gợi ý trả lời', onclick: function (e) { tra.hidden = false; e.target.hidden = true; } }), tra])); }
    if (q.on) dong('Bài cần đọc lại', h('a', { href: GOC + q.on, text: q.on_ten || 'Mục kiến thức liên quan' }));
    p.appendChild(dl);
    var nut = h('div', { class: 'cau-nut' }), tt = tuongTu(q);
    if (tt) nut.appendChild(h('a', { class: 'nut phu', href: url('ids=' + tt.id + '&tu=' + q.id), text: 'Làm câu tương tự' }));
    if (q.on) nut.appendChild(h('a', { class: 'nut phu', href: GOC + q.on, text: 'Học lại phần này' }));
    if (kq.tt !== 'dung' && !o.anOnSai) nut.appendChild(h('a', { class: 'nut phu', href: url('che=sai'), text: 'Ôn câu sai' }));
    p.appendChild(nut);
    p.appendChild(h('p', { class: 'cau-nguon', text: 'Mã câu ' + q.id + ' · ' + (q.nguon || 'chưa ghi căn cứ') + ' · ' + (q.tt || 'chờ giáo viên duyệt') }));
    return p;
  }

  // ----- Câu ở chế độ luyện: có gợi ý, phản hồi ngay -----
  function cauLuyen(q, nhan, onXong) {
    var box = h('div', { class: 'cau-hoc' }), st = { tl: null, goiY: false, kq: null };
    function ve(focus) {
      box.innerHTML = '';
      var el = veCau(q, { nhan: nhan, tl: st.tl, khoa: !!st.kq, muc: st.kq ? 2 : 0, onDoi: function (v) { st.tl = v; tb.hidden = true; } });
      var nut = h('div', { class: 'cau-nut' }), tb = h('span', { class: 'nho', role: 'status', hidden: true, text: 'Em chưa trả lời câu này.' });
      if (st.goiY && q.goi_y) el.appendChild(h('div', { class: 'ph trung hsg-goi-y' }, [h('b', { text: 'Gợi ý' }), h('p', { text: q.goi_y }), h('p', { class: 'nho', text: 'Câu có xem gợi ý được ghi riêng, không tính vào điểm kỹ năng.' })]));
      if (st.kq) {
        el.appendChild(traBai(q, st.tl, st.kq));
        nut.appendChild(h('button', { type: 'button', class: 'nut phu', text: 'Làm lại câu này', onclick: function () { st = { tl: null, goiY: false, kq: null }; ve(true); } }));
      } else {
        nut.appendChild(h('button', { type: 'button', class: 'nut chinh', text: 'Kiểm tra', onclick: function () {
          var kq = cham(q, st.tl); if (kq.tt === 'trong') { tb.hidden = false; return; }
          st.kq = kq; ghi(q, kq, st.goiY, 'luyen'); ve(true); if (onXong) onXong();
        } }));
        if (q.goi_y && !st.goiY) nut.appendChild(h('button', { type: 'button', class: 'nut phu', text: 'Xem gợi ý', onclick: function () { st.goiY = true; ve(true); } }));
        nut.appendChild(tb);
      }
      el.appendChild(nut); box.appendChild(el);
      if (focus) { var f = box.querySelector('.hsg-tra') || box.querySelector('.hsg-goi-y') || box.querySelector('input:not([disabled])'); if (f) { f.setAttribute('tabindex', '-1'); f.focus({ preventScroll: true }); } }
    }
    ve(false); return box;
  }
  function dsLuyen(goc, ds, trongTb) {
    var dau = h('p', { class: 'hsg-dem', role: 'status' });
    function cap() {
      var lam = ds.filter(function (q) { return S.kq[q.id]; }), dung = lam.filter(function (q) { return !S.on[q.id]; });
      dau.textContent = 'Đã làm ' + lam.length + '/' + ds.length + ' câu · đang đúng ' + dung.length + ' câu. Kết quả lưu trên máy này, chưa tự gửi cho thầy.';
    }
    goc.appendChild(dau);
    if (!ds.length) { goc.appendChild(h('div', { class: 'trong' }, [h('b', { text: 'Chưa có câu phù hợp' }), trongTb || 'Ngân hàng chưa có câu cho lựa chọn này.'])); dau.hidden = true; return; }
    ds.forEach(function (q, i) { goc.appendChild(cauLuyen(q, 'Câu ' + (i + 1) + '/' + ds.length + ' · ' + (tenBai(q.bai) ? 'Bài ' + (q.bai < 10 ? '0' : '') + q.bai : ''), cap)); });
    cap();
  }
  HSG.dsLuyen = dsLuyen;

  // ----- Thống kê -----
  // Chỉ tính lần trả lời đầu, không xem gợi ý, không bỏ trống.
  function thongKe(loc) {
    var r = { d: 0, m: 0, n: 0, goiY: 0, trong: 0, saiDau: 0, suaDuoc: 0, lam: 0 };
    D.cau.forEach(function (q) {
      if (loc && !loc(q)) return; var k = S.kq[q.id]; if (!k) return; r.lam++;
      if (k.h) { r.goiY++; return; } if (k.tr) { r.trong++; return; }
      r.n++; r.d += k.f; r.m += k.m;
      if (k.f < k.m - 1e-9) { r.saiDau++; if (k.n > 1 && k.l >= k.m - 1e-9) r.suaDuoc++; }
    });
    r.tl = r.m ? 100 * r.d / r.m : null; return r;
  }
  function nhanXet(r) {
    var N = D.nguong; if (r.n < N.toi_thieu) return { ma: 'thieu', ten: 'Chưa đủ dữ liệu', them: 'Mới có ' + r.n + ' câu trả lời độc lập; cần từ ' + N.toi_thieu + ' câu để nhận xét.' };
    var t = r.tl, m = N.muc;
    if (t < m[0]) return { ma: 'nen', ten: 'Cần ôn nền tảng' }; if (t < m[1]) return { ma: 'cung-co', ten: 'Đang củng cố' };
    if (t < m[2]) return { ma: 'van-dung', ten: 'Vận dụng được' }; return { ma: 'nang-cao', ten: 'Thử sức nâng cao' };
  }
  HSG.thongKe = thongKe; HSG.nhanXet = nhanXet;
  function bangTk(ds, tenCot) { // ds: [{ten, r, href, nut}]
    var t = h('table', { class: 'hsg-tk' }), hd = h('tr');
    [tenCot, 'Điểm đạt / tối đa', 'Số câu đã làm', 'Tỉ lệ', 'Nhận xét', 'Luyện tiếp'].forEach(function (c) { hd.appendChild(h('th', { scope: 'col', text: c })); });
    t.appendChild(h('thead', {}, [hd])); var tb = h('tbody');
    ds.forEach(function (x) {
      var r = x.r, nx = nhanXet(r), phu = [];
      if (r.goiY) phu.push(r.goiY + ' câu có xem gợi ý (ghi riêng)'); if (r.trong) phu.push(r.trong + ' câu bỏ trống (ghi riêng)');
      if (r.saiDau) phu.push('Sau khi ôn: làm đúng lại ' + r.suaDuoc + '/' + r.saiDau + ' câu từng sai');
      tb.appendChild(h('tr', { 'data-muc': nx.ma }, [h('th', { scope: 'row', text: x.ten }), h('td', { text: r.n ? vn(r.d) + ' / ' + vn(r.m) : '–' }), h('td', { text: String(r.n) + (r.lam > r.n ? ' (+' + (r.lam - r.n) + ' ghi riêng)' : '') }), h('td', { text: r.tl == null ? '–' : Math.round(r.tl) + '%' }),
        h('td', {}, [h('b', { text: nx.ten }), nx.them ? h('span', { class: 'nho', text: ' ' + nx.them }) : null, phu.length ? h('span', { class: 'nho', text: ' ' + phu.join('. ') + '.' }) : null]),
        h('td', {}, [x.href ? h('a', { class: 'nut phu nho-nut', href: x.href, text: x.nut || 'Luyện tiếp' }) : h('span', { class: 'nho', text: 'Chưa có câu' })])]));
    });
    t.appendChild(tb); return h('div', { class: 'bang' }, [t]);
  }
  function tkKyNang(loc) { return Object.keys(D.kn).map(function (k) { return { ten: k + '. ' + D.kn[k], k: k, r: thongKe(function (q) { return q.kn === k && (!loc || loc(q)); }), href: luyen().some(function (q) { return q.kn === k; }) ? url('kn=' + k + '&n=5') : null, nut: 'Luyện kỹ năng ' + k }; }); }
  function tkBai() { return D.bai.map(function (b) { return { ten: 'Bài ' + (b.so < 10 ? '0' : '') + b.so + '. ' + b.ten, r: thongKe(function (q) { return q.bai === b.so; }), href: b.co ? url('bai=' + b.so) : null, nut: 'Luyện bài này' }; }); }
  // Nhận xét cụ thể theo kỹ năng con: chỉ tạo khi có dữ liệu thật.
  function phanHoi() {
    var ds = Object.keys(D.ky || {}).map(function (k) { var r = thongKe(function (q) { return q.ky === k; }); return { k: k, ten: D.ky[k], r: r, dung: D.cau.filter(function (q) { var x = S.kq[q.id]; return q.ky === k && x && !x.h && !x.tr && x.f >= x.m - 1e-9; }).length }; }).filter(function (x) { return x.r.n >= 3; });
    if (!ds.length) return null;
    ds.sort(function (a, b) { return a.r.tl - b.r.tl; });
    var yeu = ds[0], manh = ds[ds.length - 1], con = xepUuTien(luyen().filter(function (q) { return q.ky === yeu.k; })).slice(0, 3), nKy = con.length, knY = (con[0] || {}).kn;
    // Ngân hàng chưa đủ 3 câu cho kỹ năng con này: bù bằng câu cùng nhóm kỹ năng và nói rõ.
    if (nKy && nKy < 3) con = con.concat(xepUuTien(luyen().filter(function (q) { return q.kn === knY && q.ky !== yeu.k; })).slice(0, 3 - nKy));
    var lam = !con.length ? 'lại các câu đã sai về “' + yeu.ten + '”' : con.length === nKy ? con.length + ' câu về “' + yeu.ten + '”' : con.length + ' câu: ' + nKy + ' câu về “' + yeu.ten + '” và ' + (con.length - nKy) + ' câu cùng nhóm kỹ năng ' + knY;
    if (yeu.r.tl >= D.nguong.muc[1]) return { van: 'Ở các kỹ năng đã có đủ dữ liệu, em đều đạt từ ' + D.nguong.muc[1] + '% trở lên. Kỹ năng thấp nhất hiện là “' + yeu.ten + '” (' + yeu.dung + '/' + yeu.r.n + ' câu đúng).', ids: con, ten: yeu.ten };
    var v = (manh !== yeu ? 'Em làm đúng ' + manh.dung + '/' + manh.r.n + ' câu về “' + manh.ten + '” nhưng mới đúng ' : 'Em mới đúng ') + yeu.dung + '/' + yeu.r.n + ' câu về “' + yeu.ten + '”. Em hãy ôn phần này rồi làm ' + lam + '.';
    return { van: v, ids: con, ten: yeu.ten };
  }
  HSG.phanHoi = phanHoi;

  // ----- Phiếu kết quả để in hoặc lưu PDF -----
  function phieu(td, dong, ky, goiY) {
    var p = h('section', { class: 'hsg-phieu', 'aria-label': 'Phiếu kết quả' }, [h('h2', { text: 'Phiếu kết quả · ' + td }), h('p', { class: 'nho', text: 'Cổng học tập Sinh học Thầy Hai · Học sinh giỏi · ' + D.ten + ' · thayhai.io.vn' })]);
    var dl = h('dl'); dong.forEach(function (x) { dl.appendChild(h('dt', { text: x[0] })); dl.appendChild(h('dd', { text: x[1] })); }); p.appendChild(dl);
    if (ky) { p.appendChild(h('h3', { text: 'Theo kỹ năng' })); p.appendChild(ky); }
    if (goiY && goiY.length) { p.appendChild(h('h3', { text: 'Gợi ý ôn tập' })); var ul = h('ul'); goiY.forEach(function (g) { ul.appendChild(h('li', { text: g })); }); p.appendChild(ul); }
    p.appendChild(h('p', { class: 'nho', text: 'Họ tên (tự ghi nếu nộp cho thầy): ........................................  Phiếu do học sinh tự in từ kết quả lưu trên máy; kết quả chưa tự gửi cho thầy và chưa được giáo viên xác nhận. Đây là kết quả trên các bài đã làm, không phải xếp loại năng lực.' }));
    p.appendChild(h('div', { class: 'cau-nut' }, [h('button', { type: 'button', class: 'nut chinh', text: 'In hoặc lưu PDF phiếu kết quả', onclick: function () { document.body.classList.add('in-phieu'); window.print(); setTimeout(function () { document.body.classList.remove('in-phieu'); }, 500); } })]));
    return p;
  }
  function bangKyNhanh(ds) { // bảng kỹ năng của một lượt làm
    var t = h('table', { class: 'hsg-tk' }), hd = h('tr'); ['Kỹ năng', 'Điểm đạt / tối đa', 'Số câu', 'Bỏ trống'].forEach(function (c) { hd.appendChild(h('th', { scope: 'col', text: c })); });
    t.appendChild(h('thead', {}, [hd])); var tb = h('tbody');
    Object.keys(D.kn).forEach(function (k) {
      var x = ds.filter(function (c) { return c.q.kn === k; }); if (!x.length) return;
      tb.appendChild(h('tr', {}, [h('th', { scope: 'row', text: k + '. ' + D.kn[k] }), h('td', { text: vn(x.reduce(function (a, c) { return a + c.kq.d; }, 0)) + ' / ' + vn(x.reduce(function (a, c) { return a + c.kq.m; }, 0)) }), h('td', { text: String(x.length) }), h('td', { text: String(x.filter(function (c) { return c.kq.tt === 'trong'; }).length) })]));
    });
    t.appendChild(tb); return h('div', { class: 'bang' }, [t]);
  }

  // ----- Bài có nộp: kiểm tra đầu vào, thi thử bản tự luyện -----
  var dongHo = null;
  function dsCauDe(de) { var r = []; de.muc.forEach(function (m) { m.cau.forEach(function (id) { r.push(Q[id]); }); }); return r; }
  function nop(de, goc, tuDong) {
    var dg = S.dang[de.ma]; if (!dg) return false;           // đã nộp rồi: không nộp lần hai
    delete S.dang[de.ma]; if (dongHo) { clearInterval(dongHo); dongHo = null; }
    var ct = dsCauDe(de).map(function (q) { var tl = dg.tl[q.id], kq = cham(q, tl == null ? null : tl); ghi(q, kq, false, de.ma); return { id: q.id, tl: tl == null ? null : tl, d: kq.d, m: kq.m, tt: kq.tt }; });
    var luot = { id: dg.bd, ma: de.ma, t: Date.now(), het: tuDong ? 1 : 0, ct: ct, d: ct.reduce(function (a, c) { return a + c.d; }, 0), m: ct.reduce(function (a, c) { return a + c.m; }, 0) };
    if (!S.luot.some(function (l) { return l.id === luot.id && l.ma === luot.ma; })) S.luot.push(luot);
    if (S.luot.length > 30) S.luot = S.luot.slice(-30);
    luu(); veKetQua(de, goc, luot); return true;
  }
  HSG.nop = nop;
  function goiYBatDau(ct) { // từ bài đầu vào: đề xuất điểm bắt đầu, không kết luận năng lực
    var r = [], theoKn = {}, baiSai = [];
    ct.forEach(function (c) { var k = c.q.kn; theoKn[k] = theoKn[k] || { d: 0, m: 0 }; theoKn[k].d += c.kq.d; theoKn[k].m += c.kq.m; if (c.kq.d < c.kq.m - 1e-9 && baiSai.indexOf(c.q.bai) < 0) baiSai.push(c.q.bai); });
    baiSai.sort(function (a, b) { return a - b; });
    var co = baiSai.filter(function (n) { var b = tenBai(n); return b && b.co; }), b0;
    if (co.length) { b0 = tenBai(co[0]); r.push({ van: 'Bắt đầu từ Bài ' + (b0.so < 10 ? '0' : '') + b0.so + '. ' + b0.ten + ': đây là bài đầu tiên theo thứ tự chuyên đề mà em còn làm chưa trọn điểm ở bài đầu vào.', href: GOC + b0.url, nut: 'Học bài này' }); }
    else if (baiSai.length) r.push({ van: 'Các câu em chưa trọn điểm thuộc bài ' + baiSai.join(', ') + '; những bài này đang được soạn. Em luyện theo kỹ năng trong lúc chờ.' });
    else r.push({ van: 'Em làm trọn điểm 16 câu đầu vào. Em có thể thử một đề thi thử, rồi quay lại bài nào còn vướng.', href: url('de=thi-1'), nut: 'Thi thử' });
    var yeu = Object.keys(theoKn).sort(function (a, b) { return theoKn[a].d / theoKn[a].m - theoKn[b].d / theoKn[b].m; })[0];
    if (yeu && theoKn[yeu].d < theoKn[yeu].m - 1e-9 && luyen().some(function (q) { return q.kn === yeu; })) r.push({ van: 'Kỹ năng có điểm thấp nhất trong bài này là ' + yeu + ' (' + D.kn[yeu] + '): ' + vn(theoKn[yeu].d) + '/' + vn(theoKn[yeu].m) + ' điểm. Mỗi kỹ năng mới có 4 câu nên chưa đủ dữ liệu để nhận xét; em luyện thêm để có kết quả rõ hơn.', href: url('kn=' + yeu + '&n=5'), nut: 'Luyện kỹ năng ' + yeu });
    return r;
  }
  function veKetQua(de, goc, luot) {
    goc.innerHTML = ''; window.scrollTo(0, 0);
    var ct = luot.ct.filter(function (c) { return Q[c.id]; }).map(function (c) { var q = Q[c.id]; return { q: q, tl: c.tl, kq: cham(q, c.tl) }; });
    var d = ct.reduce(function (a, c) { return a + c.kq.d; }, 0), m = ct.reduce(function (a, c) { return a + c.kq.m; }, 0), t10 = m ? 10 * d / m : 0;
    var bo = ct.filter(function (c) { return c.kq.tt === 'trong'; }).length, sai = ct.filter(function (c) { return c.kq.d < c.kq.m - 1e-9; });
    var tq = h('section', { class: 'khoi hsg-kq', tabindex: '-1' }, [h('h2', { text: 'Kết quả · ' + de.ten }),
      h('p', { class: 'hsg-diem' }, [h('b', { text: vn(t10, 2) }), ' / 10 điểm']),
      h('p', { text: 'Điểm đạt ' + vn(d) + ' trên tối đa ' + vn(m) + '. Điểm thang 10 = 10 × điểm đạt ÷ điểm tối đa, chỉ làm tròn khi hiển thị. Bỏ trống ' + bo + ' câu (nhận 0 điểm).' }),
      luot.het ? h('p', { class: 'thu-nghiem', text: 'Hết giờ: bài được nộp tự động một lần với các câu em đã trả lời.' }) : null,
      h('p', { class: 'nho', text: 'Làm lúc ' + ngay(luot.t) + '. Kết quả lưu trên máy này, chưa tự gửi cho thầy.' })]);
    goc.appendChild(tq);
    var goiY = [];
    if (de.ma === 'dau-vao') {
      var bd = h('section', { class: 'khoi' }, [h('h2', { text: 'Em nên bắt đầu từ đâu' })]);
      goiYBatDau(ct).forEach(function (g) { goiY.push(g.van); bd.appendChild(h('p', { text: g.van })); if (g.href) bd.appendChild(h('p', {}, [h('a', { class: 'nut chinh', href: g.href, text: g.nut })])); });
      bd.appendChild(h('p', { class: 'nho', text: 'Đề xuất dựa trên 16 câu đã làm, không phải xếp loại năng lực.' })); goc.appendChild(bd);
    } else if (sai.length) goiY.push('Ôn lại ' + sai.length + ' câu chưa trọn điểm rồi làm câu tương tự cùng kỹ năng.');
    var nut = h('div', { class: 'cau-nut' });
    if (sai.length) nut.appendChild(h('a', { class: 'nut chinh', href: url('ids=' + sai.map(function (c) { return c.q.id; }).join(',') + '&ten=on-sai'), text: 'Ôn câu sai của lượt này (' + sai.length + ')' }));
    nut.appendChild(h('a', { class: 'nut phu', href: GOC + 'tien-bo/', text: 'Xem tiến bộ' })); nut.appendChild(h('a', { class: 'nut phu', href: GOC, text: 'Về chuyên đề' }));
    tq.appendChild(nut);
    var ky = h('section', { class: 'khoi' }, [h('h2', { text: 'Theo kỹ năng trong lượt này' }), bangKyNhanh(ct)]); goc.appendChild(ky);
    var xem = h('section', { class: 'khoi' }, [h('h2', { text: 'Xem lại từng câu' })]), ncDa = {};
    de.muc.forEach(function (mu) {
      var cs = ct.filter(function (c) { return mu.cau.indexOf(c.q.id) >= 0; });
      xem.appendChild(h('h3', { text: mu.ten + ' · ' + vn(cs.reduce(function (a, c) { return a + c.kq.d; }, 0)) + '/' + vn(mu.diem) + ' điểm' }));
      cs.forEach(function (c) { var el = veCau(c.q, { nhan: 'Mã ' + c.q.id, tl: c.tl, khoa: true, muc: 2, anNc: ncDa[c.q.nc] }); if (c.q.nc) ncDa[c.q.nc] = 1; el.appendChild(traBai(c.q, c.tl, c.kq, { anOnSai: true })); xem.appendChild(el); });
    });
    goc.appendChild(xem);
    goc.appendChild(phieu(de.ten, [['Mã bài', de.ma.toUpperCase() + ' · lượt ' + luot.id], ['Ngày làm', ngay(luot.t)], ['Điểm', vn(t10, 2) + ' / 10 (đạt ' + vn(d) + ' trên ' + vn(m) + ')'], ['Bỏ trống', bo + ' câu'], ['Nộp', luot.het ? 'Tự động khi hết giờ' : 'Học sinh tự nộp']], bangKyNhanh(ct), goiY));
    tq.focus({ preventScroll: true });
  }
  function veLamBai(de, goc) {
    var dg = S.dang[de.ma]; goc.innerHTML = '';
    var han = de.phut ? dg.bd + de.phut * 60000 : 0;
    if (han && Date.now() >= han) { nop(de, goc, true); return; }
    var thanh = h('div', { class: 'hsg-thanh', role: 'timer', 'aria-live': 'off' }), dh = h('b', { class: 'hsg-dh', text: '' }), tb = h('span', { class: 'bo-qua', role: 'status', 'aria-live': 'polite' }), demEl = h('span', { class: 'nho' });
    thanh.appendChild(dh); thanh.appendChild(demEl); thanh.appendChild(tb); goc.appendChild(thanh);
    var cauDe = dsCauDe(de);
    function capDem() { var n = cauDe.filter(function (q) { return !trong(q, dg.tl[q.id] == null ? null : dg.tl[q.id]); }).length; demEl.textContent = 'Đã trả lời ' + n + '/' + cauDe.length + ' câu · bài làm tự lưu trên máy'; return cauDe.length - n; }
    if (de.nc && D.nc[de.nc]) { var nc = h('section', { class: 'khoi hsg-de-nc' }, [h('h2', { text: 'Tình huống' })]); veDuLieu(D.nc[de.nc], nc); goc.appendChild(nc); }
    var stt = 0;
    de.muc.forEach(function (mu) {
      var sec = h('section', { class: 'khoi' }, [h('h2', { text: mu.ten + ' (' + vn(mu.diem) + ' điểm)' })]);
      mu.cau.forEach(function (id) { var q = Q[id]; stt++; sec.appendChild(veCau(q, { nhan: 'Ý ' + stt, tl: dg.tl[id] == null ? null : dg.tl[id], anNc: !!de.nc, onDoi: function (v) { dg.tl[id] = v; luu(); capDem(); } })); });
      goc.appendChild(sec);
    });
    var hoi = h('div', { class: 'xac-nhan hsg-xn', hidden: true, role: 'alertdialog', 'aria-label': 'Xác nhận nộp bài' });
    var nutNop = h('button', { type: 'button', class: 'nut chinh', text: 'Nộp bài', onclick: function () {
      var con = capDem(); hoi.innerHTML = '';
      hoi.appendChild(h('p', {}, [h('b', { text: 'Em chắc chắn nộp bài?' }), ' ' + (con ? 'Còn ' + con + ' câu chưa trả lời; câu bỏ trống nhận 0 điểm. ' : 'Em đã trả lời đủ các câu. ') + 'Sau khi nộp không sửa được bài làm.']));
      hoi.appendChild(h('div', { class: 'cau-nut' }, [h('button', { type: 'button', class: 'nut chinh', text: 'Nộp bài', onclick: function () { nop(de, goc, false); } }), h('button', { type: 'button', class: 'nut phu', text: 'Làm tiếp', onclick: function () { hoi.hidden = true; nutNop.focus(); } })]));
      hoi.hidden = false; hoi.querySelector('button').focus();
    } });
    goc.appendChild(h('div', { class: 'cau-nut hsg-nop' }, [nutNop])); goc.appendChild(hoi); capDem();
    if (han) {
      var bao = {};
      var tik = function () {
        var con = Math.max(0, han - Date.now()), s = Math.ceil(con / 1000), p = Math.floor(s / 60), g = s % 60;
        dh.textContent = 'Còn ' + (p < 10 ? '0' : '') + p + ':' + (g < 10 ? '0' : '') + g; thanh.classList.toggle('gap', s <= 60);
        [300, 60].forEach(function (moc) { if (s <= moc && !bao[moc] && s > moc - 5) { bao[moc] = 1; tb.textContent = 'Còn ' + moc / 60 + ' phút.'; } });
        if (con <= 0) nop(de, goc, true);
      };
      tik(); dongHo = setInterval(tik, 500);
    } else dh.textContent = 'Không tính giờ';
  }
  function veMoDe(de, goc) {
    goc.innerHTML = '';
    var cu = S.luot.filter(function (l) { return l.ma === de.ma; }), sec = h('section', { class: 'khoi' }, [h('h2', { text: de.ten })]);
    (de.mo_ta || []).forEach(function (t) { sec.appendChild(h('p', { text: t })); });
    var ul = h('ul'); de.muc.forEach(function (m) { ul.appendChild(h('li', { text: m.ten + ': ' + vn(m.diem) + ' điểm, ' + m.cau.length + ' ý tự chấm' })); }); sec.appendChild(ul);
    sec.appendChild(h('p', { text: (de.phut ? 'Thời gian ' + de.phut + ' phút, tính từ lúc bấm bắt đầu; hết giờ bài tự nộp một lần. ' : 'Không tính giờ. ') + 'Không có gợi ý; đáp án và lời giải chỉ hiện sau khi nộp. Bài đang làm được lưu trên máy nếu em lỡ tải lại trang.' }));
    if (!TH.luuDuoc()) sec.appendChild(h('p', { class: 'thu-nghiem', text: 'Trình duyệt đang chặn lưu dữ liệu: nếu đóng thẻ, bài đang làm và kết quả sẽ mất. Em vẫn làm được và nên in phiếu kết quả ngay sau khi nộp.' }));
    var nut = h('div', { class: 'cau-nut' });
    nut.appendChild(h('button', { type: 'button', class: 'nut chinh', text: S.dang[de.ma] ? 'Làm tiếp bài đang dở' : cu.length ? 'Làm lại từ đầu' : 'Bắt đầu', onclick: function () { if (!S.dang[de.ma]) { S.dang[de.ma] = { bd: Date.now(), tl: {} }; luu(); } veLamBai(de, goc); } }));
    if (de.tu_luan) nut.appendChild(h('a', { class: 'nut phu', href: url('de=' + de.ma + '&kieu=tl'), text: 'Làm bản tự luận' }));
    if (cu.length) nut.appendChild(h('button', { type: 'button', class: 'nut phu', text: 'Xem kết quả lần gần nhất', onclick: function () { veKetQua(de, goc, cu[cu.length - 1]); } }));
    sec.appendChild(nut);
    if (cu.length) sec.appendChild(h('p', { class: 'nho', text: 'Em đã nộp ' + cu.length + ' lượt. Điểm kỹ năng chỉ tính lần làm đầu tiên của mỗi câu; làm lại được ghi ở phần “sau khi ôn”.' }));
    goc.appendChild(sec);
  }

  // ----- Thi thử bản tự luận: viết, lưu, xuất, tự đối chiếu theo tiêu chí -----
  function veTuLuan(de, goc) {
    var K = de.ma, T = de.tu_luan, st = S.tl[K]; goc.innerHTML = '';
    function taiVe() {
      var v = ['BÀI TỰ LUẬN · ' + de.ten, 'Mã bài: ' + K.toUpperCase() + ' · bắt đầu ' + ngay(st.bd) + (st.nop ? ' · nộp ' + ngay(st.nop) : ' · chưa nộp'), 'Họ tên (tự ghi): ', ''];
      T.cau.forEach(function (c) { v.push(c.ten + ' (' + vn(c.diem) + ' điểm)', c.de, '', 'BÀI LÀM:', st.bai[c.ma] || '(bỏ trống)', ''); });
      if (st.nop) v.push('Điểm tự đối chiếu: ' + vn(tuCham()) + ' / 10 · Điểm giáo viên xác nhận: ........ / 10');
      var a = h('a', { href: URL.createObjectURL(new Blob(['\ufeff' + v.join('\r\n')], { type: 'text/plain;charset=utf-8' })), download: 'bai-tu-luan-' + K + '.txt' }); document.body.appendChild(a); a.click(); a.remove();
    }
    function tuCham() { var t = 0; T.cau.forEach(function (c) { c.tieu_chi.forEach(function (tc) { t += +(st.tu[tc.y] || 0); }); }); return t; }
    if (!st) {
      var mo = h('section', { class: 'khoi' }, [h('h2', { text: de.ten + ' · bản tự luận' }),
        h('p', { text: 'Em viết lập luận đầy đủ cho 2 câu trong ' + de.phut + ' phút. Bài viết được lưu trên máy này. Sau khi nộp, em thấy bảng tiêu chí để tự đối chiếu và có thể in hoặc tải bài để gửi thầy.' }),
        h('p', { text: 'Máy không chấm bài tự luận và không dò từ khóa. Điểm em tự đối chiếu chỉ để tham khảo; điểm chính thức do giáo viên xác nhận.' }),
        h('div', { class: 'cau-nut' }, [h('button', { type: 'button', class: 'nut chinh', text: 'Bắt đầu viết', onclick: function () { S.tl[K] = { bd: Date.now(), bai: {}, tu: {} }; luu(); veTuLuan(de, goc); } }), h('a', { class: 'nut phu', href: url('de=' + K), text: 'Làm bản tự luyện (chấm tự động)' })])]);
      goc.appendChild(mo); return;
    }
    var han = st.bd + de.phut * 60000;
    if (!st.nop && Date.now() >= han) { st.nop = han; st.het = 1; luu(); }
    if (de.nc && D.nc[de.nc]) { var nc = h('section', { class: 'khoi hsg-de-nc' }, [h('h2', { text: 'Tình huống' })]); veDuLieu(D.nc[de.nc], nc); goc.appendChild(nc); }
    if (!st.nop) {
      var thanh = h('div', { class: 'hsg-thanh', role: 'timer' }), dh = h('b', { class: 'hsg-dh' }); thanh.appendChild(dh); thanh.appendChild(h('span', { class: 'nho', text: 'Bài viết tự lưu trên máy' })); goc.insertBefore(thanh, goc.firstChild);
      T.cau.forEach(function (c) {
        var ta = h('textarea', { rows: 10, 'aria-label': 'Bài làm ' + c.ten, placeholder: 'Viết bài làm của em ở đây…', oninput: function () { st.bai[c.ma] = ta.value; luu(); } }); ta.value = st.bai[c.ma] || '';
        goc.appendChild(h('section', { class: 'khoi' }, [h('h2', { text: c.ten + ' (' + vn(c.diem) + ' điểm)' }), h('p', { class: 'cau-de', text: c.de }), ta]));
      });
      var xong = function (het) { if (st.nop) return; st.nop = Date.now(); if (het) st.het = 1; luu(); if (dongHo) { clearInterval(dongHo); dongHo = null; } veTuLuan(de, goc); window.scrollTo(0, 0); };
      var hoi = h('div', { class: 'xac-nhan hsg-xn', hidden: true, role: 'alertdialog', 'aria-label': 'Xác nhận nộp bài' }, [h('p', {}, [h('b', { text: 'Em chắc chắn nộp bài?' }), ' Sau khi nộp không sửa được bài viết.']), h('div', { class: 'cau-nut' }, [h('button', { type: 'button', class: 'nut chinh', text: 'Nộp bài', onclick: function () { xong(false); } }), h('button', { type: 'button', class: 'nut phu', text: 'Viết tiếp', onclick: function () { hoi.hidden = true; } })])]);
      goc.appendChild(h('div', { class: 'cau-nut hsg-nop' }, [h('button', { type: 'button', class: 'nut chinh', text: 'Nộp bài', onclick: function () { hoi.hidden = false; hoi.querySelector('button').focus(); } }), h('button', { type: 'button', class: 'nut phu', text: 'Tải bài đang viết (.txt)', onclick: taiVe })]));
      goc.appendChild(hoi);
      var tik = function () { var s = Math.ceil(Math.max(0, han - Date.now()) / 1000), p = Math.floor(s / 60), g = s % 60; dh.textContent = 'Còn ' + (p < 10 ? '0' : '') + p + ':' + (g < 10 ? '0' : '') + g; thanh.classList.toggle('gap', s <= 60); if (s <= 0) xong(true); };
      tik(); dongHo = setInterval(tik, 500); return;
    }
    var tong = h('b', { text: '' }), dau = h('section', { class: 'khoi hsg-kq' }, [h('h2', { text: 'Đã nộp · ' + de.ten + ' · bản tự luận' }),
      st.het ? h('p', { class: 'thu-nghiem', text: 'Hết giờ: bài được nộp tự động một lần với phần em đã viết.' }) : null,
      h('p', {}, ['Điểm tự đối chiếu: ', tong, ' / 10 · Điểm giáo viên xác nhận: chưa có (thầy chấm trên bản in hoặc tệp em gửi).']),
      h('p', { class: 'nho', text: 'Nộp lúc ' + ngay(st.nop) + '. Em đọc từng tiêu chí, so với bài viết rồi tự chọn mức điểm. Máy không đọc bài viết của em.' })]);
    goc.insertBefore(dau, goc.firstChild);
    function cap() { tong.textContent = vn(tuCham(), 2); }
    T.cau.forEach(function (c) {
      var sec = h('section', { class: 'khoi' }, [h('h2', { text: c.ten + ' (' + vn(c.diem) + ' điểm)' }), h('p', { class: 'cau-de', text: c.de }), h('h3', { text: 'Bài làm của em' }), h('p', { class: 'hsg-bai-viet', text: st.bai[c.ma] || '(bỏ trống)' }), h('h3', { text: 'Bảng tiêu chí' })]);
      var t = h('table', { class: 'hsg-tk hsg-tc' }), hd = h('tr'); ['Ý', 'Nội dung cần đạt', 'Điểm', 'Căn cứ', 'Em tự đối chiếu'].forEach(function (x) { hd.appendChild(h('th', { scope: 'col', text: x })); });
      t.appendChild(h('thead', {}, [hd])); var tb = h('tbody');
      c.tieu_chi.forEach(function (tc) {
        var sel = h('select', { 'aria-label': 'Điểm tự đối chiếu ý ' + tc.y, onchange: function () { st.tu[tc.y] = +sel.value; luu(); cap(); } });
        for (var v = 0; v <= tc.diem + 1e-9; v += (tc.buoc || 0.25)) sel.appendChild(h('option', { value: v, selected: +(st.tu[tc.y] || 0) === v, text: vn(v, 2) }));
        tb.appendChild(h('tr', {}, [h('th', { scope: 'row', text: tc.y }), h('td', { text: tc.nd }), h('td', { text: vn(tc.diem, 2) }), h('td', { text: tc.can_cu }), h('td', {}, [sel])]));
      });
      t.appendChild(tb); sec.appendChild(h('div', { class: 'bang' }, [t])); goc.appendChild(sec);
    });
    goc.appendChild(h('div', { class: 'cau-nut hsg-nop' }, [h('button', { type: 'button', class: 'nut chinh', text: 'In hoặc lưu PDF để gửi thầy', onclick: function () { window.print(); } }), h('button', { type: 'button', class: 'nut phu', text: 'Tải bài làm (.txt)', onclick: taiVe }),
      h('button', { type: 'button', class: 'nut phu', text: 'Viết lại từ đầu', onclick: function () { if (window.confirm('Xóa bài viết này trên máy và viết lại từ đầu?')) { delete S.tl[K]; luu(); veTuLuan(de, goc); } } }), h('a', { class: 'nut phu', href: GOC, text: 'Về chuyên đề' })]));
    cap();
  }

  // ----- Phòng luyện HSG -----
  function khoiPhong(goc) {
    var ten = document.getElementById('hsg-ten'), phu = document.getElementById('hsg-phu'), de = TH.tham('de'), ds, td, mt = '';
    function dat(a, b) { if (ten) ten.textContent = a; if (phu) phu.textContent = b || ''; document.title = a + ' · Học sinh giỏi · Cổng học tập Sinh học Thầy Hai'; }
    goc.innerHTML = '';
    if (de) {
      var d = D.de[de];
      if (!d) { dat('Chưa có bài này', ''); goc.appendChild(h('div', { class: 'trong' }, [h('b', { text: 'Đang soạn' }), 'Bài này chưa có trong ngân hàng. ', h('a', { href: GOC, text: 'Về chuyên đề' })])); return; }
      dat(d.ten, d.phut ? d.phut + ' phút · 10 điểm' : 'Không tính giờ');
      if (TH.tham('kieu') === 'tl' && d.tu_luan) { veTuLuan(d, goc); return; }
      if (S.dang[de]) veLamBai(d, goc); else veMoDe(d, goc); return;
    }
    var bai = parseInt(TH.tham('bai'), 10), kn = TH.tham('kn'), ky = TH.tham('ky'), ids = TH.tham('ids'), n = parseInt(TH.tham('n'), 10) || 0;
    if (TH.tham('che') === 'sai') { ds = D.cau.filter(function (q) { return S.on[q.id]; }); td = 'Ôn câu sai'; mt = ds.length + ' câu em làm chưa trọn điểm ở lần gần nhất. Làm đúng thì câu rời khỏi danh sách.'; }
    else if (ids) { ds = ids.split(',').map(function (i) { return Q[i]; }).filter(Boolean); td = TH.tham('tu') ? 'Câu tương tự' : TH.tham('ten') === 'on-sai' ? 'Ôn câu sai của lượt vừa làm' : 'Luyện ' + ds.length + ' câu đã chọn'; mt = TH.tham('tu') ? 'Cùng kỹ năng với câu ' + TH.tham('tu') + '.' : ''; }
    else if (ky && D.ky[ky]) { ds = xepUuTien(luyen().filter(function (q) { return q.ky === ky; })); if (n) ds = ds.slice(0, n); td = 'Luyện: ' + D.ky[ky]; mt = 'Ưu tiên câu em chưa làm, rồi đến câu đang sai.'; }
    else if (kn && D.kn[kn]) { ds = xepUuTien(luyen().filter(function (q) { return q.kn === kn; })); if (n) ds = ds.slice(0, n); td = 'Luyện kỹ năng ' + kn; mt = D.kn[kn] + '. Ưu tiên câu em chưa làm, rồi đến câu đang sai.'; }
    else if (bai && tenBai(bai)) { ds = luyen().filter(function (q) { return q.bai === bai; }); td = 'Luyện Bài ' + (bai < 10 ? '0' : '') + bai; mt = tenBai(bai).ten; }
    else { veChonKyNang(goc); dat('Luyện theo kỹ năng', 'Chọn một kỹ năng hoặc một bài'); return; }
    dat(td, mt); goc.appendChild(h('p', { class: 'thu-nghiem', html: '<b>Bản thử nghiệm.</b> Câu hỏi và lời giải do trợ lí soạn, đang chờ thầy duyệt.' }));
    dsLuyen(goc, ds, TH.tham('che') === 'sai' ? 'Em không còn câu nào trong danh sách ôn. ' : null);
    goc.appendChild(h('div', { class: 'cau-nut' }, [h('a', { class: 'nut phu', href: GOC, text: 'Về chuyên đề' }), h('a', { class: 'nut phu', href: GOC + 'tien-bo/', text: 'Xem tiến bộ' })]));
  }
  function veChonKyNang(goc) {
    var sec = h('section', { class: 'khoi' }, [h('h2', { text: 'Bốn nhóm kỹ năng' })]), ul = h('ul', { class: 'ds' });
    Object.keys(D.kn).forEach(function (k) { var n = luyen().filter(function (q) { return q.kn === k; }).length; ul.appendChild(h('li', {}, [n ? h('a', { class: 'the-hl', href: url('kn=' + k + '&n=5') }, [h('span', {}, [h('b', { text: k + '. ' + D.kn[k] }), h('small', { text: n + ' câu trong ngân hàng · mỗi lượt 5 câu, ưu tiên câu chưa làm' })])]) : h('div', { class: 'the-hl' }, [h('span', {}, [h('b', { text: k + '. ' + D.kn[k] }), h('small', { text: 'Chưa có câu' })])])])); });
    sec.appendChild(ul); goc.appendChild(sec);
    var s2 = h('section', { class: 'khoi' }, [h('h2', { text: 'Theo bài' })]), u2 = h('ul', { class: 'ds' });
    D.bai.forEach(function (b) { var n = luyen().filter(function (q) { return q.bai === b.so; }).length; if (n) u2.appendChild(h('li', {}, [h('a', { class: 'the-hl', href: url('bai=' + b.so) }, [h('span', {}, [h('b', { text: 'Bài ' + (b.so < 10 ? '0' : '') + b.so + '. ' + b.ten }), h('small', { text: n + ' câu' })])])])); });
    if (u2.children.length) { s2.appendChild(u2); goc.appendChild(s2); }
  }

  // ----- Trang tiến bộ -----
  function khoiTienBo(goc) {
    goc.innerHTML = '';
    var tat = thongKe(), coDl = tat.lam > 0;
    goc.appendChild(h('p', { class: 'thu-nghiem', text: 'Đây là kết quả trên các bài em đã làm trên máy này, không phải xếp loại năng lực và không dự đoán kết quả thi. Kết quả chưa tự gửi cho thầy.' }));
    if (!TH.luuDuoc()) goc.appendChild(h('p', { class: 'thu-nghiem', text: 'Trình duyệt đang chặn lưu dữ liệu: số liệu dưới đây sẽ mất khi đóng thẻ. Em nên in phiếu kết quả ngay.' }));
    if (!coDl) { goc.appendChild(h('div', { class: 'trong' }, [h('b', { text: 'Chưa có dữ liệu' }), 'Em chưa làm câu nào trong chuyên đề này. ', h('a', { href: url('de=dau-vao'), text: 'Làm bài kiểm tra đầu vào' }), ' hoặc ', h('a', { href: GOC, text: 'chọn một bài để học' }), '.'])); return; }
    var ph = phanHoi();
    if (ph) { var s0 = h('section', { class: 'khoi hsg-ph' }, [h('h2', { text: 'Nhận xét từ bài em đã làm' }), h('p', { text: ph.van })]); if (ph.ids.length) s0.appendChild(h('p', {}, [h('a', { class: 'nut chinh', href: url('ids=' + ph.ids.map(function (q) { return q.id; }).join(',')), text: 'Làm ' + ph.ids.length + (ph.ids.every(function (q) { return q.ky === ph.ids[0].ky; }) ? ' câu về ' + ph.ten : ' câu được gợi ý') })])); goc.appendChild(s0); }
    var kyDs = tkKyNang();
    goc.appendChild(h('section', { class: 'khoi' }, [h('h2', { text: 'Theo bốn kỹ năng' }), h('p', { class: 'nho', text: 'Điểm kỹ năng tính theo lần trả lời đầu tiên của mỗi câu, sau khi nộp, khi em chưa xem gợi ý. Làm lại không cộng thêm. Ngưỡng tham khảo: dưới ' + D.nguong.toi_thieu + ' câu là chưa đủ dữ liệu; dưới ' + D.nguong.muc[0] + '% cần ôn nền tảng; dưới ' + D.nguong.muc[1] + '% đang củng cố; dưới ' + D.nguong.muc[2] + '% vận dụng được; từ ' + D.nguong.muc[2] + '% thử sức nâng cao.' }), bangTk(kyDs, 'Kỹ năng')]));
    goc.appendChild(h('section', { class: 'khoi' }, [h('h2', { text: 'Theo từng bài' }), bangTk(tkBai(), 'Bài')]));
    var lt = h('section', { class: 'khoi' }, [h('h2', { text: 'Các lượt đã nộp' })]);
    if (S.luot.length) { var ul = h('ul'); S.luot.slice().reverse().forEach(function (l) { var d = D.de[l.ma]; ul.appendChild(h('li', { text: ngay(l.t) + ' · ' + (d ? d.ten : l.ma) + ' · ' + vn(l.m ? 10 * l.d / l.m : 0, 2) + '/10' + (l.het ? ' · tự nộp khi hết giờ' : '') })); }); lt.appendChild(ul); } else lt.appendChild(h('p', { class: 'nho', text: 'Em chưa nộp bài đầu vào hay đề thi thử nào.' }));
    Object.keys(S.tl).forEach(function (k) { var st = S.tl[k], d = D.de[k]; if (!st.nop || !d || !d.tu_luan) return; var t = 0; d.tu_luan.cau.forEach(function (c) { c.tieu_chi.forEach(function (tc) { t += +(st.tu[tc.y] || 0); }); }); lt.appendChild(h('p', { text: ngay(st.nop) + ' · ' + d.ten + ' · bản tự luận · điểm tự đối chiếu ' + vn(t, 2) + '/10 · điểm giáo viên xác nhận: chưa có' })); });
    goc.appendChild(lt);
    var onN = Object.keys(S.on).filter(function (i) { return Q[i]; }).length;
    var goiY = []; if (ph) goiY.push(ph.van); if (onN) goiY.push('Còn ' + onN + ' câu trong danh sách ôn câu sai.');
    kyDs.forEach(function (x) { if (x.r.n < D.nguong.toi_thieu) goiY.push('Kỹ năng ' + x.k + ': chưa đủ dữ liệu, cần làm thêm ' + (D.nguong.toi_thieu - x.r.n) + ' câu.'); });
    var bk = h('table', { class: 'hsg-tk' }), hd = h('tr'); ['Kỹ năng', 'Điểm đạt / tối đa', 'Số câu', 'Tỉ lệ', 'Nhận xét'].forEach(function (c) { hd.appendChild(h('th', { scope: 'col', text: c })); }); bk.appendChild(h('thead', {}, [hd])); var tb = h('tbody');
    kyDs.forEach(function (x) { tb.appendChild(h('tr', {}, [h('th', { scope: 'row', text: x.ten }), h('td', { text: x.r.n ? vn(x.r.d) + ' / ' + vn(x.r.m) : '–' }), h('td', { text: String(x.r.n) }), h('td', { text: x.r.tl == null ? '–' : Math.round(x.r.tl) + '%' }), h('td', { text: nhanXet(x.r).ten })])); }); bk.appendChild(tb);
    goc.appendChild(phieu('Tiến bộ chuyên đề ' + D.ten, [['Mã', 'HSG-' + D.ma.toUpperCase() + '-TIEN-BO'], ['Ngày in', ngay(Date.now())], ['Số câu đã làm', tat.lam + ' câu khác nhau (' + tat.n + ' câu tính điểm kỹ năng, ' + tat.goiY + ' câu có xem gợi ý, ' + tat.trong + ' câu bỏ trống)'], ['Điểm lần đầu', tat.n ? vn(tat.d) + ' / ' + vn(tat.m) : '–']], h('div', { class: 'bang' }, [bk]), goiY));
    goc.appendChild(h('div', { class: 'cau-nut' }, [onN ? h('a', { class: 'nut chinh', href: url('che=sai'), text: 'Ôn câu sai (' + onN + ')' }) : null, h('a', { class: 'nut phu', href: GOC, text: 'Về chuyên đề' })]));
  }

  // ----- Trang chuyên đề và trang bài -----
  function khoiChuyenDe() {
    var g = document.getElementById('hsg-goi'); if (!g) return;
    var coDv = S.luot.some(function (l) { return l.ma === 'dau-vao'; }), lam = thongKe().lam, onN = Object.keys(S.on).filter(function (i) { return Q[i]; }).length;
    var tiep = null; D.bai.forEach(function (b) { if (tiep || !b.co) return; var ds = luyen().filter(function (q) { return q.bai === b.so; }); if (!ds.length || ds.some(function (q) { return !S.kq[q.id]; })) tiep = b; });
    g.innerHTML = '';
    if (!lam && !coDv) g.appendChild(h('p', {}, [h('b', { text: 'Em mới vào chuyên đề này? ' }), D.de['dau-vao'] ? 'Em nên làm bài kiểm tra đầu vào 16 câu trước; kết quả sẽ gợi ý bài nên học đầu tiên. Nếu muốn học ngay, em chọn “Học tiếp”.' : 'Em chọn “Học tiếp” để vào bài đầu tiên đã có.']));
    else g.appendChild(h('p', { text: 'Em đã làm ' + lam + ' câu khác nhau trong chuyên đề này' + (onN ? ', còn ' + onN + ' câu cần ôn lại' : '') + '.' + (tiep ? ' Bài nên học tiếp: Bài ' + (tiep.so < 10 ? '0' : '') + tiep.so + '.' : '') }));
    var ht = document.getElementById('hsg-hoc-tiep'); if (ht && tiep) { ht.href = GOC + tiep.url; var sm = ht.querySelector('small'); if (sm) sm.textContent = 'Bài ' + (tiep.so < 10 ? '0' : '') + tiep.so + '. ' + tiep.ten; }
    document.querySelectorAll('[data-hsg-bai]').forEach(function (el) {
      var so2 = +el.dataset.hsgBai, ds = luyen().filter(function (q) { return q.bai === so2; }), l = ds.filter(function (q) { return S.kq[q.id]; }).length, tt = el.querySelector('.hsg-tt');
      if (tt && ds.length) tt.textContent = l ? 'Đã làm ' + l + '/' + ds.length + ' câu' : ds.length + ' câu luyện';
    });
  }
  function khoiBai(goc) {
    var so2 = +goc.dataset.bai, ds = luyen().filter(function (q) { return q.bai === so2; });
    dsLuyen(goc, ds, 'Bài này chưa có câu luyện.');
  }

  function khoi() {
    var m = document.querySelector('main[data-trang]'), t = m && m.dataset.trang, g;
    if (t === 'hsg-cd') khoiChuyenDe();
    else if (t === 'hsg-luyen' && (g = document.getElementById('hsg-pl'))) khoiPhong(g);
    else if (t === 'hsg-tb' && (g = document.getElementById('hsg-tb'))) khoiTienBo(g);
    else if (t === 'hsg-bai' && (g = document.getElementById('hsg-luyen'))) khoiBai(g);
    var dlg = document.getElementById('phong-to'); if (dlg) dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
    // Hình tĩnh trong trang bài: bấm để phóng to.
    document.addEventListener('click', function (e) { var z = e.target.closest ? e.target.closest('.hsg-zoom[data-tinh]') : null; if (z) phongTo(z.firstElementChild); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', khoi); else khoi();
})();
