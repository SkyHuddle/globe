/*
  Tap-through of the travel tracker's sample screens.

  screens.json (written by build.py) lists every screen in menu order. Each screen is one picture with
  see-through buttons over it; every button names the screen it leads to.

    go(id)     a step forward: remembers where we were, then shows the screen
    goBack()   a step back along the way we came, else the previous screen of the list
    goNext()   the screen's own "next", else the next one in the list
    show(id)   loads the picture, then fades it in over the old one

  The address hash is the id of the screen (#map-tab-01-home). The way back is kept here, in "trail", and not
  in the browser's history: this page may run inside another page, whose history is not ours to step through.
*/
(function () {
  'use strict';

  var START = 'first-launch-01-wheres-home';
  var PLACE_KEY = 'tapthrough-last-screen';
  var FADE = 160;                 // ms, as in app.css
  var PULSE = 600;                // ms, as in app.css
  var PULSE_STILL = 900;          // ms, with reduced motion

  // Phone screens are 402 x 874 pt. These boxes are added wherever a screen says "tabbar" or "plus".
  // Measured on map-tab/01-home.png (px / 3 = pt):
  //   tab bar   x 16 to 292, y 791 to 853 (276 x 62)
  //   tabs      the lit Map capsule is x 20 to 109.3, so the bar has 4 of air at each end and three equal
  //             tabs of 89.33: Map 20 to 109.3, Places 109.3 to 198.7, Passport 198.7 to 288
  //   plus      a circle 62 across, x 324 to 386, y 791 to 853, centre (355, 822)
  // The outer tabs take in the 4 pt of air at the bar's ends.
  var TABS = [
    { key: 'map', label: 'Map tab', x: 16, y: 791, w: 93.33, h: 62, to: 'map-tab-01-home' },
    { key: 'places', label: 'Places tab', x: 109.33, y: 791, w: 89.33, h: 62, to: 'places-tab-01-list' },
    { key: 'passport', label: 'Passport tab', x: 198.67, y: 791, w: 93.33, h: 62, to: 'passport-01-cover' }
  ];
  // A tap on the plus opens Add a place. Pulling it off its spot lifts a pin, as in the app.
  var PLUS = {
    key: 'plus', label: 'Add a place', x: 324, y: 791, w: 62, h: 62,
    to: 'map-tab-03-add', dragTo: 'pull-a-pin-01-lift-off'
  };

  var stage = document.getElementById('stage');
  var layer = document.getElementById('screens');
  var message = document.getElementById('message');
  var announce = document.getElementById('announce');
  var menu = document.getElementById('menu');
  var overlay = document.getElementById('overlay');
  var list = document.getElementById('list');
  var areasSwitch = document.getElementById('show-areas');
  var backButton = document.getElementById('back');
  var stillness = window.matchMedia('(prefers-reduced-motion: reduce)');

  var order = [];                 // every screen, in menu order
  var byId = Object.create(null); // id -> screen; screen.at is its place in "order"
  var trail = [];                 // ids of the screens we came through
  var wanted = null;              // id of the screen last asked for
  var shown = null;               // the screen element now on the stage

  // ---------- pictures ----------

  var kept = new Map();           // id -> promise of a loaded <img>, or of null if it failed; the latest 24

  function picture(screen) {
    var waiting = kept.get(screen.id);
    if (!waiting) {
      waiting = new Promise(function (done) {
        var img = new Image();
        img.alt = screen.label;
        img.draggable = false;
        img.onload = function () {
          // decode() first, so that the fade never starts on an empty picture
          if (img.decode) img.decode().then(function () { done(img); }, function () { done(img); });
          else done(img);
        };
        img.onerror = function () { kept.delete(screen.id); done(null); };
        img.src = screen.image;
      });
    }
    kept.delete(screen.id);       // move it to the end of the line
    kept.set(screen.id, waiting);
    if (kept.size > 24) kept.delete(kept.keys().next().value);
    return waiting;
  }

  function preloadFrom(screen) {
    var ids = areasOf(screen).map(function (area) { return area.to; });
    var next = nextOf(screen);
    if (next) ids.push(next.id);
    ids.filter(function (id, i) { return byId[id] && ids.indexOf(id) === i; })
      .slice(0, 16)
      .forEach(function (id) { picture(byId[id]); });
  }

  // ---------- one screen ----------

  function areasOf(screen) {
    var areas = screen.hot.slice();
    var added = (screen.tabbar ? TABS : []).concat(screen.plus ? [PLUS] : []);
    added.forEach(function (area) {
      var other = screen.tabs && screen.tabs[area.key];
      areas.push(other ? Object.assign({}, area, { to: other }) : area);
    });
    return areas;
  }

  function percent(part, whole) { return (100 * part / whole) + '%'; }

  function build(screen, img) {
    var el = document.createElement('div');
    el.className = 'screen' + (screen.kind === 'picture' ? '' : ' phone');
    el.style.setProperty('--w', screen.w);
    el.style.setProperty('--h', screen.h);
    if (img) {
      el.appendChild(img);
    } else {
      var words = document.createElement('p');
      words.className = 'missing';
      words.textContent = screen.label;
      el.appendChild(words);
    }
    areasOf(screen).forEach(function (area) {
      var button = document.createElement('button');
      button.type = 'button';
      button.className = 'hot';
      button.setAttribute('aria-label', area.label);
      button.dataset.to = area.to;
      if (area.dragTo || area.drag) button.dataset.dragTo = area.dragTo || area.to;
      button.style.left = percent(area.x, screen.w);
      button.style.top = percent(area.y, screen.h);
      button.style.width = percent(area.w, screen.w);
      button.style.height = percent(area.h, screen.h);
      el.appendChild(button);
    });
    return el;
  }

  function show(id) {
    var screen = byId[id];
    wanted = id;
    remember(id);
    setHash(id);
    stage.classList.add('loading');
    picture(screen).then(function (img) {
      if (wanted !== id) return;  // something else was asked for meanwhile
      stage.classList.remove('loading');

      var old = shown;
      var hadFocus = old && old.contains(document.activeElement);
      shown = build(screen, img);
      shown.dataset.id = id;
      if (old) {
        old.inert = true;
        shown.classList.add('enter');
        // Same shape: the old picture stays put underneath. Another shape: it fades out as well.
        if (old.style.cssText !== shown.style.cssText) old.classList.add('leave');
        setTimeout(function () { old.remove(); }, stillness.matches ? 0 : FADE);
      }
      layer.appendChild(shown);
      if (hadFocus) stage.focus({ preventScroll: true });   // Tab then finds the new screen's areas
      announce.textContent = screen.label;
      placeMenu();
      markRow();
      setTimeout(function () { if (wanted === id) preloadFrom(screen); }, 60);
    });
  }

  // ---------- moving about ----------

  function go(id) {
    if (!byId[id] || id === wanted) { pulse(); return; }    // e.g. a tap on the tab we are on
    if (wanted) trail.push(wanted);
    show(id);
  }

  function nextOf(screen) {
    return byId[screen.next] || order[screen.at + 1] || null;
  }

  function goNext() {
    var next = nextOf(byId[wanted]);
    if (next) go(next.id); else pulse();
  }

  function goBack() {
    if (trail.length) { show(trail.pop()); return; }
    var previous = order[byId[wanted].at - 1];
    if (previous) show(previous.id); else pulse();
  }

  function startOver() {
    trail = [];
    if (wanted !== firstId()) show(firstId());
  }

  function firstId() { return byId[START] ? START : order[0].id; }

  function hashId() { return location.hash.slice(1); }

  function setHash(id) {
    try { if (hashId() !== id) location.hash = id; } catch (e) { /* the page works without it */ }
  }

  function remember(id) {
    try { localStorage.setItem(PLACE_KEY, id); } catch (e) { /* private mode or no storage: fine */ }
  }

  function remembered() {
    try { return localStorage.getItem(PLACE_KEY); } catch (e) { return null; }
  }

  window.addEventListener('hashchange', function () {
    if (!order.length) return;
    var id = byId[hashId()] ? hashId() : firstId();
    if (id === wanted) return;                              // our own setHash()
    if (trail[trail.length - 1] === id) trail.pop();        // the browser's Back
    else trail.push(wanted);
    show(id);
  });

  // ---------- taps ----------

  var pulseTimer = 0;

  function pulse() {
    if (!shown) return;
    stage.classList.remove('pulse');
    void stage.offsetWidth;                                 // lets the animation start again
    stage.classList.add('pulse');
    clearTimeout(pulseTimer);
    pulseTimer = setTimeout(function () { stage.classList.remove('pulse'); }, stillness.matches ? PULSE_STILL : PULSE);
  }

  var dragEndedAt = -1000;                                  // when a swipe or drag ended; its click is not a tap

  stage.addEventListener('click', function (event) {
    // event.detail is 0 for a press of Enter or Space, which never follows a swipe
    if (event.detail !== 0 && performance.now() - dragEndedAt < 350) return;
    var area = event.target.closest('.hot');
    if (area) go(area.dataset.to); else pulse();
  });

  // ---------- swipes, and dragging a pin ----------

  var from = null;                                          // where the finger or mouse went down

  function zoomedIn() { return !!window.visualViewport && window.visualViewport.scale > 1.05; }

  function press(target, x, y) {
    var area = target.closest && target.closest('.hot[data-drag-to]');
    from = { x: x, y: y, dragTo: area ? area.dataset.dragTo : null };
  }

  function release(x, y) {
    if (!from) return;
    var dx = x - from.x, dy = y - from.y, dragTo = from.dragTo;
    from = null;
    if (dragTo && Math.hypot(dx, dy) > 30) {
      dragEndedAt = performance.now();
      go(dragTo);
    } else if (Math.abs(dx) > 48 && Math.abs(dx) > 1.5 * Math.abs(dy)) {
      dragEndedAt = performance.now();
      if (dx < 0) goNext(); else goBack();
    }
  }

  // Touch events rather than pointer events: a browser cancels the pointer as soon as it takes a drag for a scroll.
  stage.addEventListener('touchstart', function (event) {
    if (event.touches.length > 1 || zoomedIn()) { from = null; return; }
    press(event.target, event.touches[0].clientX, event.touches[0].clientY);
  }, { passive: true });
  stage.addEventListener('touchmove', function (event) {
    if (!from || event.touches.length > 1 || !event.cancelable) return;
    var moved = Math.hypot(event.touches[0].clientX - from.x, event.touches[0].clientY - from.y);
    if (moved > 10) event.preventDefault();                 // no rubber band; less than this may still be a tap
  }, { passive: false });
  stage.addEventListener('touchend', function (event) {
    var touch = event.changedTouches[0];
    release(touch.clientX, touch.clientY);
  });
  stage.addEventListener('touchcancel', function () { from = null; });

  stage.addEventListener('pointerdown', function (event) {
    if (event.pointerType === 'mouse' && event.button === 0) press(event.target, event.clientX, event.clientY);
  });
  window.addEventListener('pointerup', function (event) {
    if (event.pointerType === 'mouse') release(event.clientX, event.clientY);
  });
  stage.addEventListener('dragstart', function (event) { event.preventDefault(); });
  stage.addEventListener('contextmenu', function (event) { event.preventDefault(); });

  // ---------- keyboard ----------

  document.addEventListener('keydown', function (event) {
    if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
    if (!overlay.hidden) {
      if (event.key === 'Escape') closeSheet();
      return;
    }
    if (!wanted) return;
    if (event.key === 'ArrowRight') { event.preventDefault(); goNext(); }
    if (event.key === 'ArrowLeft') { event.preventDefault(); goBack(); }
  });

  // ---------- the menu button and the sheet ----------

  // Over the picture the button is half see-through; beside it, solid.
  function placeMenu() {
    if (!shown) return;
    var a = menu.getBoundingClientRect(), b = shown.getBoundingClientRect();
    menu.classList.toggle('over', a.left < b.right && a.right > b.left && a.top < b.bottom && a.bottom > b.top);
  }
  window.addEventListener('resize', placeMenu);

  function buildList(groups) {
    groups.forEach(function (group) {
      var heading = document.createElement('h2');
      heading.textContent = group.title;
      var rows = document.createElement('ul');
      group.screens.forEach(function (screen) {
        var item = document.createElement('li');
        var row = document.createElement('button');
        row.type = 'button';
        row.className = 'row';
        row.dataset.to = screen.id;
        row.textContent = screen.label;
        item.appendChild(row);
        rows.appendChild(item);
      });
      list.appendChild(heading);
      list.appendChild(rows);
    });
  }

  function markRow() {
    var before = list.querySelector('[aria-current]');
    if (before) before.removeAttribute('aria-current');
    var row = list.querySelector('[data-to="' + wanted + '"]');
    if (row) row.setAttribute('aria-current', 'true');
    backButton.disabled = trail.length === 0;
    return row;
  }

  function openSheet() {
    overlay.hidden = false;
    overlay.classList.add('open');
    menu.setAttribute('aria-expanded', 'true');
    var row = markRow();
    if (row && list.scrollHeight > list.clientHeight) {
      list.scrollTop += row.getBoundingClientRect().top - list.getBoundingClientRect().top - list.clientHeight / 3;
    }
    document.getElementById('close').focus({ preventScroll: true });
  }

  function closeSheet() {
    overlay.hidden = true;
    overlay.classList.remove('open');
    menu.setAttribute('aria-expanded', 'false');
    menu.focus({ preventScroll: true });
  }

  menu.addEventListener('click', openSheet);
  document.getElementById('close').addEventListener('click', closeSheet);
  document.getElementById('outside').addEventListener('click', closeSheet);
  areasSwitch.addEventListener('click', function () {
    var on = areasSwitch.getAttribute('aria-checked') !== 'true';
    areasSwitch.setAttribute('aria-checked', String(on));
    stage.classList.toggle('show-areas', on);
  });
  backButton.addEventListener('click', function () { closeSheet(); goBack(); });
  document.getElementById('start-over').addEventListener('click', function () { closeSheet(); startOver(); });
  list.addEventListener('click', function (event) {
    var row = event.target.closest('.row');
    if (!row) return;
    closeSheet();
    if (row.dataset.to !== wanted) go(row.dataset.to);
  });

  // ---------- start ----------

  menu.hidden = true;                                       // nothing to list yet
  // screens.js holds the same list as screens.json and is loaded before this file; fetch is the fallback.
  (window.TAP_SCREENS ? Promise.resolve(window.TAP_SCREENS) : fetch('screens.json').then(function (answer) {
    if (!answer.ok) throw new Error('screens.json: ' + answer.status);
    return answer.json();
  })).then(function (data) {
    data.groups.forEach(function (group) {
      group.screens.forEach(function (screen) {
        screen.at = order.length;
        order.push(screen);
        byId[screen.id] = screen;
      });
    });
    buildList(data.groups);
    menu.hidden = false;
    var id = hashId() || remembered();
    show(byId[id] ? id : firstId());
  }).catch(function (error) {
    console.error(error);
    message.textContent = 'The screens did not load. Close this page and open it again.';
    message.hidden = false;
  });
})();
