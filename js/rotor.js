/* Starter intro: a disc of finishes that turns and crossfades.
   Data comes from js/shop-data.js; only finishes with a photograph rotate. */
(function () {
  var root = document.querySelector("[data-rotor]");
  if (!root || !window.SHOP_DATA) return;

  var WANTED = [
    "DARK BLUE SPIRALLED", "SILVER + GOLDEN DIMPLES", "GOLD", "SILVER",
    "BLUE + GOLDEN DIMPLES + MANDALA", "BLACK + GOLDEN DIMPLES", "PURPLE",
    "TURQUOISE", "RED", "SAPHIRE", "IRIDESCENT", "BOTANIC (BLUE + GOLDEN FLORAL)",
    "GOLD MURMURED", "AZTEK (CRIMSON)"
  ];

  var all = window.SHOP_DATA.models.starter.colours;
  var items = [];
  WANTED.forEach(function (name) {
    var hit = all.filter(function (c) { return c.colour === name; })[0];
    if (hit) items.push({ name: pretty(hit.colour), src: hit.img, thumb: hit.thumb });
  });
  if (items.length < 3) {
    items = all.slice(0, 14).map(function (c) {
      return { name: pretty(c.colour), src: c.img, thumb: c.thumb };
    });
  }

  function pretty(s) {
    return s.toLowerCase().replace(/(^|[\s+(])([a-z])/g, function (m, a, b) { return a + b.toUpperCase(); });
  }

  var stage = root.querySelector(".np-rotor__stage");
  var orbit = root.querySelector(".np-rotor__orbit");
  var cap = root.querySelector(".np-rotor__cap");
  var layers = [];
  for (var i = 0; i < 2; i++) {
    var img = document.createElement("img");
    img.className = "np-rotor__layer" + (i === 0 ? " on" : "");
    img.alt = i === 0 ? items[0].name + " handpan" : "";
    img.width = 1200; img.height = 1200; img.decoding = "async";
    stage.appendChild(img);
    layers.push(img);
  }
  layers[0].src = items[0].src;

  var thumbs = items.map(function (item, index) {
    var b = document.createElement("button");
    b.type = "button";
    b.className = "np-rotor__thumb";
    b.setAttribute("aria-label", item.name);
    b.setAttribute("title", item.name);
    b.setAttribute("aria-pressed", index === 0 ? "true" : "false");
    b.dataset.index = index;
    b.innerHTML = '<img src="' + item.thumb + '" alt="" width="96" height="96" loading="lazy">';
    b.addEventListener("click", function () {
      crossfade(index);
      restart();
    });
    orbit.appendChild(b);
    return b;
  });

  function placeThumbs() {
    var n = thumbs.length;
    if (!n) return;
    /* keep every thumb inside the box: half a thumb back from the edge */
    var box = root.clientWidth || 1;
    var thumb = thumbs[0].offsetWidth || 52;
    var radius = 50 - (thumb / 2 / box) * 100 - 1;
    thumbs.forEach(function (b, k) {
      var a = (-90 + (360 / n) * k) * Math.PI / 180;
      b.style.left = (50 + Math.cos(a) * radius) + "%";
      b.style.top = (50 + Math.sin(a) * radius) + "%";
    });
  }

  var current = 0;
  var front = 0;
  var locked = false;
  var cache = {};

  function preload(src) {
    if (cache[src]) return cache[src];
    cache[src] = new Promise(function (done) {
      var im = new Image();
      im.onload = im.onerror = function () { done(); };
      im.src = src;
    });
    return cache[src];
  }

  function crossfade(index) {
    if (locked || index === current || !items[index]) return;
    locked = true;
    var next = 1 - front;
    preload(items[index].src).then(function () {
      var incoming = layers[next];
      var outgoing = layers[front];
      incoming.src = items[index].src;
      incoming.alt = items[index].name + " handpan";
      requestAnimationFrame(function () {
        incoming.classList.add("on");
        outgoing.classList.remove("on");
        front = next;
        current = index;
        if (cap) cap.textContent = items[index].name;
        thumbs.forEach(function (b, k) { b.setAttribute("aria-pressed", k === index ? "true" : "false"); });
        window.setTimeout(function () {
          outgoing.src = "";
          locked = false;
        }, 1500);
      });
    });
  }

  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var order = [];
  var timer = null;

  function shuffle(a) {
    for (var i = a.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var t = a[i]; a[i] = a[j]; a[j] = t;
    }
    return a;
  }

  function nextIndex() {
    if (order.length < 2) {
      order = shuffle(items.map(function (_, k) { return k; }).filter(function (k) { return k !== current; }));
    }
    return order.pop();
  }

  function restart() {
    window.clearTimeout(timer);
    if (reduce) return;
    timer = window.setTimeout(tick, 2800);
  }

  function tick() {
    if (document.hidden) { restart(); return; }
    crossfade(nextIndex());
    restart();
  }

  /* the disc turns; hovering the rotor winds it up for a moment */
  var angle = 0, speed = 360 / 300, target = speed, last = performance.now();
  function frame(now) {
    var dt = Math.min(0.05, (now - last) / 1000);
    last = now;
    speed += (target - speed) * 0.05;
    angle -= speed * dt;
    stage.style.transform = "rotate(" + angle + "deg)";
    requestAnimationFrame(frame);
  }

  if (!reduce) {
    root.addEventListener("mouseenter", function () { target = 360 / 45; });
    root.addEventListener("mouseleave", function () { target = 360 / 300; });
    requestAnimationFrame(frame);
  }

  placeThumbs();
  if (cap) cap.textContent = items[0].name;
  window.addEventListener("resize", placeThumbs);
  preload(items[1] ? items[1].src : items[0].src);
  restart();
})();
