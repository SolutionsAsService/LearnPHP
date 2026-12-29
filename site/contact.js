(function () {
  var form = document.getElementById('ask');
  var status = document.getElementById('status');
  var rules = { title: 1, body: 10 };
  function show(text) { status.textContent = text; status.hidden = false; }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var first = null;
    Object.keys(rules).forEach(function (id) {
      var el = document.getElementById(id);
      var bad = el.value.trim().length < rules[id];
      el.setAttribute('aria-invalid', bad);
      document.getElementById(id + '-err').hidden = !bad;
      if (bad && !first) first = el;
    });
    if (first) { status.hidden = true; first.focus(); return; }
    var url = form.action + '?title=' + encodeURIComponent(form.elements.title.value.trim()) +
      '&body=' + encodeURIComponent(form.elements.body.value.trim());
    var tab = window.open(url, '_blank');
    if (tab) { tab.opener = null; show('GitHub opened in a new tab. Press submit there to send your message.'); return; }
    show('Your browser blocked the new tab. ');
    var a = document.createElement('a');
    a.href = url;
    a.textContent = 'Open the message on GitHub';
    status.appendChild(a);
  });
})();
