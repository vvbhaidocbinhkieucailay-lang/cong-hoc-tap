// Phần dùng chung: lưu tiến độ trên trình duyệt, đầu trang, tìm kiếm, chọn học kì, trang chủ, trang lớp.
(function () {
  'use strict';
  var TH = window.TH = {}, ML = window.THAYHAI_ML || { ch: { hk: 1, pb: 1 }, bai: [], th: [], mon: {} };
  var KHOA = 'thayhai.v2', goc = document.documentElement.getAttribute('data-goc') || '';
  TH.goc = goc; TH.ML = ML; TH.bo = {};
  window.THAYHAI_NAP = function (d) { TH.bo[d.bo] = d; };
  // ----- Lưu trữ -----
  var S = null, luuDuoc = true;
  function moi() { return { bai: {}, kq: {}, on: {}, luot: {}, dau: {} }; }
  try {
    var thu = '__th_thu'; localStorage.setItem(thu, '1'); localStorage.removeItem(thu);
    S = JSON.parse(localStorage.getItem(KHOA) || 'null');
  } catch (e) {
    // Trình duyệt chặn lưu: giữ tạm trong tên cửa sổ để còn dùng được khi chuyển trang, mất khi đóng thẻ.
    luuDuoc = false;
    try { if (String(window.name).indexOf(KHOA + ':') === 0) S = JSON.parse(window.name.slice(KHOA.length + 1)); } catch (e2) { S = null; }
  }
  if (!S || typeof S !== 'object') S = moi();
  ['bai', 'kq', 'on', 'luot', 'dau'].forEach(function (k) { if (!S[k] || typeof S[k] !== 'object') S[k] = {}; });
  TH.S = S; TH.luuDuoc = function () { return luuDuoc; };
  TH.luu = function () {
    if (!luuDuoc) { try { window.name = KHOA + ':' + JSON.stringify(S); } catch (e0) {} return; }
    try { localStorage.setItem(KHOA, JSON.stringify(S)); } catch (e) { luuDuoc = false; baoLuu(); }
  };
  function baoLuu() { var c = document.getElementById('cb-luu'); if (c && !luuDuoc) c.hidden = false; }
  TH.xoa = function () { try { if (String(window.name).indexOf(KHOA + ':') === 0) window.name = ''; } catch (e0) {} try { localStorage.removeItem(KHOA); } catch (e) {} };
  TH.kd = function (s) {
    return String(s).toLowerCase().replace(/đ/g, 'd').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9 ]/g, ' ').replace(/\s+/g, ' ').trim();
  };
  TH.tenHk = function (hk) { return hk === 1 ? 'Học kì I' : hk === 2 ? 'Học kì II' : 'Cả năm'; };
  TH.tham = function (k) { return new URLSearchParams(location.search).get(k); };
  TH.baiTheoK = function (k) { for (var i = 0; i < ML.bai.length; i++) if (ML.bai[i].k === k) return ML.bai[i]; return null; };
  TH.baiTheoBo = function (bo) { for (var i = 0; i < ML.bai.length; i++) if (ML.bai[i].bo === bo) return ML.bai[i]; return null; };
  TH.h = function (the, tt, con) {
    var el = document.createElement(the), k;
    for (k in (tt || {})) {
      if (k === 'text') el.textContent = tt[k]; else if (k === 'html') el.innerHTML = tt[k];
      else if (k.slice(0, 2) === 'on') el.addEventListener(k.slice(2), tt[k]);
      else if (tt[k] === true) el.setAttribute(k, ''); else if (tt[k] !== false && tt[k] != null) el.setAttribute(k, tt[k]);
    }
    (con || []).forEach(function (c) { if (c) el.appendChild(typeof c === 'string' ? document.createTextNode(c) : c); });
    return el;
  };
  // Ghi kết quả một câu: giữ nguyên lần đầu, cập nhật danh sách cần ôn.
  TH.ghiKq = function (q, bo, tl, kq) {
    var r = S.kq[q.id];
    if (!r || r.pb !== ML.ch.pb) r = S.kq[q.id] = { d: kq === 'dung' ? 1 : 0, tr: kq === 'trong' ? 1 : 0, lc: tl, t: Date.now(), pb: ML.ch.pb, bo: bo, n: 0 };
    r.n++; r.g = kq === 'dung' ? 1 : 0;
    if (kq === 'dung') delete S.on[q.id]; else S.on[q.id] = bo;
    TH.luu();
  };
  // ----- Học kì -----
  TH.hk = function () {
    var u = parseInt(TH.tham('hk'), 10);
    if (u === 1 || u === 2) { if (S.hk !== u) { S.hk = u; TH.luu(); } return u; }
    return S.hk === 1 || S.hk === 2 ? S.hk : (ML.ch.hk || 1);
  };
  function apHk(hk) {
    document.querySelectorAll('.hk button').forEach(function (b) { b.setAttribute('aria-pressed', String(+b.dataset.hk === hk)); });
    document.querySelectorAll('[data-khi-hk]').forEach(function (el) { el.hidden = +el.dataset.khiHk !== hk; });
    document.dispatchEvent(new CustomEvent('th-hk', { detail: hk }));
  }
  var hkNay;
  function khoiHk() {
    if (!document.querySelector('.hk')) return;
    hkNay = TH.hk(); apHk(hkNay);
    document.querySelectorAll('.hk button').forEach(function (b) {
      b.addEventListener('click', function () {
        hkNay = +b.dataset.hk; S.hk = hkNay; TH.luu();
        if (TH.tham('hk')) { var u = new URL(location.href); u.searchParams.set('hk', hkNay); history.replaceState(null, '', u); }
        apHk(hkNay);
      });
    });
  }
  TH.hkNay = function () { return hkNay || TH.hk(); };
  // ----- Đầu trang -----
  function khoiDau() {
    var kp = document.querySelector('.kp-nut'), menu = document.getElementById('kp-menu');
    function dongKp() { if (menu && !menu.hidden) { menu.hidden = true; kp.setAttribute('aria-expanded', 'false'); } }
    if (kp) {
      kp.addEventListener('click', function (e) { e.stopPropagation(); var mo = menu.hidden; menu.hidden = !mo; kp.setAttribute('aria-expanded', String(mo)); });
      document.addEventListener('click', function (e) { if (!menu.contains(e.target)) dongKp(); });
    }
    var nd = document.getElementById('nut-dm'), dm = document.getElementById('dm');
    function dongDm() { if (dm && !dm.hidden) { dm.hidden = true; nd.setAttribute('aria-expanded', 'false'); } }
    if (nd) nd.addEventListener('click', function () { var mo = dm.hidden; dm.hidden = !mo; nd.setAttribute('aria-expanded', String(mo)); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { if (menu && !menu.hidden) { dongKp(); kp.focus(); } if (dm && !dm.hidden) { dongDm(); nd.focus(); } } });
    // Tìm kiếm
    var dlg = document.getElementById('tim'), o = document.getElementById('tim-o'), kq = document.getElementById('tim-kq'), goi = document.getElementById('tim-goi');
    if (!dlg) return;
    var chiMuc = null;
    function lapChiMuc() {
      chiMuc = ML.bai.map(function (b) { return { b: b, t: 'bai ' + b.so + ' ' + TH.kd(b.ten) + ' ' + b.tk }; });
      // Bài học sinh giỏi: chỉ thêm vào tìm kiếm, không nằm trong danh sách bài và câu luyện phổ thông.
      (ML.hsg || []).forEach(function (x) { chiMuc.push({ b: { so: x.so, ten: x.ten, lop: 'hsg', hk: 0, url: x.url, ch: x.ch, hsg: 1 }, t: 'bai ' + x.so + ' ' + TH.kd(x.ten) + ' ' + x.tk }); });
    }
    function tim() {
      var q = TH.kd(o.value); kq.innerHTML = '';
      if (!q) { goi.hidden = false; goi.textContent = 'Gõ có dấu hoặc không dấu, ví dụ: “bai 10”, “quang hop”, “enzyme”.'; return; }
      if (!chiMuc) lapChiMuc();
      var m = q.match(/^(?:bai )?(\d+)$/), ds;
      if (m) ds = chiMuc.filter(function (x) { return x.b.so === +m[1]; });
      else { var tu = q.split(' '); ds = chiMuc.filter(function (x) { return tu.every(function (t) { return x.t.indexOf(t) >= 0; }); }); }
      ds.sort(function (a, b) {
        var ta = TH.kd(a.b.ten).indexOf(q) >= 0 ? 0 : 1, tb = TH.kd(b.b.ten).indexOf(q) >= 0 ? 0 : 1;
        return ta - tb || String(a.b.lop).localeCompare(String(b.b.lop)) || a.b.hk - b.b.hk || a.b.so - b.b.so;
      });
      goi.hidden = false; goi.textContent = ds.length ? 'Tìm thấy ' + ds.length + ' bài.' : 'Không tìm thấy bài phù hợp. Em thử từ khoá ngắn hơn hoặc gõ số bài.';
      ds.slice(0, 40).forEach(function (x) {
        var b = x.b;
        kq.appendChild(TH.h('li', {}, [TH.h('a', { href: goc + b.url }, [TH.h('b', { text: 'Bài ' + b.so + '. ' + b.ten }), TH.h('small', { text: b.hsg ? b.ch : (ML.mon[b.lop] || '') + ' · ' + TH.tenHk(b.hk) + ' · ' + b.ch })])]));
      });
    }
    document.querySelectorAll('[data-mo-tim]').forEach(function (b) {
      b.addEventListener('click', function () { dongDm(); if (dlg.showModal) dlg.showModal(); else dlg.setAttribute('open', ''); o.value = ''; tim(); o.focus(); });
    });
    o.addEventListener('input', tim);
    dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener('keydown', function (e) { if (e.key === 'Escape') { e.preventDefault(); if (dlg.close) dlg.close(); else dlg.removeAttribute('open'); } });
  }
  // ----- Chân trang -----
  function khoiChan() {
    var x = document.getElementById('xoa-du-lieu');
    if (x) x.addEventListener('click', function () {
      if (confirm('Xoá toàn bộ tiến độ học và kết quả luyện tập lưu trên máy này? Việc này không hoàn tác được.')) { TH.xoa(); location.reload(); }
    });
  }
  // ----- Trang chủ -----
  function khoiChu() {
    var dh = document.getElementById('dang-hoc'); if (!dh) return;
    var c = S.cuoi, b, a = document.getElementById('dh-nut'), ten = document.getElementById('dh-ten'), nhan = document.getElementById('dh-nhan');
    function dat(t, phu, chu, href, nh) {
      ten.textContent = t; ten.appendChild(TH.h('small', { text: phu })); nhan.textContent = nh;
      a.firstChild.nodeValue = chu + ' '; a.href = goc + href; dh.hidden = false;
    }
    if (c && c.loai === 'bai' && (b = TH.baiTheoK(c.k))) {
      dat('Bài ' + b.so + '. ' + b.ten, ML.mon[b.lop] + (b.hk ? ' · ' + TH.tenHk(b.hk) : ''), 'Học tiếp', b.url + (c.muc ? '#' + c.muc : ''), 'Bài đang học');
    } else if (c && c.loai === 'luot' && S.luot[c.key] && /^luyen-tap\/\?/.test(c.url || '')) {
      var nop = S.luot[c.key].nop;
      dat(c.ten || 'Bộ luyện tập', nop ? 'Đã nộp' : 'Đang làm dở · câu ' + ((S.luot[c.key].vt || 0) + 1), nop ? 'Xem kết quả' : 'Làm tiếp', c.url, nop ? 'Bài đã nộp' : 'Bài đang làm');
    }
    var n = Object.keys(S.on).length, ds = document.getElementById('dem-sai');
    if (n && ds) { ds.textContent = n; ds.hidden = false; ds.setAttribute('aria-label', n + ' câu cần ôn'); }
    var hoi = document.getElementById('hoi-lop'), cho = null;
    function di(loai, lop) {
      var hk = TH.hkNay();
      location.href = goc + (loai === 'thi' ? 'thi/?lop=' + lop + '&hk=' + hk : 'luyen-tap/?bo=thu-thach&lop=' + lop + '&hk=' + hk);
    }
    document.querySelectorAll('[data-can-lop]').forEach(function (el) {
      el.addEventListener('click', function (e) {
        e.preventDefault(); var loai = el.dataset.canLop;
        if (S.lop === '10' || S.lop === '11' || S.lop === '12') return di(loai, S.lop);
        cho = loai; hoi.hidden = false; hoi.querySelector('b').textContent = (loai === 'thi' ? 'Luyện đề' : 'Thử thách hôm nay') + ': em học lớp nào?'; hoi.querySelector('button').focus();
      });
    });
    hoi.querySelectorAll('button').forEach(function (b2) { b2.addEventListener('click', function () { S.lop = b2.dataset.lop; TH.luu(); di(cho, S.lop); }); });
  }
  // ----- Trang lớp, khu -----
  function khoiMuc() {
    var main = document.querySelector('main[data-trang=muc]'); if (!main) return;
    var ma = main.dataset.ma;
    if (ma === '10' || ma === '11' || ma === '12') { if (S.lop !== ma) { S.lop = ma; TH.luu(); } }
    var li = [].slice.call(document.querySelectorAll('li[data-bai]'));
    li.forEach(function (el) {
      var r = S.bai[el.dataset.bai], t = el.querySelector('[data-tt]');
      el.dataset.tt = r ? (r.xong ? 'xong' : 'dang') : 'chua';
      if (r && t) { t.hidden = false; t.className = 'tt ' + el.dataset.tt; t.textContent = r.xong ? 'Hoàn thành' : 'Đang học'; }
    });
    var loc = { loai: '', tt: '', tim: '' }, o = document.getElementById('loc-tim'), trong = document.getElementById('loc-trong');
    function ap() {
      var con = 0, hk = TH.hkNay();
      li.forEach(function (el) {
        var ok = (!loc.loai || el.dataset.loai === loc.loai) && (!loc.tt || el.dataset.tt === loc.tt) && (!loc.tim || loc.tim.split(' ').every(function (t) { return el.dataset.tim.indexOf(t) >= 0; }));
        el.hidden = !ok; var s = el.closest('[data-khi-hk]'); if (ok && (!s || +s.dataset.khiHk === hk)) con++;
      });
      document.querySelectorAll('.bai-ds').forEach(function (u) {
        var co = [].some.call(u.querySelectorAll('li[data-bai]'), function (x) { return !x.hidden; });
        u.hidden = !co; if (u.previousElementSibling && u.previousElementSibling.classList.contains('chuong')) u.previousElementSibling.hidden = !co;
      });
      if (trong) trong.hidden = con > 0 || !li.some(function (el) { var s = el.closest('[data-khi-hk]'); return !s || +s.dataset.khiHk === hk; });
    }
    document.querySelectorAll('.loc-nhom button[data-loai],.loc-nhom button[data-tt]').forEach(function (b) {
      b.addEventListener('click', function () {
        var k = b.dataset.loai != null ? 'loai' : 'tt'; loc[k] = b.dataset[k];
        b.parentNode.querySelectorAll('button').forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); }); ap();
      });
    });
    if (o) o.addEventListener('input', function () { loc.tim = TH.kd(o.value); ap(); });
    // Nhớ bộ lọc trong phiên làm việc
    var kl = 'th.loc:' + location.pathname;
    try {
      var cu = JSON.parse(sessionStorage.getItem(kl) || 'null');
      if (cu) { loc.loai = cu.loai || ''; loc.tt = cu.tt || ''; document.querySelectorAll('.loc-nhom button[data-loai]').forEach(function (x) { x.setAttribute('aria-pressed', String(x.dataset.loai === loc.loai)); }); document.querySelectorAll('.loc-nhom button[data-tt]').forEach(function (x) { x.setAttribute('aria-pressed', String(x.dataset.tt === loc.tt)); }); }
      window.addEventListener('pagehide', function () { sessionStorage.setItem(kl, JSON.stringify({ loai: loc.loai, tt: loc.tt })); });
    } catch (e) {}
    document.addEventListener('th-hk', ap);
    // Luyện thi: lọc theo lớp
    var de = document.getElementById('ds-de');
    if (de) {
      var lop = TH.tham('lop') || '';
      var apDe = function () {
        var hk = TH.hkNay(), con = 0;
        de.querySelectorAll('li').forEach(function (el) { var ok = (!lop || el.dataset.lop === lop) && +el.dataset.khiHk === hk; el.hidden = !ok; if (ok) con++; });
        document.getElementById('de-trong').hidden = con > 0;
        document.querySelectorAll('.loc-nhom button[data-lop]').forEach(function (x) { x.setAttribute('aria-pressed', String(x.dataset.lop === lop)); });
      };
      document.querySelectorAll('.loc-nhom button[data-lop]').forEach(function (b) { b.addEventListener('click', function () { lop = b.dataset.lop; apDe(); }); });
      document.addEventListener('th-hk', apDe); apDe();
    }
    ap();
    // Nhớ vị trí cuộn khi quay lại
    var kv = 'th.cuon:' + location.pathname;
    try {
      var y = +sessionStorage.getItem(kv); if (y) setTimeout(function () { window.scrollTo(0, y); }, 0);
      window.addEventListener('pagehide', function () { sessionStorage.setItem(kv, String(window.scrollY)); });
    } catch (e) {}
  }
  function khoi() { baoLuu(); khoiDau(); khoiHk(); khoiChan(); khoiChu(); khoiMuc(); document.dispatchEvent(new Event('th-san')); }
  if (document.readyState === 'complete') khoi(); else document.addEventListener('DOMContentLoaded', khoi);
})();
