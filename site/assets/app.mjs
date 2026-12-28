import {scoreAttempt, band, validateAnswers, progressCount, splitTimeline} from "./core.mjs";

const root = document.body.dataset.root;
const $ = s => document.querySelector(s);
const storageKey = "study-catalog-progress-v1";
const fresh = () => ({version: 1, attempts: [], read: [], lastReading: null});
let state = fresh(), storageOK = true, banksPromise, keysPromise, catalogPromise, recordedPromise;
try {
  const saved = JSON.parse(localStorage.getItem(storageKey) || "null");
  if (saved?.version === 1 && Array.isArray(saved.attempts) && Array.isArray(saved.read)) state = saved;
} catch { storageOK = false; }
function save() {
  try { localStorage.setItem(storageKey, JSON.stringify(state)); }
  catch { storageOK = false; }
  if (!storageOK && !$("#storage-warning")) {
    const warning = el("div", "notice warning", "Browser storage is unavailable. Export your progress before leaving.");
    warning.id = "storage-warning"; $("#main").prepend(warning);
  }
}
function el(tag, cls = "", text = "") {
  const e = document.createElement(tag);
  if (cls) e.className = cls;
  if (text) e.textContent = text;
  return e;
}
function anchor(path, text, cls = "") {
  const a = el("a", cls, text); a.href = root + path; return a;
}
function button(text, fn, cls = "button secondary") {
  const b = el("button", cls, text); b.type = "button"; b.addEventListener("click", fn); return b;
}
async function json(path) {
  const response = await fetch(root + path, {cache:"no-cache"});
  if (!response.ok) throw new Error("Could not load " + path);
  return response.json();
}
const banks = () => banksPromise ??= json("data/banks.json");
const keys = () => keysPromise ??= json("data/keys.json");
const catalog = () => catalogPromise ??= json("data/catalog.json");
const recorded = () => recordedPromise ??= json("data/recorded-assessments.json");
const uid = () => globalThis.crypto?.randomUUID?.() || Date.now().toString(36) + Math.random().toString(36).slice(2);
const now = () => new Date().toISOString();
const fmt = n => n === null ? "—" : Number(n.toFixed(1)) + "%";
const date = s => !s ? "Date not recorded" : /^\d{4}-\d{2}-\d{2}$/.test(s) ? s : Number.isNaN(Date.parse(s)) ? "Date not recorded" : new Date(s).toLocaleDateString();
function notice(parent, message, kind = "") {
  const n = el("div", "notice " + kind, message); parent.append(n); return n;
}
function download(name, data) {
  const url = URL.createObjectURL(new Blob([JSON.stringify(data, null, 2)], {type:"application/json"}));
  const a = el("a"); a.href = url; a.download = name; a.click(); setTimeout(() => URL.revokeObjectURL(url), 1000);
}
function exportAll() { download("study-catalog-progress.json", {format:"study-catalog-progress-v1", state}); }

const themeKey = "study-catalog-theme";
const themeSelect = $("#theme-select");
function applyTheme(value) {
  const theme = ["system", "light", "dark"].includes(value) ? value : "system";
  document.documentElement.dataset.theme = theme;
  if (themeSelect) themeSelect.value = theme;
}
applyTheme(document.documentElement.dataset.theme);
themeSelect?.addEventListener("change", () => {
  applyTheme(themeSelect.value);
  try { localStorage.setItem(themeKey, themeSelect.value); } catch {}
});
window.addEventListener("storage", event => {
  if (event.key === themeKey || event.key === null) applyTheme(event.newValue);
});
$("#menu-toggle")?.addEventListener("click", e => {
  const open = document.body.classList.toggle("menu-open");
  e.currentTarget.setAttribute("aria-expanded", String(open));
});

