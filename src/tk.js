/* Thống kê truy cập VESSCA — gửi lượt xem trang và các nút quan trọng được bấm.
   Không dùng cookie. Mỗi trình duyệt có một mã ngẫu nhiên (localStorage) để biết khách mới hay quay lại — không chứa thông tin cá nhân. */
(function () {
  try {
    if (navigator.webdriver) return;
    /* Trang "không tìm thấy" thì không đếm. Trang 404 cũng nhúng tệp này, nên
       mỗi địa chỉ hỏng mà máy dò tìm mò vào đều từng được tính là một lượt xem
       và một "người truy cập". Số liệu 28 ngày tới 07/12 có những dòng như
       /tel:+84933528501 và /goi-dau/%23goi-4 — đó là máy dò đọc href="tel:..."
       và href="#goi-4" thành đường dẫn tương đối rồi xin trang đó, chứ không
       phải khách bấm. Trang 404 đặt cờ này trước khi tệp này chạy (defer). */
    if (window.vsKhongDem) return;
    // Máy đã đăng nhập trang quản trị (máy của tiệm) thì không đếm
    try { if (localStorage.getItem('vsNoTk') === '1') return; } catch (e) {}
    var ma = function () {
      return (window.crypto && crypto.randomUUID) ? crypto.randomUUID().replace(/-/g, '').slice(0, 16)
        : (Math.random().toString(16).slice(2) + Date.now().toString(16)).slice(0, 16);
    };
    var vid = '', phien = '', moi = 0;
    try {
      vid = localStorage.getItem('vsId') || '';
      if (!vid) { vid = ma(); localStorage.setItem('vsId', vid); moi = 1; }
    } catch (e) {}
    try {
      phien = sessionStorage.getItem('vsSs') || '';
      if (!phien) { phien = ma(); sessionStorage.setItem('vsSs', phien); }
    } catch (e) {}
    var gui = function (d) {
      d.v = vid; d.s = phien;
      d.p = location.pathname;
      d.l = document.documentElement.lang || '';
      d.m = navigator.maxTouchPoints || 0;
      var s = JSON.stringify(d);
      if (navigator.sendBeacon) navigator.sendBeacon('/api/tk', new Blob([s], { type: 'application/json' }));
      else fetch('/api/tk', { method: 'POST', body: s, keepalive: true, headers: { 'Content-Type': 'application/json' } });
    };
    window.vsTk = function (nhan) { try { gui({ t: 'bam', n: String(nhan).slice(0, 60) }); } catch (e) {} };

    /* Thẻ nguồn gắn sẵn trong địa chỉ — ví dụ vessca.com/?nguon=ban-do.
       Cần có vì Google Maps trên điện thoại phần lớn KHÔNG gửi referrer:
       khách từ bản đồ hiện đang bị đếm lẫn vào "Vào thẳng". Chỉ đọc thẻ ở
       đúng trang khách vào đầu tiên, các trang sau vẫn tính là "Trong web"
       — để so sánh được với các nguồn khác. */
    var the = '';
    try {
      var sp = new URLSearchParams(location.search);
      the = (sp.get('nguon') || sp.get('utm_source') || '')
        .toLowerCase().replace(/[^a-z0-9-]/g, '').slice(0, 24);
    } catch (e) {}

    gui({ t: 'xem', r: document.referrer || '', g: the, nw: moi });

    var nhanCua = function (a) {
      if (a.dataset && a.dataset.tk) return a.dataset.tk;
      var h = a.getAttribute('href') || '';
      if (/^tel:/i.test(h)) return 'Gọi điện';
      if (/maps\.(google|app\.goo)|goo\.gl\/maps|maps\.app/i.test(h)) return 'Chỉ đường';
      if (/zalo\.me/i.test(h)) return 'Zalo';
      if (/instagram\.com/i.test(h)) return 'Instagram';
      if (/facebook\.com|fb\.com|m\.me/i.test(h)) return 'Facebook';
      if (/#booking/.test(h)) return 'Nút đặt lịch';
      if (/^\/(en\/|ko\/|zh\/)?blog\/?$/.test(h)) return 'Mở blog';
      return '';
    };
    document.addEventListener('click', function (e) {
      var el = e.target && e.target.closest ? e.target.closest('a,button') : null;
      if (!el) return;
      var n = '';
      if (el.tagName === 'A') n = nhanCua(el);
      else if (el.dataset && el.dataset.lang) n = 'Đổi ngôn ngữ: ' + el.dataset.lang;
      else if (el.dataset && el.dataset.tk) n = el.dataset.tk;
      if (n) window.vsTk(n);
    }, true);
  } catch (e) {}
})();
