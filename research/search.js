/* Keyword search for nowucca.com/research/.
   Loads /research/search-index.json (built by research/_src/search.py on every publish)
   the first time a search box is used, then ranks entries, field guides and authors in
   the browser. Results link to the section that matched, with a text fragment so the
   browser scrolls to and highlights the matching words. */
(() => {
  "use strict";
  const forms = document.querySelectorAll("form[data-search]");
  if (!forms.length) return;

  const KIND = { entry: "Entry", guide: "Field guide", author: "Author" };
  const ORDER = ["entry", "guide", "author"];
  const STOP = new Set("a an and are as at be by for from how in is it of on or the to what when with".split(" "));
  const PAGE = 25;
  let index = null, loading = null;

  // Lowercase and strip accents without changing string length, so positions found in
  // the folded text can be used to cut snippets from the original.
  const fold = (s) => s.replace(/[^\x00-\x7f]/g, (ch) => {
    const b = ch.normalize("NFD").charAt(0).toLowerCase();
    return b.length === 1 ? b : ch;
  }).toLowerCase();
  const isWord = (c) => c !== undefined && /[\p{L}\p{N}]/u.test(c);
  const esc = (s) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

  function load() {
    if (!loading) {
      loading = fetch("/research/search-index.json")
        .then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); })
        .then((d) => {
          for (const doc of d.docs) {
            doc.f = { id: doc.id.toLowerCase(), title: fold(doc.title), tags: fold(doc.tags.join(" ")),
                      summary: fold(doc.summary), by: fold(doc.by), meta: fold(doc.meta) };
            doc.secs = [];
          }
          for (const [i, h, a, t] of d.secs) d.docs[i].secs.push({ h, a, t, fh: fold(h), ft: fold(t) });
          return (index = d);
        })
        .catch((err) => { loading = null; throw err; });
    }
    return loading;
  }

  function parse(q) {
    const terms = [];
    for (let m of fold(q).match(/"[^"]*"?|[^\s"]+/g) || []) {
      const phrase = m.startsWith('"');
      m = m.replace(/"/g, "").replace(/^[^\p{L}\p{N}]+|[^\p{L}\p{N}+#]+$/gu, "").replace(/\s+/g, " ");
      if (m) terms.push({ t: m, phrase });
    }
    const kept = terms.filter((x) => x.phrase || !STOP.has(x.t));
    return kept.length ? kept : terms;
  }

  // Positions where term starts a word (prefix match), up to `max`.
  function hits(text, t, max = 1e9) {
    const out = [];
    let i = text.indexOf(t);
    while (i !== -1 && out.length < max) {
      if (!isWord(text[i - 1])) out.push(i);
      i = text.indexOf(t, i + 1);
    }
    return out;
  }
  const has = (text, t) => hits(text, t, 1).length > 0;
  const whole = (text, t) => hits(text, t).some((i) => !isWord(text[i + t.length]));

  function scoreDoc(doc, terms) {
    let score = 0;
    const perSec = doc.secs.map(() => ({ n: 0, terms: 0, first: -1, ft: null }));
    for (const { t } of terms) {
      let s = 0;
      if (doc.f.id && doc.f.id === t) s += 100;
      if (has(doc.f.title, t)) s += whole(doc.f.title, t) ? 14 : 9;
      if (has(doc.f.tags, t)) s += 6;
      if (has(doc.f.summary, t)) s += 4;
      if (has(doc.f.by, t)) s += 4;
      if (has(doc.f.meta, t)) s += 2;
      let body = 0;
      doc.secs.forEach((sec, k) => {
        const inHead = has(sec.fh, t);
        const pos = hits(sec.ft, t, 50);
        if (inHead) s += 2;
        if (pos.length || inHead) {
          const p = perSec[k];
          p.n += pos.length + (inHead ? 2 : 0);
          p.terms += 1;
          if (pos.length && (p.first === -1 || pos[0] < p.first)) { p.first = pos[0]; p.ft = t; }
        }
        body += pos.length;
      });
      if (body) s += 1.5 * Math.log2(1 + body);
      if (!s) return null; // every term must match somewhere
      score += s;
    }
    if (terms.length > 1) {
      const all = terms.map((x) => x.t).join(" ");
      if (doc.f.title.includes(all)) score += 20;
    }
    if (doc.k === "guide") score *= 1.5; // syntheses first when they cover the topic
    // Best section: covers the most terms, then has the most hits.
    let best = -1;
    perSec.forEach((p, k) => {
      if (!p.terms) return;
      if (best === -1 || p.terms > perSec[best].terms || (p.terms === perSec[best].terms && p.n > perSec[best].n)) best = k;
    });
    const total = perSec.reduce((a, p) => a + p.n, 0);
    return { doc, score, best: best === -1 ? null : { sec: doc.secs[best], at: perSec[best].first, t: perSec[best].ft }, total };
  }

  function search(q) {
    const terms = parse(q);
    if (!terms.length || !index) return { terms, results: [] };
    const results = [];
    for (const doc of index.docs) {
      const r = scoreDoc(doc, terms);
      if (r) results.push(r);
    }
    const idn = s => (/^R\d+$/.test(s) ? parseInt(s.slice(1), 10) : null);
    const byId = (a, b) => {
      const x = idn(a), y = idn(b);
      if (x !== null && y !== null) return x < y ? 1 : x > y ? -1 : 0;
      return a < b ? 1 : a > b ? -1 : 0;
    };
    results.sort((a, b) => b.score - a.score || byId(a.doc.id, b.doc.id));
    return { terms, results };
  }

  function mark(text, terms) {
    const f = fold(text);
    const spans = [];
    for (const { t } of terms) for (const i of hits(f, t)) spans.push([i, i + t.length]);
    spans.sort((a, b) => a[0] - b[0]);
    let out = "", at = 0;
    for (const [s, e] of spans) {
      if (s < at) continue;
      out += esc(text.slice(at, s)) + "<mark>" + esc(text.slice(s, e)) + "</mark>";
      at = e;
    }
    return out + esc(text.slice(at));
  }

  function snippet(text, at, terms) {
    if (at < 0) at = 0;
    const lineStart = text.lastIndexOf("\n", at) + 1;
    let lineEnd = text.indexOf("\n", at);
    if (lineEnd === -1) lineEnd = text.length;
    let s = Math.max(lineStart, at - 80), e = Math.min(lineEnd, at + 170);
    if (s > lineStart) s = text.indexOf(" ", s) + 1 || s;
    if (e < lineEnd) e = text.lastIndexOf(" ", e) > at ? text.lastIndexOf(" ", e) : e;
    return (s > lineStart ? "… " : "") + mark(text.slice(s, e), terms) + (e < lineEnd ? " …" : "");
  }

  // Text fragment (#:~:text=) for the words starting at the hit, within one block.
  function fragment(text, at) {
    if (at < 0) return "";
    let end = text.indexOf("\n", at);
    if (end === -1) end = text.length;
    const words = text.slice(at, end).split(/\s+/).slice(0, 5).join(" ").replace(/[\s.,;:!?)\]]+$/, "");
    if (!words) return "";
    return ":~:text=" + encodeURIComponent(words).replace(/-/g, "%2D").replace(/,/g, "%2C");
  }

  function link(r) {
    if (!r.best) return r.doc.url;
    const { sec, at } = r.best;
    const frag = fragment(sec.t, at);
    return r.doc.url + (sec.a || frag ? "#" + (sec.a || "") + frag : "");
  }

  function render(out, state) {
    const { q, terms, results, kind, shown } = state;
    if (!terms.length) { out.innerHTML = ""; return; }
    const counts = { all: results.length };
    for (const k of ORDER) counts[k] = results.filter((r) => r.doc.k === k).length;
    const list = kind === "all" ? results : results.filter((r) => r.doc.k === kind);
    const chip = (k, label) => `<button type="button" class="chip" data-kind="${k}" aria-pressed="${kind === k}"${counts[k] || k === "all" ? "" : " disabled"}>${label} <span class="count">${counts[k]}</span></button>`;
    let h = `<div class="search-filters" role="group" aria-label="Result type">${chip("all", "All")}${chip("entry", "Entries")}${chip("guide", "Field guides")}${chip("author", "Authors")}</div>`;
    if (!list.length) {
      h += `<p class="search-none">No ${kind === "all" ? "pages" : KIND[kind].toLowerCase() + "s"} match <strong>${esc(q)}</strong>. Every word has to match; try fewer or shorter words.</p>`;
    } else {
      h += '<ol class="hits">' + list.slice(0, shown).map((r) => {
        const d = r.doc;
        const badge = `<span class="kind kind-${d.k}">${KIND[d.k]}${d.id ? " · " + esc(d.id) : ""}</span>`;
        let where = "", snip = "";
        if (r.best) {
          where = r.best.sec.h ? `<span class="where">in <a href="${esc(link(r))}">${esc(r.best.sec.h)}</a></span>` : "";
          snip = snippet(r.best.sec.t, r.best.at, terms);
        } else {
          snip = mark(d.summary, terms);
        }
        const more = r.total > 1 ? `<span class="where">${r.total} matches on the page</span>` : "";
        const tagHits = d.tags.filter((t) => terms.some((x) => has(fold(t), x.t)));
        const tags = tagHits.length ? `<span class="where">tags: ${tagHits.map((t) => `<mark>${esc(t)}</mark>`).join(", ")}</span>` : "";
        return `<li class="hit">${badge}<a class="hit-title" href="${esc(link(r))}">${mark(d.title, terms)}</a>`
          + `<span class="hit-meta">${esc(d.meta)}</span>`
          + (snip ? `<p class="hit-snip">${snip}</p>` : "")
          + (where || more || tags ? `<span class="hit-foot">${[where, tags, more].filter(Boolean).join("")}</span>` : "")
          + "</li>";
      }).join("") + "</ol>";
      if (list.length > shown) h += `<button type="button" class="more" data-more>Show more (${list.length - shown} left)</button>`;
    }
    out.innerHTML = h;
  }

  forms.forEach((form) => {
    const input = form.querySelector("input[type=search]");
    const out = form.querySelector(".search-out");
    const state = { q: "", terms: [], results: [], kind: "all", shown: PAGE };
    let timer = 0;

    const run = (push) => {
      const q = input.value.trim();
      if (push !== false) {
        const url = new URL(location.href);
        if (q) url.searchParams.set("q", q); else url.searchParams.delete("q");
        history.replaceState(null, "", url);
      }
      if (!q) { state.terms = []; render(out, state); return; }
      if (!index) out.innerHTML = '<p class="search-none">Loading the search index…</p>';
      load().then(() => {
        if (input.value.trim() !== q) return;
        Object.assign(state, { q, shown: PAGE }, search(q));
        if (state.kind !== "all" && !state.results.some((r) => r.doc.k === state.kind)) state.kind = "all";
        render(out, state);
      }, () => { out.innerHTML = '<p class="search-none">The search index could not be loaded. Try again in a moment.</p>'; });
    };

    input.addEventListener("focus", () => load().catch(() => {}), { once: true });
    input.addEventListener("input", () => { clearTimeout(timer); timer = setTimeout(run, 140); });
    input.addEventListener("keydown", (ev) => { if (ev.key === "Escape") { input.value = ""; run(); } });
    form.addEventListener("submit", (ev) => { ev.preventDefault(); clearTimeout(timer); run(); });
    out.addEventListener("click", (ev) => {
      const chip = ev.target.closest("[data-kind]");
      if (chip) { state.kind = chip.dataset.kind; state.shown = PAGE; render(out, state); return; }
      if (ev.target.closest("[data-more]")) { state.shown += PAGE; render(out, state); }
    });

    const q0 = new URLSearchParams(location.search).get("q");
    if (q0) { input.value = q0; run(false); }
  });
})();