for (const bar of document.querySelectorAll("[data-filter-group]")) {
  const cards = [...document.querySelectorAll("[data-track-card]")];
  const input = bar.querySelector("[data-filter-search]");
  const chips = [...bar.querySelectorAll("[data-filter]")];
  let category = new URLSearchParams(location.search).get("subject") || "All";
  const apply = () => {
    const term = input.value.toLowerCase().trim();
    let count = 0;
    for (const card of cards) {
      const visible = (category === "All" || card.dataset.subject === category) &&
        (card.dataset.search || "").toLowerCase().includes(term);
      card.hidden = !visible; if (visible) count++;
    }
    for (const chip of chips) {
      chip.classList.toggle("selected", chip.dataset.filter === category);
      chip.setAttribute("aria-pressed", String(chip.dataset.filter === category));
    }
    const empty = $(".empty"); if (empty) empty.hidden = count > 0;
  };
  if (!chips.some(c => c.dataset.filter === category)) category = "All";
  if (bar.dataset.filterGroup === "courses") {
    const track = new URLSearchParams(location.search).get("track");
    if (track) input.value = track;
  }
  input.addEventListener("input", apply);
  chips.forEach(chip => chip.addEventListener("click", () => { category = chip.dataset.filter; apply(); }));
  apply();
}

let searchData;
const dialog = $("#search-dialog"), search = $("#global-search"), results = $("#search-results");
async function showSearch() {
  if (!dialog.open) dialog.showModal();
  search.focus();
  try { searchData ??= await json("data/search.json"); runSearch(); }
  catch (e) { results.textContent = e.message; }
}
function runSearch() {
  if (!searchData) return;
  results.replaceChildren();
  const terms = search.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
  if (!terms.length) { results.append(el("p","muted","Search track names, chapter text, books or document IDs.")); return; }
  const hits = searchData.map(d => {
    const title = d.title.toLowerCase(), body = d.text.toLowerCase();
    return {d, score: terms.every(t => title.includes(t) || body.includes(t)) ?
      terms.reduce((n,t) => n + (title.includes(t) ? 5 : 1), 0) : 0};
  }).filter(x => x.score).sort((a,b) => b.score - a.score).slice(0,35);
  if (!hits.length) { results.append(el("p","muted","No matching documents.")); return; }
  for (const {d} of hits) {
    const a = anchor(d.route, "", "search-hit");
    a.append(el("small","pill",d.kind), el("strong","",d.title)); results.append(a);
  }
}
$("#search-trigger")?.addEventListener("click", showSearch);
$("#search-close")?.addEventListener("click", () => dialog.close());
search?.addEventListener("input", runSearch);
document.addEventListener("keydown", e => {
  if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") { e.preventDefault(); showSearch(); }
});

function setupReading() {
  const host = $("[data-reading-path]");
  if (!host) return;
  const path = host.dataset.readingPath;
  state.lastReading = {path, at:now()}; save();
  const b = button("", () => {
    state.read = state.read.includes(path) ? state.read.filter(p => p !== path) : [...state.read, path];
    save(); update();
  });
  function update() {
    const done = state.read.includes(path);
    b.textContent = done ? "✓ Marked as read" : "Mark as read";
    b.setAttribute("aria-pressed", String(done));
  }
  update(); host.append(b);
}
setupReading();

