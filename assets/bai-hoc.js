// Tự kiểm tra: chấm ngay trên máy của học sinh, không gửi và không lưu dữ liệu.
(function () {
  var cau = document.querySelectorAll('.cau'), tong = cau.length, lam = 0, dung = 0;
  var so = document.getElementById('so-dung'), thanh = document.getElementById('thanh');
  function capNhat() {
    if (so) so.textContent = 'Đúng ' + dung + '/' + tong + ' · đã làm ' + lam;
    if (thanh) thanh.style.width = (tong ? (lam / tong) * 100 : 0) + '%';
  }
  cau.forEach(function (c) {
    var nut = c.querySelectorAll('.lc button'), gt = c.querySelector('.gt');
    nut.forEach(function (b) {
      b.addEventListener('click', function () {
        if (c.dataset.xong) return;
        c.dataset.xong = '1'; lam++;
        var ok = b.dataset.d === '1';
        if (ok) dung++;
        nut.forEach(function (x) {
          x.disabled = true;
          if (x.dataset.d === '1') x.classList.add('dung');
        });
        if (!ok) b.classList.add('sai');
        gt.querySelector('.kq').textContent = ok ? 'Đúng rồi. ' : 'Chưa đúng. ';
        gt.classList.add('hien');
        capNhat();
      });
    });
  });
  var lai = document.getElementById('lam-lai');
  if (lai) lai.addEventListener('click', function () {
    lam = 0; dung = 0;
    cau.forEach(function (c) {
      delete c.dataset.xong;
      c.querySelectorAll('.lc button').forEach(function (x) { x.disabled = false; x.classList.remove('dung', 'sai'); });
      c.querySelector('.gt').classList.remove('hien');
    });
    capNhat();
    var d = document.getElementById('tu-kiem-tra'); if (d) d.scrollIntoView();
  });
  capNhat();
})();
