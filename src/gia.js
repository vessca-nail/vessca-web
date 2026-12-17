/* Chương trình giá: phần mềm ở tiệm gửi % và khoảng ngày lên /api/booking/programs,
   file này nhân các số tiền đang hiện trên trang. Hết ngày là trang tự về giá gốc.
   Cùng quy tắc với máy ở tiệm: không làm tròn lên, chỉ bỏ phần lẻ dưới 1.000đ. */
(function () {
  var TIEN = /(\d{1,3}(?:[.,]\d{3})+)(?=(?:\s*[–-]\s*\d{1,3}(?:[.,]\d{3})+)?\s*₫)/g;
  function tinh(n, pct) {
    var ra = Math.floor(n * (100 + pct) / 100);
    return ra >= 1000 ? Math.floor(ra / 1000) * 1000 : ra;
  }
  function doi(text, pct) {
    return text.replace(TIEN, function (m) {
      var dau = m.indexOf('.') > -1 ? '.' : ',';
      return String(tinh(+m.replace(/\D/g, ''), pct)).replace(/\B(?=(\d{3})+(?!\d))/g, dau);
    });
  }
  function homNayVN() { return new Date(Date.now() + 7 * 3600e3).toISOString().slice(0, 10); }

  fetch('/api/booking/programs').then(function (r) { return r.json(); }).then(function (d) {
    var hom = homNayVN(), pct = { nail: 0, goi: 0 };
    (d.programs || []).forEach(function (p) {
      if (p.from <= hom && hom <= p.to) {
        if (p.nail) pct.nail = p.percent;
        if (p.goi) pct.goi = p.percent;
      }
    });
    if (!pct.nail && !pct.goi) return;

    var trangGoi = location.pathname.indexOf('/goi-dau') > -1;
    var daSua = new WeakMap();      // nút chữ -> chữ mình vừa ghi, để không nhân hai lần
    function sua(node) {
      var cha = node.parentElement;
      if (!cha || /^(SCRIPT|STYLE|TEXTAREA)$/.test(cha.tagName)) return;
      if (daSua.get(node) === node.nodeValue) return;
      var p = (trangGoi || cha.closest('.goi-price, [id*="goi"], [class*="goi-"]')) ? pct.goi : pct.nail;
      if (!p) return;
      var moi = doi(node.nodeValue, p);
      /* "từ <span>..</span> 99.000₫": số và chữ ₫ nằm cùng một nút nên đủ */
      if (moi !== node.nodeValue) { daSua.set(node, moi); node.nodeValue = moi; }
    }
    function quet(goc) {
      if (goc.nodeType === 3) return sua(goc);
      if (goc.nodeType !== 1) return;
      var w = document.createTreeWalker(goc, NodeFilter.SHOW_TEXT), n, ds = [];
      while ((n = w.nextNode())) ds.push(n);
      ds.forEach(sua);
    }
    quet(document.body);
    /* đổi ngôn ngữ / mở nhóm khác sẽ ghi lại chữ -> nhân lại đúng một lần */
    new MutationObserver(function (ms) {
      ms.forEach(function (m) {
        if (m.type === 'characterData') sua(m.target);
        else m.addedNodes.forEach(quet);
      });
    }).observe(document.body, { childList: true, characterData: true, subtree: true });
  }).catch(function () {});
})();