function recordLink(r) {
  return "assessments/take.html?id=" + encodeURIComponent(r.bankId) + "&record=" + encodeURIComponent(r.id);
}
function attemptLink(a, bank) {
  return "assessments/take.html?id=" + encodeURIComponent(bank.id) + "&attempt=" + encodeURIComponent(a.id);
}
function makeAttempt(bank) {
  return {id:uid(), bankId:bank.id, version:bank.version, createdAt:now(), updatedAt:now(),
    status:"draft", answers:{}, batch:0};
}
function keep(a) { a.updatedAt = now(); save(); }
function panel(title) {
  const p = el("section","panel"); p.append(el("h2","",title)); return p;
}
function meter(value) {
  const outer = el("div","meter"), inner = el("div","meter-fill");
  inner.style.width = Math.max(0, Math.min(100, value || 0)) + "%"; outer.append(inner); return outer;
}
function goAttempt(bank, a) {
  location.href = root + attemptLink(a, bank);
}
async function assessment() {
  const host = $("#assessment-app"); if (!host) return;
  const params = new URLSearchParams(location.search), id = params.get("id");
  const all = await banks(), bank = all[id];
  if (!bank || bank.archived) { host.replaceChildren(); notice(host,"This assessment is unavailable."); return; }
  const record = params.has("record") ? (await recorded()).find(x => x.id === params.get("record") && x.bankId === id) : null;
  let a = state.attempts.find(x => x.id === params.get("attempt") && x.bankId === id && x.version === bank.version);
  const header = () => {
    const h = el("div","page-heading");
    h.append(el("div","eyebrow",bank.track + " · " + bank.version), el("h1","",bank.title),
      el("p","",bank.batches.flat().length + " questions · " + bank.batches.length + " batches"));
    return h;
  };
  if (params.has("record")) {
    if (!record) { host.replaceChildren(header()); notice(host,"Recorded result not found.","warning"); return; }
    await showResult(host, bank, null, header(), record); return;
  }
  if (!a) {
    host.replaceChildren(header());
    notice(host,"Correct answers earn one point. Wrong and “I don’t know” answers earn zero. Skips remain unassessed. Results appear after finishing.");
    const p = panel("Start or resume");
    p.append(button("Start a new attempt", () => {
      a = makeAttempt(bank); state.attempts.push(a); save(); goAttempt(bank,a);
    }, "button primary"));
    const previous = state.attempts.filter(x => x.bankId === id && x.version === bank.version);
    for (const old of previous) {
      const row = el("div","history-row");
      row.append(el("span","",date(old.createdAt) + " · " + (old.status === "graded" ? "Graded" : "In progress")),
        anchor(attemptLink(old,bank), old.status === "graded" ? "View result →" : "Resume →"));
      p.append(row);
    }
    host.append(p); return;
  }
  try { validateAnswers(bank, a.answers); } catch (e) {
    host.replaceChildren(header()); notice(host,e.message,"warning"); return;
  }
  if (a.status === "graded") { await showResult(host, bank, a, header()); return; }
  let batch = Math.max(0, Math.min(bank.batches.length - 1, Number(a.batch) || 0));
  function render() {
    host.replaceChildren(header());
    const progress = el("div","assessment-progress");
    const label = el("strong","","");
    const count = () => {
      const n = progressCount(bank,a.answers), total = bank.batches.flat().length;
      label.textContent = n + " of " + total + " responses recorded";
      const old = progress.querySelector(".meter"); if (old) old.remove();
      progress.append(meter(100*n/total));
      finish.disabled = n !== total;
    };
    const tabs = el("div","batch-tabs");
    bank.batches.forEach((_,i) => tabs.append(button("Batch " + (i+1), () => {
      batch = i; a.batch = i; keep(a); render();
    }, "chip" + (i === batch ? " selected" : ""))));
    progress.append(label); host.append(progress, tabs);
    notice(host,"Batch " + (batch+1) + " of " + bank.batches.length + " · Responses save automatically in this browser.");
    bank.batches[batch].forEach(q => {
      const field = el("fieldset","question");
      field.append(el("legend","",q.prompt), el("div","question-meta",q.id + " · " + q.competency + " · " + q.stage));
      [...q.options,"I don’t know","Skip"].forEach((option,i) => {
        const value = ["A","B","C","D","IDK","SKIP"][i];
        const row = el("label","choice"), radio = el("input"); radio.type = "radio";
        radio.name = q.id; radio.value = value; radio.checked = a.answers[q.id] === value;
        radio.addEventListener("change", () => { a.answers[q.id] = value; keep(a); count(); });
        row.append(radio, el("span","choice-letter",i < 4 ? value : ""), el("span","",option));
        field.append(row);
      });
      host.append(field);
    });
    const controls = el("div","action-row");
    const prev = button("← Previous batch", () => { batch--; a.batch=batch; keep(a); render(); window.scrollTo(0,0); });
    prev.disabled = batch === 0;
    const next = button("Next batch →", () => { batch++; a.batch=batch; keep(a); render(); window.scrollTo(0,0); });
    next.disabled = batch === bank.batches.length - 1;
    controls.append(prev,next,finish); host.append(controls); count();
  }
  const finish = button("Finish and grade", async () => {
    if (progressCount(bank,a.answers) !== bank.batches.flat().length) return;
    finish.disabled = true;
    try {
      scoreAttempt(bank,(await keys())[bank.id],a.answers);
      a.status = "graded"; a.gradedAt = now(); keep(a);
      await showResult(host,bank,a,header()); window.scrollTo(0,0);
    } catch(e) { finish.disabled = false; notice(host,e.message,"warning"); }
  }, "button primary");
  render();
}
async function showResult(host, bank, a, header, record = null) {
  const result = record ? record.result : scoreAttempt(bank,(await keys())[bank.id],a.answers);
  const t = result.total;
  host.replaceChildren(header);
  if (record) notice(host, "Recorded assessment · " + date(record.date) + (record.form ? " · Form " + record.form : "") + " · Published repository record");
  const summary = panel("Screening result");
  summary.append(el("div","big-score",fmt(t.percent)), el("p","",
    t.correct + " correct · " + t.incorrect + " incorrect, including " + t.idk +
    " “I don’t know” · " + t.skipped + " skipped · " + t.unanswered + " unanswered"));
  summary.append(meter(t.percent),el("p","muted","Raw screening band " + band(t.percent) + " · " +
    t.scored + " scored of " + t.available + " available. This is provisional evidence."));
  host.append(summary);
  const domains = panel("Competencies");
  for (const [name,v] of Object.entries(result.byCompetency)) {
    const row = el("div","score-row");
    row.append(el("strong","",name), el("span","",fmt(v.percent))), row.append(meter(v.percent));
    row.append(el("small","muted",v.correct + "/" + v.scored + " correct · " + v.idk + " unknown · " + v.skipped + " skipped"));
    domains.append(row);
  }
  host.append(domains);
  const review = panel("Answer review");
  for (const item of result.items) {
    const d = el("details","review-item"), status = ["idk", "unknown"].includes(item.outcome) ? "Incorrect · IDK" : item.outcome;
    d.append(el("summary","",item.id + " · " + status), el("p","",
      "Your answer: " + (item.selected ?? "Unanswered") + " · Key: " + item.expected), el("p","",item.explanation));
    review.append(d);
  }
  host.append(review);
  const actions = el("div","action-row");
  if (!record) actions.append(button("Export attempt", () => download(bank.id + "-attempt.json",
    {format:"study-catalog-progress-v1",state:{version:1,attempts:[a],read:[],lastReading:null}})));
  actions.append(anchor("progress/index.html","View assessment history","button secondary"));
  host.append(actions);
}

