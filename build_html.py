#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Генерация страницы-таблицы истории раздач: history.json → index.html (тёмная тема сайта)."""
import json

BASE = "/data/.hermes/work/epic-history"
data = json.load(open(BASE + "/history.json", encoding="utf-8"))
for r in data:
    r["y"] = int(r["d"][:4])

TEMPLATE = r"""<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Эпические раздачи — история бесплатных игр Epic Games Store с 2018 года</title>
<meta name="description" content="Все бесплатные игры Epic Games Store с декабря 2018 года: даты, названия, ссылки.">
<meta property="og:title" content="Вся история раздач Epic Games Store">
<meta property="og:description" content="562 записи о бесплатных раздачах с декабря 2018 года — с поиском и фильтром по годам.">
<meta property="og:type" content="website">
<style>
@font-face{font-family:'Manrope';font-style:normal;font-weight:400 800;font-display:swap;
  src:url('fonts/Manrope-cyrillic.woff2') format('woff2');
  unicode-range:U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116}
@font-face{font-family:'Manrope';font-style:normal;font-weight:400 800;font-display:swap;
  src:url('fonts/Manrope-latin.woff2') format('woff2');
  unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:'Playfair Display';font-style:normal;font-weight:700;font-display:swap;
  src:url('fonts/PlayfairDisplay-cyrillic.woff2') format('woff2');
  unicode-range:U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116}
@font-face{font-family:'Playfair Display';font-style:normal;font-weight:700;font-display:swap;
  src:url('fonts/PlayfairDisplay-latin.woff2') format('woff2');
  unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:'Playfair Display';font-style:italic;font-weight:700;font-display:swap;
  src:url('fonts/PlayfairDisplay-italic-cyrillic.woff2') format('woff2');
  unicode-range:U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116}
:root{
  --bg:#07090a; --ink:#ece8da; --dim:#9aa093; --line:rgba(236,232,218,.13);
  --gold:#e2b85c; --gold-soft:rgba(226,184,92,.16);
  --serif:'Playfair Display',Georgia,'Times New Roman',serif;
  --sans:'Manrope',-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Arial,sans-serif;
}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:var(--bg);color:var(--ink)}
body{font-family:var(--sans);font-size:16px;line-height:1.5;min-height:100vh;
  background:
   radial-gradient(1100px 520px at 50% -160px, rgba(226,184,92,.13), transparent 70%),
   var(--bg);}
a{color:inherit}
.wrap{max-width:980px;margin:0 auto;padding:28px 20px 60px}
.top{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:34px;font-size:14px;color:var(--dim)}
.top a{text-decoration:none;color:var(--dim)}
.top a:hover{color:var(--ink)}
.eyebrow{letter-spacing:.14em;text-transform:uppercase;font-size:11px;color:var(--gold);margin:0 0 12px}
h1{font-family:var(--serif);font-weight:700;font-size:clamp(30px,5vw,46px);line-height:1.08;margin:0 0 12px}
h1 em{font-style:italic;color:var(--gold)}
.lead{color:var(--dim);max-width:640px;margin:0 0 26px}
.stats{display:flex;gap:22px;flex-wrap:wrap;margin:0 0 26px;color:var(--dim);font-size:14px}
.stats b{color:var(--ink);font-weight:700}
.controls{position:sticky;top:0;z-index:5;background:linear-gradient(180deg,var(--bg) 70%,rgba(7,9,10,0));padding:10px 0 14px;display:flex;flex-direction:column;gap:10px}
.search{display:flex;align-items:center;gap:10px;background:rgba(255,255,255,.04);border:1px solid var(--line);border-radius:14px;padding:0 14px}
.search input{flex:1;background:none;border:0;outline:0;color:var(--ink);font-family:var(--sans);font-size:16px;padding:13px 0}
.search input::placeholder{color:var(--dim)}
.search svg{flex:none;opacity:.55}
.chips{display:flex;gap:8px;flex-wrap:wrap}
.chip{border:1px solid var(--line);background:none;color:var(--dim);border-radius:999px;padding:6px 13px;font-family:var(--sans);font-size:13px;cursor:pointer}
.chip:hover{color:var(--ink);border-color:rgba(236,232,218,.3)}
.chip.on{background:var(--gold);color:#191308;border-color:var(--gold);font-weight:700}
.count{color:var(--dim);font-size:13px;margin:2px 0 8px}
.year{margin:26px 0 6px;font-family:var(--serif);font-weight:700;font-size:22px;display:flex;align-items:baseline;gap:10px}
.year small{font-family:var(--sans);font-weight:500;font-size:12px;color:var(--dim);letter-spacing:.04em}
.row{display:flex;gap:14px;align-items:baseline;padding:10px 0;border-bottom:1px solid var(--line);text-decoration:none}
.row:hover .t{color:var(--gold)}
.d{flex:none;width:120px;color:var(--dim);font-size:13px;font-variant-numeric:tabular-nums;white-space:nowrap}
.t{flex:1;min-width:0}
.t a{text-decoration:none}
.t a:after{content:" ↗";color:var(--gold);opacity:.7;font-size:.8em}
.t .plain:after{content:""}
.empty{display:none;padding:30px 0;color:var(--dim)}
.foot{margin-top:44px;color:var(--dim);font-size:13px;border-top:1px solid var(--line);padding-top:16px}
.foot a{color:var(--gold);text-decoration:none}
@media(max-width:560px){
  .wrap{padding:20px 14px 44px}
  .d{width:90px;font-size:12px}
  .row{padding:9px 0}
}
</style>
</head>
<body>
<div class="wrap">
  <div class="top">
    <a href="https://t.me/EpicRazdachiBot">Эпические раздачи</a>
    <span>Epic Games Store · бот @EpicRazdachiBot</span>
  </div>
  <p class="eyebrow">бесплатные раздачи</p>
  <h1>Вся история раздач <em>Epic Games Store</em></h1>
  <p class="lead">Каждая игра, которую Epic когда-либо отдавал бесплатно, — с декабря 2018 года по сегодняшний день. Поиск по названию и годы.</p>
  <div class="stats">
    <span><b id="total">0</b> записей о раздачах</span>
    <span>с <b>декабря 2018</b></span>
    <span>обновляется вручную по списку PC Gamer</span>
  </div>

  <div class="controls">
    <label class="search">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.6-3.6"/></svg>
      <input id="q" type="search" placeholder="Найти игру…" autocomplete="off">
    </label>
    <div class="chips" id="chips"></div>
  </div>
  <p class="count" id="count"></p>
  <main id="list"></main>
  <p class="empty" id="empty">Ничего не нашлось — попробуй другое слово или год.</p>

  <p class="foot">Источник списка: <a href="https://www.pcgamer.com/epic-games-store-free-games-list/" target="_blank" rel="noopener">PC Gamer</a>.
  Ссылки на игры — Epic Games Store. Страница собрана вручную и обновляется по мере выхода новых раздач.</p>
</div>
<script>
const DATA = __DATA__;
const MON = ['янв','фев','мар','апр','май','июн','июл','авг','сен','окт','ноя','дек'];
function fmt(r){
  const [y1,m1,d1] = r.d.split('-').map(Number);
  if(!r.e) return `${d1} ${MON[m1-1]}`;
  const [y2,m2,d2] = r.e.split('-').map(Number);
  if (y1 === y2 && m1 === m2) return `${d1}–${d2} ${MON[m1-1]}`;
  if (y1 === y2) return `${d1} ${MON[m1-1]} – ${d2} ${MON[m2-1]}`;
  return `${d1} ${MON[m1-1]} ${y1} – ${d2} ${MON[m2-1]} ${y2}`;
}
const years = [...new Set(DATA.map(r=>r.y))].sort((a,b)=>b-a);
let curYear = null;

const chips = document.getElementById('chips');
const mk = (label, val) => {
  const b = document.createElement('button');
  b.className = 'chip' + (val===null ? ' on' : '');
  b.textContent = label;
  b.onclick = () => { curYear = val;
    [...chips.children].forEach(c=>c.classList.toggle('on', c.dataset.y === String(val)));
    render(); };
  b.dataset.y = String(val);
  return b;
};
chips.appendChild(mk('Все годы', null));
years.forEach(y => chips.appendChild(mk(String(y), y)));

document.getElementById('total').textContent = DATA.length;

function esc(s){return s.replace(/[&<>"]/g, c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));}

function render(){
  const q = document.getElementById('q').value.trim().toLowerCase();
  const list = document.getElementById('list');
  const rows = DATA.filter(r =>
    (curYear === null || r.y === curYear) &&
    (!q || r.t.toLowerCase().includes(q)));
  document.getElementById('count').textContent =
    (q || curYear!==null) ? `найдено: ${rows.length} из ${DATA.length}` : `всего: ${DATA.length} записей`;
  document.getElementById('empty').style.display = rows.length ? 'none' : 'block';
  let html = '', yNow = null;
  for (const r of rows){
    if (r.y !== yNow){ if (yNow!==null) html += '</div>';
      yNow = r.y;
      html += `<h2 class="year">${r.y} <small>${DATA.filter(x=>x.y===r.y).length} шт.</small></h2><div>`; }
    const date = fmt(r);
    const t = esc(r.t);
    const title = r.u ? `<a href="${r.u}" target="_blank" rel="noopener">${t}</a>` : `<span class="plain">${t}</span>`;
    html += `<div class="row"><span class="d">${date}</span><span class="t">${title}</span></div>`;
  }
  if (yNow!==null) html += '</div>';
  list.innerHTML = html;
}
document.getElementById('q').addEventListener('input', render);
render();
</script>
</body>
</html>
"""

html = TEMPLATE.replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")))
open(BASE + "/index.html", "w", encoding="utf-8").write(html)
print("index.html:", len(html) // 1024, "КБ")
