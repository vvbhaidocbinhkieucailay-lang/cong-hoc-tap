// Thành phần câu hỏi dùng chung cho trang bài và phòng luyện.
(function () {
  'use strict';
  var TH = window.TH, h = TH.h, dem = 0;
  TH.napBo = function (ma) {
    return new Promise(function (ok, loi) {
      if (TH.bo[ma]) return ok(TH.bo[ma]);
      if (!/^[a-z0-9-]+$/.test(ma)) return loi(new Error('Mã bộ không hợp lệ'));
      var s = document.createElement('script'); s.src = TH.goc + 'assets/du-lieu/bo/' + ma + '.js';
      s.onload = function () { TH.bo[ma] ? ok(TH.bo[ma]) : loi(new Error('Không đọc được bộ ' + ma)); };
      s.onerror = function () { loi(new Error('Không tải được bộ ' + ma)); };
      document.head.appendChild(s);
    });
  };
  TH.timCau = function (bo, id) { var c = (TH.bo[bo] || {}).cau || []; for (var i = 0; i < c.length; i++) if (c[i].id === id) return c[i]; return null; };
  function so(x) { var t = String(x == null ? '' : x).trim().replace(/\s+/g, '').replace(',', '.'); return /^-?\d+(\.\d+)?$/.test(t) ? parseFloat(t) : null; }
  TH.trong = function (q, tl) {
    if (tl == null) return true;
    if (q.loai === 'ds') return !tl.some(function (x) { return x === true || x === false; });
    if (q.loai === 'tln') return String(tl).trim() === '';
    return false;
  };
  TH.cham = function (q, tl) {
    if (TH.trong(q, tl)) return 'trong';
    if (q.loai === 'nlc') return tl === q.d ? 'dung' : 'sai';
    if (q.loai === 'ds') return q.d.every(function (d, i) { return tl[i] === d; }) ? 'dung' : 'sai';
    var a = so(tl), b = so(q.d);
    if (a != null && b != null) return Math.abs(a - b) < 1e-9 ? 'dung' : 'sai';
    return String(tl).trim() === String(q.d).trim() ? 'dung' : 'sai';
  };
  TH.hoanVi = function (q) {
    var n = q.loai === 'nlc' ? q.a.length : 0, p = [], i, j, t;
    for (i = 0; i < n; i++) p.push(i);
    for (i = n - 1; i > 0; i--) { j = Math.floor(Math.random() * (i + 1)); t = p[i]; p[i] = p[j]; p[j] = t; }
    return p;
  };
  TH.moTa = function (q, tl, hv) {
    if (TH.trong(q, tl)) return 'Bỏ trống';
    if (q.loai === 'nlc') { var v = hv ? hv.indexOf(tl) : tl; return 'ABCD'[v] + '. ' + q.a[tl]; }
    if (q.loai === 'ds') return tl.map(function (x, i) { return 'abcd'[i] + ') ' + (x === true ? 'Đúng' : x === false ? 'Sai' : 'bỏ trống'); }).join('; ');
    return String(tl);
  };
  function phongTo(nut) {
    var d = document.getElementById('phong-to'), n = document.getElementById('phong-to-noi'); if (!d) return;
    n.innerHTML = ''; n.appendChild(nut.firstElementChild.cloneNode(true)); if (d.showModal) d.showModal(); else d.setAttribute('open', '');
  }
  TH.phongTo = phongTo;
  // muc: 0 chưa chấm · 1 chỉ báo đúng/sai cho lựa chọn của em · 2 hiện đáp án
  TH.veCau = function (q, o) {
    var id = 'c' + (++dem), tl = o.tl, khoa = !!o.khoa, muc = o.muc || 0;
    var el = h('div', { class: 'cau', 'data-id': q.id });
    el.appendChild(h('div', { class: 'cau-dau' }, [h('b', { text: o.nhan || 'Câu hỏi' }), h('span', { text: q.loai === 'nlc' ? 'Chọn một đáp án' : q.loai === 'ds' ? 'Đúng/Sai · chọn cho từng ý' : 'Trả lời ngắn · điền số' })]));
    el.appendChild(h('p', { class: 'cau-de', id: id + 'd', text: q.q }));
    (q.hinh || []).forEach(function (f, i) {
      var img = h('img', { src: TH.goc + 'assets/hinh-cau-hoi/' + f, alt: 'Hình ' + (i + 1) + ' kèm câu hỏi ' + q.id + ' (lấy từ tệp nguồn, chưa có mô tả chi tiết)', loading: 'lazy' });
      var nut = h('button', { type: 'button', 'aria-label': 'Phóng to hình kèm câu hỏi', onclick: function () { phongTo(nut); } }, [img]);
      var fig = h('figure', { class: 'cau-hinh' }, [nut, h('figcaption', { text: 'Hình kèm câu hỏi, lấy từ tệp nguồn. Bấm vào hình để phóng to.' })]);
      img.addEventListener('error', function () {
        fig.innerHTML = ''; fig.appendChild(h('span', { class: 'loi-hinh', text: 'Thiếu hình: câu này cần hình nhưng tệp hình không tải được. Em báo thầy mã câu ' + q.id + '.' })); el.dataset.thieuHinh = '1';
      });
      el.appendChild(fig);
    });
    function doi(v) { tl = v; if (o.onDoi) o.onDoi(v); }
    if (q.loai === 'nlc') {
      var hv = o.hv && o.hv.length === q.a.length ? o.hv : q.a.map(function (_, i) { return i; });
      var lc = h('div', { class: 'lc', role: 'radiogroup', 'aria-labelledby': id + 'd' });
      hv.forEach(function (j, v) {
        var inp = h('input', { type: 'radio', name: id, value: j, checked: tl === j, disabled: khoa, onchange: function () { doi(j); } });
        var lb = h('label', {}, [inp, h('b', { text: 'ABCD'[v] + '.' }), h('span', { text: q.a[j] })]);
        if (muc >= 1 && tl === j) lb.className = j === q.d ? 'dung' : 'sai';
        if (muc === 2 && j === q.d) lb.className = 'dung';
        lc.appendChild(lb);
      });
      el.appendChild(lc);
    } else if (q.loai === 'ds') {
      var cur = (tl && tl.slice()) || [null, null, null, null];
      q.y.forEach(function (t, i) {
        var nh = h('div', { class: 'ds-chon', role: 'radiogroup', 'aria-label': 'Ý ' + 'abcd'[i] });
        [true, false].forEach(function (gt) {
          var inp = h('input', { type: 'radio', name: id + '_' + i, checked: cur[i] === gt, disabled: khoa, onchange: function () { cur[i] = gt; doi(cur.slice()); } });
          nh.appendChild(h('label', {}, [inp, gt ? 'Đúng' : 'Sai']));
        });
        var y = h('div', { class: 'ds-y' }, [h('span', { text: 'abcd'[i] + ') ' + t }), nh]);
        if (muc >= 1 && (cur[i] === true || cur[i] === false)) { var ok = cur[i] === q.d[i]; y.classList.add(ok ? 'dung' : 'sai'); nh.appendChild(h('span', { class: 'ds-kq', text: ok ? 'Em chọn đúng' : 'Em chọn chưa đúng' })); }
        if (muc === 2) y.appendChild(h('span', { class: 'nho', text: 'Đáp án: ' + (q.d[i] ? 'Đúng' : 'Sai') + (q.gty && q.gty[i] ? '. ' + q.gty[i] : '') }));
        el.appendChild(y);
      });
    } else {
      var inp = h('input', { type: 'text', inputmode: 'decimal', autocomplete: 'off', 'aria-labelledby': id + 'd', value: tl == null ? '' : tl, disabled: khoa, placeholder: 'Nhập số', oninput: function () { doi(inp.value); } });
      if (muc >= 1 && !TH.trong(q, tl)) inp.className = TH.cham(q, tl);
      var w = h('div', { class: 'tln-o' }, [inp]);
      if (muc === 2) w.appendChild(h('span', { text: 'Đáp án: ' + String(q.d).replace('.', ',') }));
      el.appendChild(w);
    }
    return el;
  };
  // Câu ở chế độ "Học và luyện": kiểm tra ngay, không lộ đáp án trước khi em thử lại.
  TH.cauHoc = function (q, st, o) {
    var box = h('div', { class: 'cau-hoc' });
    function giai(tieu_de, lop) {
      var p = h('div', { class: 'ph ' + lop, role: 'status' }, [h('b', { text: tieu_de })]);
      p.appendChild(h('p', { text: q.gt ? q.gt : 'Tệp nguồn chưa có lời giải cho câu này; phần giải thích chờ thầy bổ sung.' }));
      if (o.urlKt) p.appendChild(h('a', { href: o.urlKt, text: 'Xem lại mục kiến thức của bài' }));
      return p;
    }
    function ve(focus) {
      box.innerHTML = '';
      var muc = st.xong ? 2 : st.sai ? 1 : 0;
      var el = TH.veCau(q, { nhan: o.nhan, hv: o.hv, tl: st.tl, khoa: !!st.xong || !!st.sai, muc: muc, onDoi: function (v) { st.tl = v; if (tb) tb.hidden = true; o.onLuu(); } });
      var nut = h('div', { class: 'cau-nut' }), tb = null;
      if (st.xong === 'dung') el.appendChild(giai('Đúng rồi.', 'dung'));
      else if (st.xong === 'lo') el.appendChild(giai('Đáp án và giải thích', 'trung'));
      else if (st.sai) {
        var p = h('div', { class: 'ph sai', role: 'status' }, [h('b', { text: 'Chưa đúng.' }), h('p', { text: 'Em xem lại kiến thức rồi thử lại. Đáp án chưa hiện để em tự tìm.' })]);
        if (o.urlKt) p.appendChild(h('a', { href: o.urlKt, text: 'Xem lại mục kiến thức của bài' }));
        el.appendChild(p);
        nut.appendChild(h('button', { type: 'button', class: 'nut chinh', text: 'Thử lại', onclick: function () { st.sai = 0; st.tl = null; o.onLuu(); ve(true); } }));
        if ((st.lan || 0) >= 2) nut.appendChild(h('button', { type: 'button', class: 'nut phu', text: 'Xem đáp án', onclick: function () { st.xong = 'lo'; st.sai = 0; o.onLuu(); ve(true); } }));
      } else {
        tb = h('span', { class: 'nho', role: 'status', hidden: true, text: 'Em chưa chọn câu trả lời.' });
        nut.appendChild(h('button', {
          type: 'button', class: 'nut chinh', text: 'Kiểm tra', onclick: function () {
            var kq = TH.cham(q, st.tl);
            if (kq === 'trong') { tb.hidden = false; return; }
            if (!st.dau) { st.dau = kq; st.lcd = st.tl; }
            TH.ghiKq(q, o.bo, st.tl, kq);
            if (kq === 'dung') st.xong = 'dung'; else { st.lan = (st.lan || 0) + 1; st.sai = 1; }
            o.onLuu(); ve(true); if (o.onKq) o.onKq(kq);
          }
        }));
        nut.appendChild(tb);
      }
      el.appendChild(nut);
      el.appendChild(h('p', { class: 'cau-nguon', text: 'Mã câu ' + q.id + ' · ' + (q.nguon || '') + ' · ' + (q.tt || '') }));
      box.appendChild(el);
      if (focus) { var f = box.querySelector('.ph') || box.querySelector('input:not([disabled])'); if (f) { f.setAttribute('tabindex', '-1'); f.focus({ preventScroll: true }); } }
    }
    ve(false);
    return box;
  };
})();