function mergeImport(records, all) {
  const staged = [];
  const byId = new Map(Object.values(all).filter(b => !b.archived).map(b => [b.id,b]));
  const add = (bank, answers, status = "draft", createdAt = now()) => {
    if (!bank) throw new Error("No matching active assessment version.");
    validateAnswers(bank,answers);
    if (!["draft","graded"].includes(status)) throw new Error("Invalid attempt status.");
    if (status === "graded" && progressCount(bank,answers) !== bank.batches.flat().length) status = "draft";
    const a = makeAttempt(bank); a.answers = {...answers}; a.status = status;
    if (!Number.isNaN(Date.parse(createdAt))) a.createdAt = createdAt;
    staged.push(a);
  };
  const legacy = new Map();
  for (const record of records) {
    if (record.format === "study-catalog-progress-v1" && Array.isArray(record.state?.attempts)) {
      for (const a of record.state.attempts) {
        const bank = byId.get(a.bankId);
        if (!bank || bank.version !== a.version) throw new Error("Unknown bank version.");
        add(bank,a.answers,a.status,a.createdAt);
      }
    } else if ((record.assessment || record.track) && record.version && Array.isArray(record.items)) {
      const bank = [...byId.values()].find(b => b.track === (record.assessment || record.track) && b.version === record.version);
      if (!bank) throw new Error("No matching bank for result record.");
      const answers = Object.fromEntries(record.items.filter(i => (i.selected ?? i.answer) != null).map(i => [i.id,i.selected ?? i.answer]));
      add(bank,answers,"graded",record.createdAt || now());
    } else if (record.assessment && record.version && record.answers) {
      const bank = [...byId.values()].find(b => b.track === record.assessment && b.version === record.version);
      if (!bank) throw new Error("No matching bank for batch record.");
      validateAnswers(bank,record.answers);
      const entry = legacy.get(bank.id) || {bank,answers:{}};
      for (const [id,v] of Object.entries(record.answers)) {
        if (entry.answers[id] && entry.answers[id] !== v) throw new Error("Conflicting batch answers.");
        entry.answers[id] = v;
      }
      legacy.set(bank.id,entry);
    } else throw new Error("Unrecognized JSON record.");
  }
  for (const {bank,answers} of legacy.values()) add(bank,answers);
  const hasReading = records.some(r => r.format === "study-catalog-progress-v1" && Array.isArray(r.state?.read) && r.state.read.length);
  if (!staged.length && !hasReading) throw new Error("No attempts or reading progress found.");
  state.attempts.push(...staged);
  for (const r of records) if (r.format === "study-catalog-progress-v1" && Array.isArray(r.state?.read)) {
    const safe = r.state.read.filter(p => typeof p === "string" && /^read\/learning\/[a-zA-Z0-9_./-]+\.html$/.test(p) && !p.includes(".."));
    state.read = [...new Set([...state.read,...safe])];
  }
  save(); return staged.length;
}
async function progress() {
  const host = $("#progress-app"); if (!host) return;
  const all = await banks(), allKeys = await keys(), reports = await recorded();
  function render() {
    host.replaceChildren();
    const controls = el("div","action-row");
    controls.append(button("Export all progress",exportAll,"button primary"));
    const label = el("label","button secondary file-label","Import JSON");
    const input = el("input"); input.type="file"; input.accept=".json,application/json"; input.multiple=true;
    input.addEventListener("change",async () => {
      try {
        const records = await Promise.all([...input.files].map(async f => JSON.parse(await f.text())));
        const n = mergeImport(records,all); render(); notice(host,n + " attempt(s) imported.");
      } catch(e) { notice(host,e.message,"warning"); }
    });
    label.append(input); controls.append(label); host.append(controls);
    const stats = el("div","metrics local-metrics");
    for (const [label,value] of [["Recorded results",reports.length],["Browser attempts",state.attempts.length],["Documents read",state.read.length]]) {
      const m=el("div","metric"); m.append(el("span","",label),el("strong","",String(value))); stats.append(m);
    }
    host.append(stats);
    progressAnalysis(host,all,allKeys,reports);
    const saved = panel("Recorded assessment results");
    if (!reports.length) saved.append(el("p","muted","No completed repository assessments are recorded yet."));
    for (const report of reports) {
      const bank = all[report.bankId], t = report.result.total, row = el("div","history-row");
      row.append(anchor(recordLink(report), bank.track + " · " + bank.title + " · View result →"),
        el("span","muted",fmt(t.percent) + " · " + t.correct + "/" + t.scored + " · " + date(report.date)));
      saved.append(row);
    }
    host.append(saved);
    const p = panel("Browser attempt history");
    if (!state.attempts.length) p.append(el("p","muted","No attempts saved in this browser. Import previous batch records or start an assessment."));
    for (const a of [...state.attempts].reverse()) {
      const bank = all[a.bankId]; if (!bank || bank.version !== a.version) continue;
      let value = "In progress";
      if (a.status === "graded") {
        try { value = fmt(scoreAttempt(bank,allKeys[bank.id],a.answers).total.percent) + " · Graded"; } catch {}
      }
      const row=el("div","history-row");
      row.append(anchor(attemptLink(a,bank),bank.track + " · " + bank.title),
        el("span","muted",value + " · " + date(a.createdAt)),
        button("Delete", () => {
          if (confirm("Delete this local attempt?")) { state.attempts=state.attempts.filter(x => x.id !== a.id); save(); render(); }
        }, "text-button"));
      p.append(row);
    }
    host.append(p);
    const reading = panel("Reading progress");
    if (!state.read.length) reading.append(el("p","muted","Open a reading document and select Mark as read."));
    for (const path of state.read) reading.append(anchor(path,"Read · " + path.split("/").pop().replace(".html","").replaceAll("-"," "),"resource-link"));
    host.append(reading);
  }
  render();
}
function setupHome() {
  const host = $("[data-home-progress]"); if (!host) return;
  const draft = [...state.attempts].reverse().find(a => a.status === "draft");
  if (state.lastReading?.path && /^read\/learning\/[a-zA-Z0-9_./-]+\.html$/.test(state.lastReading.path) && !state.lastReading.path.includes("..")) {
    const p = panel("Continue reading");
    p.append(anchor(state.lastReading.path, "Return to your last document →", "resource-link"));
    host.append(p);
  }
  if (draft) banks().then(all => {
    const bank = all[draft.bankId];
    if (!bank || bank.version !== draft.version) return;
    const p = panel("Resume assessment");
    p.append(el("p","muted",bank.track + " · " + bank.title),
      anchor(attemptLink(draft,bank),"Continue attempt →","button secondary")); host.append(p);
  }).catch(() => {});
}

