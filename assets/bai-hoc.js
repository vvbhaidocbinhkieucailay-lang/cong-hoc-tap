// Trang bài học: tiến độ thật, mục lục, luyện tập nhanh, vận dụng, tự đánh giá.
document.addEventListener('th-san', function () {
  'use strict';
  var TH = window.TH, S = TH.S, h = TH.h, main = document.querySelector('main[data-trang=bai]'); if (!main) return;
  var k = main.dataset.k, maBo = main.dataset.bo, bai = TH.baiTheoK(k), bo = TH.bo[maBo];
  var r = S.bai[k] || (S.bai[k] = { t: Date.now(), xem: [] }); if (!r.xem) r.xem = [];
  if (bai && (bai.lop === '10' || bai.lop === '11' || bai.lop === '12')) S.lop = bai.lop;
  S.cuoi = { loai: 'bai', k: k, muc: r.muc || '' }; TH.luu();
  // Quay lại đúng học kì của bài khi về danh sách
  // Trạng thái bài
  var chip = document.getElementById('tt-bai'), nx = document.getElementById('nut-xong');
  function veTt() {
    chip.hidden = false; chip.textContent = r.xong ? 'Hoàn thành' : 'Đang học';
    nx.setAttribute('aria-pressed', String(!!r.xong)); nx.textContent = r.xong ? 'Đã học xong · bấm để bỏ xác nhận' : 'Em đã học xong bài này';
  }
  nx.addEventListener('click', function () { r.xong = !r.xong; TH.luu(); veTt(); }); veTt();
  // Mục lục và tiến độ đọc
  var ml = document.querySelector('.muc-luc'), mn = ml.querySelector('.ml-nut'), lk = [].slice.call(ml.querySelectorAll('.ml-ds a')), td = document.getElementById('ml-td'), tdc = document.getElementById('ml-td-chu');
  var muc = lk.map(function (a) { return document.getElementById(a.getAttribute('href').slice(1)); });
  mn.addEventListener('click', function () { var mo = !ml.classList.contains('mo'); ml.classList.toggle('mo', mo); mn.setAttribute('aria-expanded', String(mo)); });
  lk.forEach(function (a) { a.addEventListener('click', function () { ml.classList.remove('mo'); mn.setAttribute('aria-expanded', 'false'); }); });
  function veTd() {
    var n = muc.filter(function (m) { return r.xem.indexOf(m.id) >= 0; }).length;
    td.style.width = (n / muc.length * 100) + '%'; tdc.textContent = 'Đã xem ' + n + '/' + muc.length + ' mục';
    mn.firstChild.nodeValue = 'Trong bài này · đã xem ' + n + '/' + muc.length + ' ';
  }
  var cho = null;
  function capNhat() {
    cho = null; var moc = window.innerHeight * 0.45, hien = muc[0], doi = false;
    muc.forEach(function (m) { var b = m.getBoundingClientRect(); if (b.top < moc) hien = m; if (b.top < window.innerHeight * 0.8 && b.bottom > 80 && r.xem.indexOf(m.id) < 0) { r.xem.push(m.id); doi = true; } });
    lk.forEach(function (a) { var on = a.getAttribute('href') === '#' + hien.id; a.classList.toggle('hien', on); if (on) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
    if (r.muc !== hien.id) { r.muc = hien.id; S.cuoi = { loai: 'bai', k: k, muc: hien.id }; doi = true; }
    if (doi) { TH.luu(); veTd(); }
  }
  window.addEventListener('scroll', function () { if (!cho) cho = setTimeout(capNhat, 150); }, { passive: true });
  capNhat(); veTd();
  // Trở về làm lại câu hỏi
  var ve = TH.tham('ve');
  if (ve && /^luyen-tap\/\?[a-z0-9=&-]*$/i.test(ve)) { var vl = document.getElementById('ve-lam'); vl.hidden = false; vl.querySelector('a').href = TH.goc + ve; }
  // Phóng to sơ đồ
  document.querySelectorAll('.so-do .phong').forEach(function (b) { b.addEventListener('click', function () { TH.phongTo(b); }); });
  // Vận dụng: gợi ý mở sau
  var vn = document.getElementById('vd-nut');
  if (vn) vn.addEventListener('click', function () { var g = document.getElementById('vd-goi-y'); g.hidden = false; vn.setAttribute('aria-expanded', 'true'); vn.disabled = true; g.setAttribute('tabindex', '-1'); g.focus({ preventScroll: true }); });
  // Luyện tập nhanh
  var khu = document.getElementById('luyen'), kq = document.getElementById('tdg-kq'), nutSai = document.getElementById('tdg-sai');
  function veTdg() {
    if (!bo) return;
    var L = S.luot['nhanh:' + maBo], ds = bo.nhanh, lam = 0, dung = 0;
    if (L) ds.forEach(function (id) { var c = L.c[id]; if (c && c.dau) { lam++; if (c.dau === 'dung') dung++; } });
    kq.textContent = lam ? 'Luyện tập của bài: em đã kiểm tra ' + lam + '/' + ds.length + ' câu, đúng ngay lần đầu ' + dung + ' câu.' + (lam === ds.length && dung === ds.length ? ' Em có thể sang bài tiếp theo.' : dung < lam ? ' Em nên xem lại kiến thức và ôn các câu sai.' : '') : 'Em chưa làm phần Luyện tập của bài này.';
    var sai = bo.cau.filter(function (q) { return S.on[q.id]; }).length;
    nutSai.hidden = !sai; if (sai) nutSai.textContent = 'Ôn câu sai của bài này · ' + sai + ' câu';
  }
  if (khu && bo) {
    var key = 'nhanh:' + maBo, L = S.luot[key];
    var ids = bo.nhanh.slice();
    if (!L || L.pb !== bo.pb || L.tt.join() !== ids.join()) { L = S.luot[key] = { pb: bo.pb, tt: ids, hv: {}, c: {} }; }
    khu.innerHTML = '';
    ids.forEach(function (id, i) {
      var q = TH.timCau(maBo, id); if (!q) return;
      if (!L.hv[id]) L.hv[id] = TH.hoanVi(q);
      var st = L.c[id] || (L.c[id] = {});
      khu.appendChild(TH.cauHoc(q, st, { nhan: 'Câu ' + (i + 1) + '/' + ids.length, hv: L.hv[id], bo: maBo, urlKt: '#kham-pha', onLuu: function () { TH.luu(); }, onKq: veTdg }));
    });
    var lai = h('button', { type: 'button', class: 'nut phu', text: 'Làm lại phần luyện tập', onclick: function () { delete S.luot[key]; TH.luu(); location.hash = '#luyen-tap'; location.reload(); } });
    khu.appendChild(h('p', {}, [lai]));
    TH.luu();
  }
  veTdg();
  if (location.hash) { var dich = document.getElementById(location.hash.slice(1)); if (dich) setTimeout(function () { dich.scrollIntoView(); }, 60); }
});
