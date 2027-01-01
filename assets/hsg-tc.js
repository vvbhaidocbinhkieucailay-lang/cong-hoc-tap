// Trình chiếu bài Học sinh giỏi: chữ lớn, toàn màn hình, bàn phím, phóng to hình, hiện dần gợi ý và lời giải.
(function () {
  'use strict';
  var D = window.THAYHAI_HSG_TC, goc = document.getElementById('tc'); if (!D || !goc) return;
  function h(the, tt, con) {
    var el = document.createElement(the), k;
    for (k in (tt || {})) { if (k === 'text') el.textContent = tt[k]; else if (k === 'html') el.innerHTML = tt[k]; else if (k.slice(0, 2) === 'on') el.addEventListener(k.slice(2), tt[k]); else if (tt[k] === true) el.setAttribute(k, ''); else if (tt[k] !== false && tt[k] != null) el.setAttribute(k, tt[k]); }
    (con || []).forEach(function (c) { if (c) el.appendChild(typeof c === 'string' ? document.createTextNode(c) : c); });
    return el;
  }
  var P = new URLSearchParams(location.search), khoa = P.get('tiet') === 'mau' ? 'tiet-mau' : P.get('bai') ? 'bai-' + parseInt(P.get('bai'), 10) : null, bo = khoa && D.bo[khoa];
  var dlg = document.getElementById('phong-to'), dlgNoi = document.getElementById('phong-to-noi');
  if (dlg) dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
  goc.innerHTML = '';
  if (!bo) {
    document.title = 'Trình chiếu · ' + D.ten;
    var ds = h('ul', { class: 'hsg-bai-ds' });
    Object.keys(D.bo).forEach(function (k) {
      var b = D.bo[k], q = k === 'tiet-mau' ? 'tiet=mau' : 'bai=' + k.slice(4);
      ds.appendChild(h('li', {}, [h('a', { class: 'the-hl', href: '?' + q }, [h('span', {}, [h('b', { text: b.ten }), h('small', { text: b.trang.length + ' trang chiếu' })])])]));
    });
    goc.appendChild(h('div', { class: 'tc-chon' }, [h('h1', { text: 'Trình chiếu · ' + D.ten }), h('p', { text: khoa ? 'Bài này chưa có bản trình chiếu. Em chọn một bài đã có:' : 'Chọn bài để trình chiếu. Phím → hoặc phím cách để hiện bước tiếp theo, ← để lùi, F để mở toàn màn hình.' }), ds,
      h('p', { class: 'nho', text: 'Học liệu chờ giáo viên duyệt.' }), h('p', {}, [h('a', { class: 'nut phu', href: '../', text: 'Về chuyên đề' })])]));
    return;
  }
  var N = bo.trang.length, i = Math.min(N - 1, Math.max(0, (parseInt(location.hash.slice(1), 10) || 1) - 1)), an = [];
  var dem = h('span', { class: 'tc-dem', 'aria-live': 'polite' }), trang = h('section', { class: 'tc-trang', tabindex: '-1', 'aria-live': 'polite' });
  var nTruoc = h('button', { type: 'button', text: '← Trước', onclick: lui }), nTiep = h('button', { type: 'button', class: 'chinh', onclick: tien });
  var nMan = h('button', { type: 'button', text: 'Toàn màn hình', onclick: toanMan });
  goc.appendChild(h('header', { class: 'tc-dau' }, [h('span', { class: 'tc-ten', text: bo.ten }), dem, nMan, h('a', { href: '../' + bo.ve, text: 'Thoát' })]));
  goc.appendChild(trang);
  goc.appendChild(h('footer', { class: 'tc-chan' }, [nTruoc, nTiep, h('span', { text: '→ hoặc phím cách: tiếp · ←: lùi · F: toàn màn hình · bấm vào hình để phóng to' })]));
  function nhan() {
    nTruoc.disabled = i === 0;
    if (an.length) { nTiep.textContent = an[0].getAttribute('data-nut') || 'Hiện tiếp'; nTiep.disabled = false; }
    else { nTiep.textContent = i < N - 1 ? 'Trang sau →' : 'Hết bài'; nTiep.disabled = i >= N - 1; }
    dem.textContent = (i + 1) + '/' + N;
  }
  // Mỗi lần sang trang, mọi gợi ý và lời giải đều ẩn lại.
  function ve() {
    trang.innerHTML = bo.trang[i].html; trang.scrollTop = 0;
    an = [].slice.call(trang.querySelectorAll('.tc-buoc')); an.forEach(function (b) { b.hidden = true; });
    document.title = (i + 1) + '/' + N + ' · ' + bo.trang[i].td + ' · ' + bo.ten;
    try { history.replaceState(null, '', location.pathname + location.search + '#' + (i + 1)); } catch (e) {}
    nhan();
  }
  function tien() {
    if (an.length) { var b = an.shift(); b.hidden = false; if (b.scrollIntoView) b.scrollIntoView({ block: 'nearest' }); nhan(); return; }
    if (i < N - 1) { i++; ve(); }
  }
  function lui() { if (i > 0) { i--; ve(); } }
  function toanMan() {
    var d = document, el = d.documentElement;
    if (d.fullscreenElement || d.webkitFullscreenElement) { (d.exitFullscreen || d.webkitExitFullscreen).call(d); return; }
    var f = el.requestFullscreen || el.webkitRequestFullscreen;
    if (f) { var p = f.call(el); if (p && p.catch) p.catch(function () { nMan.textContent = 'Thiết bị không cho mở toàn màn hình'; }); }
    else nMan.textContent = 'Thiết bị không hỗ trợ toàn màn hình';
  }
  function capMan() { nMan.textContent = (document.fullscreenElement || document.webkitFullscreenElement) ? 'Thoát toàn màn hình' : 'Toàn màn hình'; }
  document.addEventListener('fullscreenchange', capMan); document.addEventListener('webkitfullscreenchange', capMan);
  trang.addEventListener('click', function (e) {
    var z = e.target.closest ? e.target.closest('.hsg-zoom') : null; if (!z || !dlg) return;
    dlgNoi.innerHTML = ''; dlgNoi.appendChild(z.firstElementChild.cloneNode(true)); if (dlg.showModal) dlg.showModal(); else dlg.setAttribute('open', '');
  });
  document.addEventListener('keydown', function (e) {
    if (e.ctrlKey || e.metaKey || e.altKey || (dlg && dlg.open)) return;
    var k = e.key, t = e.target && e.target.tagName;
    if (k === 'ArrowRight' || k === 'PageDown' || ((k === ' ' || k === 'Spacebar') && t !== 'A')) { e.preventDefault(); tien(); }
    else if (k === 'ArrowLeft' || k === 'PageUp') { e.preventDefault(); lui(); }
    else if (k === 'Home') { e.preventDefault(); i = 0; ve(); }
    else if (k === 'End') { e.preventDefault(); i = N - 1; ve(); }
    else if (k === 'f' || k === 'F') { e.preventDefault(); toanMan(); }
  });
  ve();
})();