function trendChart(points) {
  const ns = "http://www.w3.org/2000/svg";
  const make = (tag, attrs = {}, text = "") => {
    const n = document.createElementNS(ns,tag);
    for (const [k,v] of Object.entries(attrs)) n.setAttribute(k,String(v));
    if (text) n.textContent = text;
    return n;
  };
  const svg = make("svg",{viewBox:"0 0 520 180",role:"img","aria-label":"Screening scores across comparable attempts",class:"trend-chart"});
  for (const value of [0,25,50,75,100]) {
    const y = 145 - value * 1.2;
    svg.append(make("line",{x1:38,x2:505,y1:y,y2:y,class:"gridline"}),
      make("text",{x:31,y:y+4,"text-anchor":"end"},String(value)));
  }
  const firstTime = Date.parse(points[0].at), lastTime = Date.parse(points.at(-1).at);
  const xy = points.map(p => [
    firstTime === lastTime ? 270 : 38 + 467 * (Date.parse(p.at) - firstTime) / (lastTime - firstTime),
    145 - p.percent * 1.2
  ]);
  if (xy.length > 1) svg.append(make("polyline",{points:xy.map(p => p.join(",")).join(" "),class:"trend-line"}));
  xy.forEach(([x,y],i) => {
    const dot=make("circle",{cx:x,cy:y,r:4,class:"trend-dot"});
    dot.append(make("title",{},date(points[i].at) + " · " + fmt(points[i].percent))); svg.append(dot);
  });
  if (firstTime !== lastTime) {
    svg.append(make("text",{x:38,y:167},date(points[0].at)),
      make("text",{x:505,y:167,"text-anchor":"end"},date(points.at(-1).at)));
  } else svg.append(make("text",{x:270,y:167,"text-anchor":"middle"},date(points[0].at)));
  return svg;
}

