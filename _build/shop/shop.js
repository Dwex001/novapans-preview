/* Product page: pick a variant from the two options, then add to the Shopify cart. */
(function () {
  var form = document.getElementById("npBuy");
  if (!form || !window.NP_VARIANTS) return;

  var variants = window.NP_VARIANTS;
  var hidden = document.getElementById("npVariant");
  var priceEl = document.getElementById("npPrice");
  var addEl = document.getElementById("npAdd");
  var addPrice = document.getElementById("npAddPrice");
  var image = document.getElementById("npImage");
  var colour = document.getElementById("npColour");
  var state = { 1: null, 2: null, 3: null };
  var current = variants.filter(function (v) { return String(v.id) === hidden.value; })[0] || variants[0];
  state[1] = current.option1;
  state[2] = current.option2;
  state[3] = current.option3;

  var currency = (window.Shopify && window.Shopify.currency && window.Shopify.currency.active) || "USD";

  function money(cents) {
    return (cents / 100).toLocaleString(undefined, { style: "currency", currency: currency, maximumFractionDigits: 0 });
  }

  function imageAt(media, width) {
    if (!media) return "";
    var src = typeof media === "string" ? media : (media.src || "");
    return src.replace(/(\.[a-z]{3,4})(\?|$)/i, "_" + width + "x$1$2");
  }

  function find() {
    return variants.filter(function (v) {
      return v.option1 === state[1] && v.option2 === state[2] && (v.option3 == null || v.option3 === state[3]);
    })[0];
  }

  function paint() {
    var v = find();
    if (!v) { addEl.disabled = true; addEl.textContent = "Unavailable"; return; }
    hidden.value = v.id;
    if (priceEl) priceEl.innerHTML = money(v.price) + ' <small>' + (v.option2 || "") + "</small>";
    if (colour) colour.textContent = v.option1 || "";
    if (addPrice) addPrice.textContent = money(v.price);
    addEl.disabled = !v.available;
    addEl.innerHTML = v.available ? 'Add To Cart — <span id="npAddPrice">' + money(v.price) + "</span>" : "Sold Out";
    addPrice = document.getElementById("npAddPrice");
    if (v.featured_image && image) image.src = imageAt(v.featured_image, 1200);
    document.querySelectorAll(".sw, .chip[data-position]").forEach(function (b) {
      var on = String(state[b.dataset.position]) === b.dataset.value;
      b.setAttribute("aria-pressed", on ? "true" : "false");
    });
  }

  document.querySelectorAll("[data-position]").forEach(function (b) {
    b.addEventListener("click", function () {
      state[b.dataset.position] = b.dataset.value;
      paint();
    });
  });

  document.querySelectorAll("#npStrip .media-thumb").forEach(function (b) {
    b.addEventListener("click", function () {
      if (image) image.src = b.dataset.full;
      document.querySelectorAll("#npStrip .media-thumb").forEach(function (o) { o.classList.toggle("on", o === b); });
    });
  });

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    addEl.disabled = true;
    addEl.textContent = "Adding…";
    var body = new FormData(form);
    fetch(window.Shopify && window.Shopify.routes ? window.Shopify.routes.root + "cart/add.js" : "/cart/add.js", {
      method: "POST",
      headers: { Accept: "application/json" },
      body: body
    }).then(function (r) { return r.json(); }).then(function () {
      window.location.href = "/cart";
    }).catch(function () {
      addEl.disabled = false;
      paint();
    });
  });

  paint();
})();
