/* ============================================================
   NovaPans — the cart notice.
   Draws the count on the cart icon and pops it whenever an
   order line is added. On the live theme the starting count comes
   from Shopify (cart.item_count); here it is kept in the browser.
   ============================================================ */
(function () {
  "use strict";

  var KEY = "np-cart-count";
  var badges = [];

  function startCount(el) {
    var n = parseInt(el.getAttribute("data-cart-count") || "0", 10);
    if (isNaN(n)) n = 0;
    return n;
  }

  function saved() {
    try {
      var v = sessionStorage.getItem(KEY);
      if (v === null) return null;
      var n = parseInt(v, 10);
      return isNaN(n) ? null : n;
    } catch (e) { return null; }
  }

  function paint(n) {
    badges.forEach(function (b) {
      var link = b.closest(".cart") || b.parentNode;
      if (n > 0) { b.hidden = false; b.textContent = n > 99 ? "99+" : String(n); }
      else { b.hidden = true; b.textContent = "0"; }
      if (link) link.setAttribute("aria-label", n > 0 ? "Cart, " + n + (n === 1 ? " item" : " items") : "Cart, empty");
    });
  }

  function bump(n) {
    var next = Math.max(0, (window.npCartCount || 0) + n);
    window.npCartCount = next;
    try { sessionStorage.setItem(KEY, String(next)); } catch (e) {}
    paint(next);
    if (n > 0) {
      badges.forEach(function (b) {
        var link = b.closest(".cart") || b.parentNode;
        if (!link) return;
        link.classList.remove("is-bumped");
        void link.offsetWidth;
        link.classList.add("is-bumped");
        setTimeout(function () { link.classList.remove("is-bumped"); }, 700);
      });
    }
  }

  function boot() {
    badges = [].slice.call(document.querySelectorAll(".cart-badge[data-cart-count]"));
    if (!badges.length) return;
    var base = 0;
    badges.forEach(function (b) { base = Math.max(base, startCount(b)); });
    var keep = saved();
    window.npCartCount = keep === null ? base : keep;
    paint(window.npCartCount);

    /* anything that adds a line to the order bumps the notice */
    document.addEventListener("click", function (e) {
      var t = e.target.closest ? e.target.closest("[data-add-to-cart],#addToCart,.add-to-cart") : null;
      if (!t) return;
      bump(1);
    });
  }

  window.npCartBump = bump;
  window.addEventListener("np:cart-add", function (e) { bump((e.detail && e.detail.qty) || 1); });

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