function progressAnalysis(host, all, allKeys, reports, attempts = state.attempts) {
  const entries = reports.map(r => ({bankId:r.bankId, at:r.date, score:r.result, label:"Repository record", href:recordLink(r)}));
  for (const a of attempts) {
    if (a.status !== "graded" || all[a.bankId]?.version !== a.version) continue;
    entries.push({bankId:a.bankId, at:a.gradedAt || a.updatedAt || a.createdAt,
      score:scoreAttempt(all[a.bankId],allKeys[a.bankId],a.answers), label:"Browser attempt", href:attemptLink(a,all[a.bankId])});
  }
  if (!entries.length) return;
  const groups = new Map();
  for (const entry of entries) {
    if (!groups.has(entry.bankId)) groups.set(entry.bankId,[]);
    groups.get(entry.bankId).push(entry);
  }
  if (groups.size > 1) {
    const timeline = panel("Assessment timeline");
    timeline.append(el("p","muted","Results in date order across assessments. Scores from different assessments or versions are not directly comparable."));
    const {dated, undated} = splitTimeline(entries);
    for (const e of [...dated, ...undated]) {
      const b = all[e.bankId], t = e.score.total, row = el("div","history-row");
      row.append(anchor(e.href, date(e.at) + " · " + b.track + " · " + b.title + " · " + b.version + " →"),
        el("span","muted",fmt(t.percent) + " · " + t.correct + "/" + t.scored + " correct"));
      timeline.append(row);
    }
    host.append(timeline);
  }
  const p = panel("Assessment trajectory");
  p.append(el("p","muted","Compare results from the same assessment and version. Undated results remain listed but cannot be placed on a timeline. Scores are provisional screening evidence."));
  const select = el("select","history-select"); select.setAttribute("aria-label","Assessment history");
  for (const [id] of groups) {
    const b=all[id], opt=el("option","",b.track + " · " + b.title + " · " + b.version);
    opt.value=id; select.append(opt);
  }
  const chart=el("div"); p.append(select,chart);
  function draw() {
    const results=groups.get(select.value);
    const {dated, undated} = splitTimeline(results);
    const points=dated.filter(e => e.score.total.percent !== null).map(e => ({at:e.at,percent:e.score.total.percent}));
    chart.replaceChildren();
    if (points.length) chart.append(trendChart(points));
    else chart.append(el("p","muted","No dated scored attempts to plot yet."));
    for (const e of [...dated, ...undated]) {
      const t=e.score.total, row=el("div","history-row");
      row.append(anchor(e.href, date(e.at) + " · " + e.label + " →"),
        el("span","muted",fmt(t.percent) + " · " + t.correct + "/" + t.scored + " correct"));
      chart.append(row);
    }
  }
  select.addEventListener("change",draw); draw(); host.append(p);
}

