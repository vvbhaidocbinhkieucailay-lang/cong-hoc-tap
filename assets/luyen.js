// Phòng luyện: luyện theo bài, ôn tập tổng hợp, ôn câu sai, thử thách hôm nay.
document.addEventListener('th-san', function () {
  'use strict';
  var TH = window.TH, S = TH.S, ML = TH.ML, h = TH.h, pl = document.getElementById('pl'); if (!pl) return;
  var ten = document.getElementById('pl-ten'), phu = document.getElementById('pl-phu');
  var ma = TH.tham('bo'), tu = TH.tham('tu');
  function thong(tieu, chu, nut) {
    pl.innerHTML = ''; var d = h('div', { class: 'trong' }, [h('b', { text: tieu }), chu]);
    pl.appendChild(d); if (nut) pl.appendChild(h('p', { class: 'tdg-nut' }, nut));
  }
  function lk(chu, href, lop) { return h('a', { class: 'nut ' + (lop || 'phu'), href: TH.goc + href, text: chu }); }
  function ngayVN() { return new Date(Date.now() + 7 * 3600e3).toISOString().slice(0, 10); }
  function rng(hat) { var x = 0, i; for (i = 0; i < hat.length; i++) x = (x * 31 + hat.charCodeAt(i)) >>> 0; return function () { x = (x * 1664525 + 1013904223) >>> 0; return x / 4294967296; }; }
  // ----- Danh sách bộ -----
  function sanh() {
    ten.textContent = 'Phòng luyện'; phu.textContent = 'Chọn một bộ để luyện. Kết quả chỉ lưu trên máy này.';
    var lop = (S.lop === '11' || S.lop === '12') ? S.lop : '10', hk = TH.hk();
    function ve() {
      pl.innerHTML = '';
      var chon = h('div', { class: 'loc' }, [h('div', { class: 'loc-nhom', role: 'group', 'aria-label': 'Chọn lớp' }, ['10', '11', '12'].map(function (l) { return h('button', { type: 'button', 'aria-pressed': String(l === lop), text: 'Sinh học ' + l, onclick: function () { lop = l; S.lop = l; TH.luu(); ve(); } }); })),
        h('div', { class: 'loc-nhom', role: 'group', 'aria-label': 'Chọn học kì' }, [1, 2].map(function (k) { return h('button', { type: 'button', 'aria-pressed': String(k === hk), text: TH.tenHk(k), onclick: function () { hk = k; S.hk = k; TH.luu(); ve(); } }); }))]);
      pl.appendChild(chon);
      var ul = h('ul', { class: 'chon-bo' });
      ul.appendChild(h('li', {}, [h('a', { class: 'the-hl', href: '?bo=cau-sai' }, [h('span', {}, [h('b', { text: 'Ôn câu sai' }), h('small', { text: Object.keys(S.on).length + ' câu đang cần ôn trên máy này' })])])]));
      ul.appendChild(h('li', {}, [h('a', { class: 'the-hl', href: '?bo=thu-thach&lop=' + lop + '&hk=' + hk }, [h('span', {}, [h('b', { text: 'Thử thách hôm nay' }), h('small', { text: 'Tối đa 5 câu, cố định trong ngày cho ' + ML.mon[lop] + ' · ' + TH.tenHk(hk) })])])]));
      ML.th.filter(function (t) { return t.lop === lop && t.hk === hk && t.n; }).forEach(function (t) {
        ul.appendChild(h('li', {}, [h('a', { class: 'the-hl', href: '?bo=' + t.bo }, [h('span', {}, [h('b', { text: t.ten }), h('small', { text: t.n + ' câu' })])])]));
      });
      ML.bai.filter(function (b) { return b.lop === lop && b.hk === hk && b.ids.length; }).forEach(function (b) {
        ul.appendChild(h('li', {}, [h('a', { class: 'the-hl', href: '?bo=' + b.bo }, [h('span', {}, [h('b', { text: 'Bài ' + b.so + '. ' + b.ten }), h('small', { text: 'Ôn theo bài · ' + b.ids.length + ' câu' })])])]));
      });
      pl.appendChild(ul);
    }
    ve();
  }
  // ----- Dựng danh sách câu -----
  function napNhieu(ds) { var bo = {}; ds.forEach(function (x) { bo[x[0]] = 1; }); return Promise.all(Object.keys(bo).map(TH.napBo)).then(function () { return ds.map(function (x) { return { bo: x[0], q: TH.timCau(x[0], x[1]) }; }).filter(function (x) { return x.q; }); }); }
  function mo() {
    if (!ma) return sanh();
    if (ma === 'cau-sai') {
      var ds = Object.keys(S.on).map(function (id) { return [S.on[id], id]; });
      if (tu && !TH.bo[tu]) return TH.napBo(tu).then(mo, function () { tu = ''; mo(); });
      if (tu) { var trongBo = {}; (TH.bo[tu].tham_chieu || TH.bo[tu].cau.map(function (q) { return [tu, q.id]; })).forEach(function (x) { trongBo[x[1]] = 1; }); ds = ds.filter(function (x) { return trongBo[x[1]]; }); }
      if (!ds.length) { ten.textContent = 'Ôn câu sai'; return thong('Chưa có câu nào cần ôn', document.createTextNode(tu ? 'Bộ này không còn câu sai. ' : 'Khi em làm sai hoặc bỏ trống một câu, câu đó sẽ vào đây để ôn lại. Em hãy luyện một bài trước.'), [lk('Chọn bài để luyện', 'luyen-tap/', 'chinh'), lk('Về trang chủ', '')]); }
      return napNhieu(ds).then(function (c) { chay({ key: null, ten: 'Ôn câu sai', phu: 'Làm lại các câu em đã sai hoặc bỏ trống. Làm đúng thì câu rời danh sách; điểm lần đầu vẫn giữ nguyên.', che: 'hoc', cau: c, loai: 'cau-sai' }); });
    }
    if (ma === 'thu-thach') {
      var lop = TH.tham('lop') || S.lop, hk = parseInt(TH.tham('hk'), 10) || TH.hk();
      ten.textContent = 'Thử thách hôm nay';
      if (lop !== '10' && lop !== '11' && lop !== '12') return thong('Em học lớp nào?', document.createTextNode('Chọn lớp để nhận 5 câu của hôm nay.'), [lk('Sinh học 10', 'luyen-tap/?bo=thu-thach&lop=10&hk=' + hk, 'chinh'), lk('Sinh học 11', 'luyen-tap/?bo=thu-thach&lop=11&hk=' + hk, 'chinh'), lk('Sinh học 12', 'luyen-tap/?bo=thu-thach&lop=12&hk=' + hk, 'chinh')]);
      S.lop = lop; TH.luu();
      var kho = []; ML.bai.forEach(function (b) { if (b.lop === lop && b.hk === hk) b.ids.forEach(function (id) { kho.push([b.bo, id]); }); });
      if (!kho.length) return thong('Chưa có câu cho thử thách', document.createTextNode(ML.mon[lop] + ' · ' + TH.tenHk(hk) + ' chưa có câu hỏi ' + (ML.ch.thu_nghiem ? '' : 'đã được thầy duyệt ') + 'để làm thử thách. Em thử đổi học kì hoặc luyện theo bài.'), [lk(TH.tenHk(hk === 1 ? 2 : 1), 'luyen-tap/?bo=thu-thach&lop=' + lop + '&hk=' + (hk === 1 ? 2 : 1), 'chinh'), lk('Chọn bài để luyện', 'luyen-tap/')]);
      var ngay = ngayVN(), r = rng(ngay + ':' + lop + ':' + hk), i, j, t, chon = [], daBo = {};
      for (i = kho.length - 1; i > 0; i--) { j = Math.floor(r() * (i + 1)); t = kho[i]; kho[i] = kho[j]; kho[j] = t; }
      kho.forEach(function (x) { if (chon.length < 5 && !daBo[x[0]]) { daBo[x[0]] = 1; chon.push(x); } });
      kho.forEach(function (x) { if (chon.length < 5 && chon.indexOf(x) < 0) chon.push(x); });
      return napNhieu(chon).then(function (c) {
        chay({ key: 'thu-thach:' + lop + ':' + hk + ':' + ngay, url: 'luyen-tap/?bo=thu-thach&lop=' + lop + '&hk=' + hk, ten: 'Thử thách hôm nay', phu: ML.mon[lop] + ' · ' + TH.tenHk(hk) + ' · ngày ' + ngay.split('-').reverse().join('/') + (ML.ch.thu_nghiem ? ' · bản thử nghiệm, câu đang chờ thầy duyệt' : ''), che: 'hoc', cau: c, loai: 'thu-thach' });
      });
    }
    return TH.napBo(ma).then(function (bo) {
      var ds = bo.tham_chieu || bo.cau.map(function (q) { return [bo.bo, q.id]; });
      return napNhieu(ds).then(function (c) {
        if (!c.length) return thong('Bộ này chưa có câu hỏi', document.createTextNode('Em chọn bộ khác nhé.'), [lk('Chọn bài để luyện', 'luyen-tap/', 'chinh')]);
        chay({ key: bo.bo, url: 'luyen-tap/?bo=' + bo.bo, ten: bo.ten, phu: (ML.mon[bo.lop] || '') + (bo.hk ? ' · ' + TH.tenHk(bo.hk) : '') + (bo.che === 'de' ? ' · bộ ôn tập, không phải đề kiểm tra chính thức' : ''), che: bo.che || 'hoc', cau: c, loai: 'bo', urlBai: bo.url });
      });
    }).catch(function () { thong('Không mở được bộ câu hỏi', document.createTextNode('Đường dẫn có thể đã cũ hoặc mạng bị gián đoạn.'), [lk('Chọn bài để luyện', 'luyen-tap/', 'chinh'), lk('Về trang chủ', '')]); });
  }
  // ----- Chạy một lượt -----
  function chay(P) {
    ten.textContent = P.ten; phu.textContent = P.phu; document.title = P.ten + ' · Phòng luyện';
    var ids = P.cau.map(function (x) { return x.q.id; }), pb = ML.ch.pb, L = P.key ? S.luot[P.key] : null, n = P.cau.length;
    if (!L || L.pb !== pb || L.tt.join() !== ids.join()) { L = { pb: pb, tt: ids, hv: {}, c: {}, vt: 0, dd: {}, nop: false, t: Date.now() }; if (P.key) S.luot[P.key] = L; }
    P.cau.forEach(function (x) { if (!L.hv[x.q.id]) L.hv[x.q.id] = TH.hoanVi(x.q); if (!L.c[x.q.id]) L.c[x.q.id] = {}; });
    if (!(L.vt >= 0 && L.vt < n)) L.vt = 0;
    function luu() { if (P.key) { S.cuoi = { loai: 'luot', key: P.key, url: P.url, ten: P.ten }; } TH.luu(); }
    luu();
    function urlKt(x) { var b = TH.baiTheoBo(x.bo); return b ? TH.goc + b.url + '?ve=' + encodeURIComponent('luyen-tap/' + location.search) + '#kham-pha' : ''; }
    function daLam(x) { var c = L.c[x.q.id]; return P.che === 'hoc' ? !!c.dau : !TH.trong(x.q, c.tl); }
    function veLam(focus) {
      if (L.nop) return veKq();
      pl.innerHTML = ''; var x = P.cau[L.vt], c = L.c[x.q.id], nhan = 'Câu ' + (L.vt + 1) + '/' + n;
      pl.appendChild(h('div', { class: 'pl-dau' }, [h('span', { class: 'pl-so', text: nhan }), h('span', { class: 'pl-che', text: P.che === 'de' ? 'Làm đề · đáp án hiện sau khi nộp' : 'Học và luyện · phản hồi từng câu' }),
        h('span', { class: 'nho', text: 'Đã làm ' + P.cau.filter(daLam).length + '/' + n })]));
      var o = h('div', { class: 'pl-o', role: 'group', 'aria-label': 'Danh sách câu' });
      P.cau.forEach(function (y, i) {
        o.appendChild(h('button', { type: 'button', class: (daLam(y) ? 'da ' : '') + (i === L.vt ? 'nay ' : '') + (L.dd[y.q.id] ? 'dd' : ''), 'aria-label': 'Câu ' + (i + 1) + (daLam(y) ? ', đã làm' : ', chưa làm') + (L.dd[y.q.id] ? ', đã đánh dấu' : ''), 'aria-current': i === L.vt ? 'true' : null, text: String(i + 1), onclick: function () { L.vt = i; luu(); veLam(true); } }));
      });
      pl.appendChild(o);
      var khu;
      if (P.che === 'hoc') khu = TH.cauHoc(x.q, c, { nhan: nhan, hv: L.hv[x.q.id], bo: x.bo, urlKt: urlKt(x), onLuu: luu, onKq: function () { capO(); } });
      else { khu = TH.veCau(x.q, { nhan: nhan, hv: L.hv[x.q.id], tl: c.tl, onDoi: function (v) { c.tl = v; luu(); capO(); } }); khu.appendChild(h('p', { class: 'cau-nguon', text: 'Mã câu ' + x.q.id + ' · ' + (x.q.nguon || '') + ' · ' + (x.q.tt || '') })); }
      pl.appendChild(khu);
      function capO() { var b = o.children[L.vt]; b.classList.toggle('da', daLam(x)); pl.querySelector('.pl-dau .nho').textContent = 'Đã làm ' + P.cau.filter(daLam).length + '/' + n; }
      var xn = h('div', { class: 'xac-nhan', hidden: true, role: 'alertdialog', 'aria-label': 'Xác nhận nộp bài' });
      var trai = h('div', {}, [h('button', { type: 'button', class: 'nut phu', text: '← Câu trước', disabled: L.vt === 0, onclick: function () { L.vt--; luu(); veLam(true); } }),
        h('button', { type: 'button', class: 'nut phu', 'aria-pressed': String(!!L.dd[x.q.id]), text: L.dd[x.q.id] ? 'Bỏ đánh dấu' : 'Đánh dấu xem lại', onclick: function () { if (L.dd[x.q.id]) delete L.dd[x.q.id]; else L.dd[x.q.id] = 1; luu(); veLam(true); } })]);
      var phai = h('div', {}, [L.vt < n - 1 ? h('button', { type: 'button', class: 'nut chinh', text: 'Câu sau →', onclick: function () { L.vt++; luu(); veLam(true); } }) : null,
        h('button', { type: 'button', class: 'nut vang', text: P.che === 'de' ? 'Nộp bài' : 'Xem kết quả', onclick: function () {
          var tr = P.cau.filter(function (y) { return !daLam(y); }).length, dd = Object.keys(L.dd).length;
          xn.innerHTML = ''; xn.appendChild(h('p', { text: (tr ? 'Còn ' + tr + ' câu chưa làm' : 'Em đã làm hết ' + n + ' câu') + (dd ? ', ' + dd + ' câu đang đánh dấu xem lại' : '') + '. ' + (P.che === 'de' ? 'Sau khi nộp em không sửa được câu trả lời của lượt này.' : 'Kết thúc lượt luyện này?') }));
          xn.appendChild(h('div', { class: 'cau-nut' }, [h('button', { type: 'button', class: 'nut vang', text: P.che === 'de' ? 'Nộp bài' : 'Kết thúc và xem kết quả', onclick: nop }), h('button', { type: 'button', class: 'nut phu', text: 'Làm tiếp', onclick: function () { xn.hidden = true; } })]));
          xn.hidden = false; xn.querySelector('button').focus();
        } })]);
      pl.appendChild(h('div', { class: 'pl-chan' }, [trai, phai])); pl.appendChild(xn);
      if (focus) { var so = pl.querySelector('.pl-so'); so.setAttribute('tabindex', '-1'); so.focus({ preventScroll: true }); window.scrollTo(0, Math.max(0, pl.getBoundingClientRect().top + window.scrollY - 150)); }
    }
    function nop() {
      if (L.nop) return veKq();           // chống nộp hai lần
      L.kq = {};
      P.cau.forEach(function (x) {
        var c = L.c[x.q.id], kq;
        if (P.che === 'de') { kq = TH.cham(x.q, c.tl); c.lcd = c.tl; TH.ghiKq(x.q, x.bo, c.tl, kq); }
        else { kq = c.dau || 'trong'; if (kq === 'trong' && P.loai !== 'cau-sai') TH.ghiKq(x.q, x.bo, null, 'trong'); }
        L.kq[x.q.id] = kq;
      });
      L.nop = true; L.tn = Date.now();
      if (P.key && !S.dau[P.key]) S.dau[P.key] = dem();
      luu(); veKq();
    }
    function dem() { var d = { dung: 0, sai: 0, trong: 0 }; P.cau.forEach(function (x) { d[L.kq[x.q.id]]++; }); d.t = L.tn; return d; }
    function veKq() {
      pl.innerHTML = ''; var d = dem(), dau = P.key && S.dau[P.key];
      pl.appendChild(h('h2', { text: P.loai === 'cau-sai' ? 'Kết quả lượt ôn' : 'Kết quả', tabindex: '-1', id: 'kq-td' }));
      pl.appendChild(h('div', { class: 'kq-o' }, [h('div', { class: 'd' }, [h('b', { text: String(d.dung) }), 'Đúng']), h('div', { class: 's' }, [h('b', { text: String(d.sai) }), 'Sai']), h('div', { class: 't' }, [h('b', { text: String(d.trong) }), 'Bỏ trống'])]));
      var ghi = P.che === 'hoc' ? 'Tính theo lần kiểm tra đầu tiên của mỗi câu trong lượt này. ' : 'Câu Đúng/Sai tính đúng khi cả bốn ý đều đúng. Cổng không quy đổi thành điểm. ';
      if (dau && dau.t !== L.tn) ghi += 'Kết quả lượt đầu của bộ này vẫn giữ nguyên: đúng ' + dau.dung + ', sai ' + dau.sai + ', bỏ trống ' + dau.trong + '. ';
      if (P.loai === 'cau-sai') ghi += 'Còn ' + Object.keys(S.on).length + ' câu trong danh sách cần ôn. ';
      pl.appendChild(h('p', { class: 'nho', text: ghi + 'Kết quả chỉ lưu trên máy này, không gửi cho thầy.' }));
      var conSai = P.cau.filter(function (x) { return S.on[x.q.id]; }).length, nut = [];
      if (conSai) nut.push(lk('Ôn câu sai · ' + conSai + ' câu', 'luyen-tap/?bo=cau-sai' + (P.loai === 'bo' ? '&tu=' + P.key : ''), 'vang'));
      nut.push(h('button', { type: 'button', class: 'nut phu', text: P.loai === 'cau-sai' ? 'Ôn lượt nữa' : 'Làm lượt mới', onclick: function () { if (P.key) delete S.luot[P.key]; TH.luu(); location.reload(); } }));
      if (P.urlBai) nut.push(lk('Về phần cần học', P.urlBai + '#kham-pha'));
      nut.push(lk('Về trang chủ', ''));
      pl.appendChild(h('div', { class: 'tdg-nut' }, nut));
      var ul = h('ol', { class: 'kq-ds' });
      P.cau.forEach(function (x, i) {
        var c = L.c[x.q.id], kq = L.kq[x.q.id], tl = P.che === 'hoc' ? c.lcd : c.tl, lo = kq === 'dung' || c.xong === 'lo';
        var el = TH.veCau(x.q, { nhan: 'Câu ' + (i + 1) + '/' + n, hv: L.hv[x.q.id], tl: tl, khoa: true, muc: kq === 'trong' ? 0 : lo ? 2 : 1 });
        el.querySelector('.cau-dau').appendChild(h('span', { class: 'nhan-kq ' + (kq === 'trong' ? 'trong-kq' : kq), text: kq === 'dung' ? 'Đúng' : kq === 'sai' ? 'Sai' : 'Bỏ trống' }));
        var p = h('div', { class: 'ph ' + (kq === 'dung' ? 'dung' : kq === 'sai' ? 'sai' : 'trung') });
        if (kq !== 'dung') p.appendChild(h('b', { text: 'Lựa chọn của em: ' + TH.moTa(x.q, tl, L.hv[x.q.id]) }));
        if (lo) p.appendChild(h('p', { text: x.q.gt ? x.q.gt : 'Tệp nguồn chưa có lời giải cho câu này; phần giải thích chờ thầy bổ sung.' }));
        else {
          p.appendChild(h('p', { text: 'Đáp án chưa hiện để em có thể tự làm lại trong “Ôn câu sai”.' }));
          p.appendChild(h('button', { type: 'button', class: 'nut phu nho-nut', text: 'Xem đáp án và giải thích', onclick: function () {
            c.xong = 'lo'; TH.luu();
            var moi = TH.veCau(x.q, { nhan: 'Câu ' + (i + 1) + '/' + n, hv: L.hv[x.q.id], tl: tl, khoa: true, muc: 2 });
            moi.querySelector('.cau-dau').appendChild(h('span', { class: 'nhan-kq ' + (kq === 'trong' ? 'trong-kq' : kq), text: kq === 'sai' ? 'Sai' : 'Bỏ trống' }));
            var g = h('div', { class: 'ph trung', role: 'status', tabindex: '-1' }, [h('b', { text: 'Lựa chọn của em: ' + TH.moTa(x.q, tl, L.hv[x.q.id]) }), h('p', { text: x.q.gt ? x.q.gt : 'Tệp nguồn chưa có lời giải cho câu này; phần giải thích chờ thầy bổ sung.' })]);
            moi.appendChild(g); el.parentNode.replaceChild(moi, el); g.focus({ preventScroll: true });
          } }));
        }
        var u = urlKt(x); if (u && kq !== 'dung') p.appendChild(h('a', { href: u.replace(encodeURIComponent('luyen-tap/' + location.search), encodeURIComponent('luyen-tap/?bo=cau-sai' + (P.loai === 'bo' ? '&tu=' + P.key : ''))), text: 'Xem lại mục kiến thức của bài' }));
        el.appendChild(p); ul.appendChild(h('li', {}, [el]));
      });
      pl.appendChild(ul);
      var td = document.getElementById('kq-td'); td.focus({ preventScroll: true }); window.scrollTo(0, 0);
    }
    veLam(false);
  }
  mo();
});
