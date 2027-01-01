/* ---------------------------------------------------------------------------
   01tao — scripts.
   1. The age gate. 2. The /topics/ filter. 3. Sharing.
   Everything except the gate works without JavaScript.
   --------------------------------------------------------------------------- */

/* Age gate. The head has already set html.age-ok for returning visitors, so this
   only has to handle the first pass and the button. */
(function () {
  'use strict';

  var gate = document.getElementById('agegate');
  var enter = document.getElementById('agegate-enter');
  if (!gate || !enter) return;

  var root = document.documentElement;

  if (root.classList.contains('age-locked')) {
    enter.focus();
  }

  enter.addEventListener('click', function () {
    try { window.localStorage.setItem('01tao.age', '1'); } catch (e) {}
    root.classList.add('age-ok');
    root.classList.remove('age-locked');
    gate.setAttribute('hidden', 'hidden');

    var main = document.getElementById('main');
    if (main) {
      main.setAttribute('tabindex', '-1');
      main.focus();
    }
  });

  /* Leaving is a real action: send the browser back if we can, otherwise off-site. */
  var leave = gate.querySelector('a.btn-quiet');
  if (leave) {
    leave.addEventListener('click', function (event) {
      if (window.history.length > 1) {
        event.preventDefault();
        window.history.back();
      }
    });
  }
})();

/* ---------------------------------------------------------------------------
   Filter the /topics/ index.
   --------------------------------------------------------------------------- */

(function () {
  'use strict';

  var input = document.getElementById('q');
  if (!input) return;

  var rows = Array.prototype.slice.call(document.querySelectorAll('#all-index li[data-k]'));
  var groups = Array.prototype.slice.call(document.querySelectorAll('#all-index .index-group'));
  var empty = document.getElementById('empty');

  function apply() {
    var q = input.value.trim().toLowerCase();
    var shown = 0;

    rows.forEach(function (row) {
      var hit = q === '' || row.getAttribute('data-k').indexOf(q) !== -1;
      row.hidden = !hit;
      if (hit) shown += 1;
    });

    groups.forEach(function (group) {
      var any = Array.prototype.slice.call(group.querySelectorAll('li[data-k]'))
        .some(function (row) { return !row.hidden; });
      group.hidden = !any;
    });

    if (empty) empty.hidden = shown !== 0;
  }

  input.addEventListener('input', apply);
  apply();
})();

/* Language choice. Clicking EN or 廣東話 records the preference so the automatic
   routing in the head stops overriding it on the next page they open. The link
   itself still navigates normally, so this works with ctrl-click and no JS. */
(function () {
  'use strict';

  document.querySelectorAll('[data-set-lang]').forEach(function (link) {
    link.addEventListener('click', function () {
      try { window.localStorage.setItem('01tao.lang', link.getAttribute('data-set-lang')); } catch (e) {}
    });
  });
})();

/* Native sharing where available, otherwise copy the link.
   Attached to any element with data-share. */
(function () {
  'use strict';

  document.querySelectorAll('[data-share]').forEach(function (btn) {
    btn.addEventListener('click', function (event) {
      event.preventDefault();
      var url = window.location.href;
      var title = document.title;

      if (navigator.share && btn.getAttribute('data-share') === 'native') {
        navigator.share({ title: title, url: url }).catch(function () {});
        return;
      }

      if (navigator.clipboard) {
        navigator.clipboard.writeText(url).then(function () {
          btn.textContent = btn.getAttribute('data-copied') || 'Link copied';
        });
      }
    });
  });
})();