async function trackProgress() {
  const host = $("[data-track-progress]"); if (!host) return;
  const [all, reports, allKeys] = await Promise.all([banks(), recorded(), keys()]);
  const match = reports.filter(r => all[r.bankId]?.track === host.dataset.trackProgress);
  const local = state.attempts.filter(a => all[a.bankId]?.track === host.dataset.trackProgress && a.version === all[a.bankId]?.version && a.status === "graded");
  if (!match.length && !local.length) return;
  const p = panel("Assessment results");
  for (const r of match) p.append(anchor(recordLink(r),date(r.date) + " · " + fmt(r.result.total.percent) + " · Review recorded result →","resource-link"));
  if (local.length) p.append(anchor("progress/index.html","View browser attempts and trajectory →","resource-link"));
  host.append(p);
  progressAnalysis(host, all, allKeys, match, local);
}

function codeCopy() {
  for (const pre of document.querySelectorAll(".prose pre")) {
    const b = button("Copy", async () => {
      try { await navigator.clipboard.writeText(pre.querySelector("code")?.textContent || pre.textContent); b.textContent="Copied"; }
      catch { b.textContent="Copy unavailable"; }
      setTimeout(() => b.textContent="Copy",1600);
    },"code-copy");
    pre.append(b);
  }
}
codeCopy();
setupHome();
for (const task of [assessment,progress,trackProgress]) {
  task().catch(e => {
    const host = $("#assessment-app") || $("#progress-app") || $("[data-track-progress]");
    if (host) notice(host,e.message,"warning");
  });
}

