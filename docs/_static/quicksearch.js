/* Quick search: a live dropdown under the sidebar search box.
 *
 * Uses the searchindex.js that Sphinx builds for the full search page, so
 * there's no external service. The index is fetched the first time the box
 * gets focus. Results are page and section titles first, then pages whose
 * text contains every word typed. Enter with no result selected still opens
 * the full search page.
 */
(function () {
  'use strict';

  var MAX_RESULTS = 8;
  var input = document.querySelector('.sidebar-search input[name="q"]');
  if (!input) return;

  var form = input.form;
  var root = document.documentElement.dataset.content_root || '';
  var index = null;
  var loading = null;
  var results = [];
  var active = -1;

  var list = document.createElement('ul');
  list.id = 'quicksearch-results';
  list.className = 'quicksearch-results';
  list.setAttribute('role', 'listbox');
  list.hidden = true;
  form.appendChild(list);

  input.setAttribute('role', 'combobox');
  input.setAttribute('aria-autocomplete', 'list');
  input.setAttribute('aria-controls', list.id);
  input.setAttribute('aria-expanded', 'false');

  function loadIndex() {
    if (!loading) {
      loading = fetch(root + 'searchindex.js')
        .then(function (r) { return r.text(); })
        .then(function (text) {
          // The file is "Search.setIndex({...})": take the JSON inside.
          index = JSON.parse(text.slice(text.indexOf('(') + 1, text.lastIndexOf(')')));
          update();
        })
        .catch(function () { loading = null; });
    }
    return loading;
  }

  function pageUrl(docname) {
    // dirhtml URLs: "index" -> "", "a/index" -> "a/", "a/b" -> "a/b/".
    if (docname === 'index') return root;
    if (/\/index$/.test(docname)) return root + docname.slice(0, -5);
    return root + docname + '/';
  }

  function words(query) {
    return query.toLowerCase().split(/[^\w.+#-]+/).filter(function (w) { return w.length > 1; });
  }

  // Doc numbers whose index terms match a query word: a term that starts
  // with the word ("virt" -> "virtualenv"), or a stemmed term the word
  // starts with ("virtualenvs" -> "virtualenv").
  function docsForWord(word) {
    var docs = {};
    [['terms', 1], ['titleterms', 3]].forEach(function (pair) {
      var table = index[pair[0]];
      for (var term in table) {
        var t = term.toLowerCase();
        if (t.indexOf(word) === 0 || (t.length >= 4 && word.indexOf(t) === 0)) {
          [].concat(table[term]).forEach(function (doc) {
            docs[doc] = Math.max(docs[doc] || 0, pair[1]);
          });
        }
      }
    });
    return docs;
  }

  function search(query) {
    var q = query.trim().toLowerCase();
    var ws = words(q);
    if (!index || q.length < 2) return [];
    var scored = {};

    function add(key, item, score) {
      if (!scored[key] || scored[key].score < score) {
        item.score = score;
        scored[key] = item;
      }
    }

    // Page titles and section titles that contain the query.
    for (var title in index.alltitles) {
      var t = title.toLowerCase();
      var pos = t.indexOf(q);
      var allWords = ws.length > 1 && ws.every(function (w) { return t.indexOf(w) !== -1; });
      if (pos === -1 && !allWords) continue;
      index.alltitles[title].forEach(function (hit) {
        var doc = hit[0], anchor = hit[1];
        if (index.docnames[doc] === '404' || index.docnames[doc] === 'search') return;
        var isPage = !anchor || index.titles[doc] === title;
        var score = (isPage ? 100 : 70) + (pos === 0 ? 20 : 0) - title.length / 10;
        add(doc + '#' + (anchor || ''), {
          title: title,
          page: isPage ? '' : index.titles[doc],
          url: pageUrl(index.docnames[doc]) + (anchor && !isPage ? '#' + anchor : ''),
        }, score);
      });
    }

    // Pages whose text contains every word.
    if (ws.length) {
      var perWord = ws.map(docsForWord);
      Object.keys(perWord[0]).forEach(function (doc) {
        if (!perWord.every(function (d) { return doc in d; })) return;
        var name = index.docnames[doc];
        if (name === '404' || name === 'search') return;
        var weight = perWord.reduce(function (s, d) { return s + d[doc]; }, 0);
        // A page whose URL names the topic ("dev/virtualenvs") is the main
        // page for it.
        var inName = ws.some(function (w) { return name.toLowerCase().indexOf(w) !== -1; });
        add(doc + '#', { title: index.titles[doc], page: '', url: pageUrl(name) },
            10 + weight * 5 + (inName ? 40 : 0));
      });
    }

    return Object.keys(scored)
      .map(function (k) { return scored[k]; })
      .sort(function (a, b) { return b.score - a.score; })
      .slice(0, MAX_RESULTS);
  }

  function render() {
    list.innerHTML = '';
    results.forEach(function (r, i) {
      var li = document.createElement('li');
      li.id = 'quicksearch-' + i;
      li.setAttribute('role', 'option');
      li.setAttribute('aria-selected', i === active ? 'true' : 'false');
      var a = document.createElement('a');
      a.href = r.url;
      a.tabIndex = -1;
      var title = document.createElement('span');
      title.className = 'qs-title';
      title.textContent = r.title;
      a.appendChild(title);
      if (r.page) {
        var page = document.createElement('span');
        page.className = 'qs-page';
        page.textContent = r.page;
        a.appendChild(page);
      }
      li.appendChild(a);
      list.appendChild(li);
    });
    var q = input.value.trim();
    if (q.length >= 2) {
      var li = document.createElement('li');
      li.className = 'qs-all';
      var a = document.createElement('a');
      a.href = form.action + '?q=' + encodeURIComponent(q);
      a.tabIndex = -1;
      a.textContent = results.length ? 'All results for “' + q + '”' : 'No quick matches. Search all pages for “' + q + '”';
      li.appendChild(a);
      list.appendChild(li);
    }
    var open = list.children.length > 0 && document.activeElement === input;
    list.hidden = !open;
    input.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (active >= 0) input.setAttribute('aria-activedescendant', 'quicksearch-' + active);
    else input.removeAttribute('aria-activedescendant');
  }

  function update() {
    results = search(input.value);
    active = -1;
    render();
  }

  input.addEventListener('focus', function () { loadIndex(); render(); });
  input.addEventListener('input', update);
  input.addEventListener('keydown', function (e) {
    if (list.hidden) return;
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
      e.preventDefault();
      var n = results.length;
      if (!n) return;
      active = e.key === 'ArrowDown' ? (active + 1) % n : (active <= 0 ? n - 1 : active - 1);
      render();
      var el = document.getElementById('quicksearch-' + active);
      if (el) el.scrollIntoView({ block: 'nearest' });
    } else if (e.key === 'Enter' && active >= 0) {
      e.preventDefault();
      window.location.href = results[active].url;
    } else if (e.key === 'Escape') {
      list.hidden = true;
      input.setAttribute('aria-expanded', 'false');
    }
  });
  // Close when focus leaves the box, but let a click on a result land first.
  input.addEventListener('blur', function () {
    setTimeout(function () {
      if (document.activeElement !== input) {
        list.hidden = true;
        input.setAttribute('aria-expanded', 'false');
      }
    }, 150);
  });
  list.addEventListener('mousedown', function (e) { e.preventDefault(); });
})();
