/* Command Center : l'essentiel des trois sites sur une page. Aucune donnée envoyée : pays, produits et blocs restent dans le navigateur. */
'use strict';
const $ = (s, el = document) => el.querySelector(s), $$ = (s, el = document) => [...el.querySelectorAll(s)];
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
const fmt = n => Number(n || 0).toLocaleString('en-GB'), http = u => /^https?:/.test(u || '') ? u : '#';
const EW = 'https://exploitwatch.net/', AI = 'https://aithreatwatch.net/';
const store = {get(k, d) { try { return JSON.parse(localStorage.getItem('cc_' + k)) ?? d; } catch (e) { return d; } }, set(k, v) { try { localStorage.setItem('cc_' + k, JSON.stringify(v)); } catch (e) {} }};
const ROLE = {used: 'AI used by attackers', target: 'AI attacked', suspected: 'AI role suspected'};
let S = {}, HOME = store.get('country', ''), stack = store.get('stack', []), off = new Set(store.get('off', []));
if (!Array.isArray(stack)) stack = [];

/* visite précédente : une page rechargée dans la demi-heure ne remet pas les nouveautés à zéro */
const SINCE = (() => { const now = Date.now(), v = store.get('visit', {}); const prev = v.last && now - v.last > 18e5 ? v.last : v.prev || null; store.set('visit', {prev, last: now}); return prev; })();

const cname = c => { try { return new Intl.DisplayNames(['en'], {type: 'region'}).of(c) || c; } catch (e) { return c; } };
const ms = (d, day) => Date.parse(d.t0 + 'T00:00Z') + day * 864e5;
const ago = t => { const m = Math.max(0, Math.round((Date.now() - t) / 6e4)); return m < 60 ? `${m} min ago` : m < 1440 ? `${Math.round(m / 60)} h ago` : `${Math.round(m / 1440)} d ago`; };
const date = t => new Date(t).toLocaleDateString('en-GB', {day: '2-digit', month: 'short', timeZone: 'UTC'});
const none = t => `<p class="empty">${t}</p>`, down = none('Data unavailable right now. The next hourly update will retry.');
const cvss = v => v ? `<b class="cv ${v >= 9 ? 'c' : v >= 7 ? 'h' : 'm'}">${Number(v).toFixed(1)}</b>` : '<b class="cv">–</b>';
const row = (left, href, title, sub, right = '') => `<div class="it">${left}<div><a href="${esc(http(href))}" target="_blank" rel="noopener">${esc(title)}</a>${sub ? `<small>${sub}</small>` : ''}</div>${right}</div>`;
const put = (id, html) => { $('#' + id + ' .body').innerHTML = html; };
const cveUrl = c => EW + '?cve=' + encodeURIComponent(c);
const kev = () => [...((S.dash || {}).kev || [])].sort((a, b) => b[0] - a[0]);
const flaw = k => row(cvss(k[5]), cveUrl(k[3]), k[3], `${esc(k[1])} ${esc(k[4])}${k[2] ? ' · <em>used by ransomware</em>' : ''}`, `<time>${date(ms(S.dash, k[0]))}</time>`);

function level() {
  const t = ((S.ew || {}).threat || {}).world; if (!t) return put('b-level', down);
  const L = {high: ['High', 'var(--red)'], elevated: ['Elevated', 'var(--amber)'], moderate: ['Moderate', '#3fb950']}[t.level] || ['Unknown', 'var(--muted)'];
  const d = t.trend ? t.trend.new_7d - t.trend.prev_7d : null;
  put('b-level', `<p class="lvl" style="--c:${L[1]}">${L[0]}</p>${t.why && t.why.length ? `<ul>${t.why.map(x => `<li>${esc(x)}</li>`).join('')}</ul>` : ''}
    ${d === null ? '' : `<p class="note">${fmt(t.trend.new_7d)} new incident reports in 7 days, ${d > 0 ? '▲ ' + fmt(d) + ' more' : d < 0 ? '▼ ' + fmt(-d) + ' fewer' : 'the same number'} than the 7 days before.</p>`}`);
}
function news() {
  const from = SINCE || (Date.parse((S.ew || {}).generated) || Date.now()) - 864e5,   /* première visite : 24 h avant l'heure des données */
     n = (d, rows, f = () => true, whole) => d && rows ? rows.filter(r => f(r) && (whole ? ms(d, r[0]) >= Math.floor(from / 864e5) * 864e5 : ms(d, r[0]) > from)).length : null;
  const c = [[n(S.dash, (S.dash || {}).inc), 'attacks reported', EW + '#incidents'], [n(S.dash, (S.dash || {}).kev, undefined, true), 'exploited flaws', EW + '#exploited'],
    [n(S.dash, (S.dash || {}).rw), 'ransomware claims', EW + '#ransomware'], [n(S.aid, (S.aid || {}).ai, r => r[2] === 'attack'), 'AI-driven attacks', AI + '#news']];
  put('b-new', `<p class="note">${SINCE ? `Your last visit: ${new Date(SINCE).toLocaleString('en-GB', {day: '2-digit', month: 'short', hour: '2-digit', minute: '2-digit'})}.` : 'First visit on this browser: the last 24 hours are shown.'}</p>
    <div class="four">${c.map(([v, l, u]) => `<a href="${u}" target="_blank" rel="noopener"><b>${v === null ? '–' : fmt(v)}</b><span>${l}</span></a>`).join('')}</div>`);
}
function vulns() { const k = kev().slice(0, 7); put('b-cve', !S.dash ? down : k.map(flaw).join('')); }
function groups() {
  if (!S.dash) return put('b-rw', down);
  const now = S.dash.nowd, c = {}, p = {}; S.dash.rw.forEach(r => { const a = now - r[0]; if (a <= 30) c[r[2]] = (c[r[2]] || 0) + 1; else if (a <= 60) p[r[2]] = (p[r[2]] || 0) + 1; });
  const top = Object.entries(c).sort((a, b) => b[1] - a[1]).slice(0, 7), m = top.length ? top[0][1] : 1;
  put('b-rw', top.length ? top.map(([g, n]) => { const d = n - (p[g] || 0); return `<a class="gr" href="${EW}group/compare.html?a=${encodeURIComponent(g)}" target="_blank" rel="noopener" title="Compare ${esc(g)} with another group"><span>${esc(g)}</span><i style="width:${n / m * 100}%"></i><b>${fmt(n)}</b><small>${p[g] ? (d > 0 ? '▲ ' + d : d < 0 ? '▼ ' + -d : '=') : 'new'}</small></a>`; }).join('') : none('No claim in 30 days.'));
}
function ai() {
  const l = ((S.ai || {}).attacks || {}).world; if (!l) return put('b-ai', down);
  put('b-ai', l.length ? l.slice(0, 5).map(x => row('', x.link, x.title, [ROLE[x.role], (x.cc || []).map(cname).join(', ')].filter(Boolean).map(esc).join(' · '), `<time>${date(Date.parse(x.date))}</time>`)).join('') : none('No AI-driven attack reported in 14 days.'));
}
function country() {
  const sel = $('#cc-country'); if (!S.dash) return $('#b-country .body').innerHTML = down;
  if (sel.options.length < 2) { sel.insertAdjacentHTML('beforeend', Object.keys({...S.dash.cc, ...((S.ew || {}).map || {})}).filter(c => /^[A-Z]{2}$/.test(c)).map(c => [c, cname(c)]).sort((a, b) => a[1].localeCompare(b[1])).map(([c, n]) => `<option value="${c}">${esc(n)}</option>`).join('')); }
  sel.value = HOME; if (sel.value !== HOME) { sel.value = ''; }
  if (!HOME) return put('b-country', none('Choose your country above.'));
  const has = r => (' ' + r[1] + ' ').includes(' ' + HOME + ' '), lim = S.dash.nowd - 30, m = ((S.ew || {}).map || {})[HOME] || {};
  const inc = S.dash.inc.filter(r => r[0] >= lim && has(r)).length, rw = S.dash.rw.filter(r => r[0] >= lim && has(r)).length, a = S.aid ? S.aid.ai.filter(r => r[2] === 'attack' && r[0] >= S.aid.nowd - 30 && has(r)).length : null;
  const last = ((S.list || {}).items || []).filter(has).sort((x, y) => y[0] - x[0]).slice(0, 4);
  put('b-country', `<div class="four">${[[fmt(inc), 'attacks reported'], [fmt(rw), 'ransomware claims'], [a === null ? '–' : fmt(a), 'AI-driven attacks'], [m.web != null ? m.web.toFixed(2) + ' %' : '–', 'of world web attacks']].map(([v, l]) => `<div><b>${v}</b><span>${l}</span></div>`).join('')}</div><p class="note">Last 30 days.</p>
    ${last.map(r => row('', r[4], r[3], '', `<time>${date(ms(S.list, r[0]))}</time>`)).join('') || none(S.list ? 'No attack reported in 30 days.' : 'Loading the latest attacks…')}
    <a class="lk" href="country.html?c=${HOME}">Full page for ${esc(cname(HOME))} →</a>`);
}
const norm = s => String(s).toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
const hit = (q, text) => (' ' + norm(text) + ' ').includes(' ' + norm(q) + ' ');   // mots entiers : « HP » ne trouve pas « PHP »
function mine() {
  $('#cc-chips').innerHTML = stack.map((p, i) => `<button type="button" data-i="${i}" title="Remove ${esc(p)}">${esc(p)} ✕</button>`).join('');
  if (!S.dash) return put('b-stack', down);
  if (!stack.length) return put('b-stack', none('Add the products you use, for example Fortinet, Exchange or Citrix.'));
  const k = kev().filter(r => stack.some(p => hit(p, r[1] + ' ' + r[4])));
  const quiet = stack.filter(p => !k.some(r => hit(p, r[1] + ' ' + r[4])));
  put('b-stack', `${k.length ? `<p class="note"><b>${fmt(k.length)}</b> flaw${k.length > 1 ? 's' : ''} in your products added to the exploited list in 90 days.</p>` + k.slice(0, 7).map(flaw).join('') + (k.length > 7 ? `<p class="note">The 7 most recent are shown.</p>` : '') : ''}
    ${quiet.length ? `<p class="note">Nothing in 90 days for: ${quiet.map(esc).join(', ')}. This covers exploited flaws only, not every flaw.</p>` : ''}`);
}
const short = t => { const l = String(t || '').split(', '); return l.length > 3 ? l.slice(0, 3).join(', ') + ` +${l.length - 3}` : l.join(', '); };
function alerts() {
  const l = S.al && S.al.items; if (!l) return put('b-alerts', down);
  put('b-alerts', l.length ? l.slice(0, 7).map(x => row(`<i class="dot ${esc(x.level)}" title="${esc(x.level)}"></i>`, x.url, x.title, esc(short(x.text)), `<time>${ago(Date.parse(x.first))}</time>`)).join('') : none('No active alert.'));
}
const BLOCKS = {'b-level': level, 'b-new': news, 'b-alerts': alerts, 'b-cve': vulns, 'b-rw': groups, 'b-ai': ai, 'b-country': country, 'b-stack': mine};
function render() { for (const f of Object.values(BLOCKS)) { try { f(); } catch (e) { console.error(f.name, e); } }
  const t = Date.parse((S.ew || {}).generated || ''), u = $('#upd'); u.textContent = t ? 'Updated ' + ago(t) : 'Data unavailable'; u.classList.toggle('late', !t || Date.now() - t > 108e5); }

const get = u => fetch(u, {cache: 'no-cache'}).then(r => { if (!r.ok) throw Error(r.status); return r.json(); }).catch(() => null);
async function load() {
  const [ew, aiS, dash, aid, al] = await Promise.all([get(EW + 'summary.json'), get(AI + 'summary.json'), get(EW + 'dash.json'), get(AI + 'dash.json'), get(EW + 'alerts.json')]);
  S = {ew: ew || S.ew, ai: aiS || S.ai, dash: dash || S.dash, aid: aid || S.aid, al: al || S.al, list: S.list}; render();
  const list = await get(EW + 'dash_list.json'); if (list) { S.list = list; country(); }
}

/* réglages */
$('#cc-country').onchange = e => { HOME = e.target.value; store.set('country', HOME); country(); };
$('#cc-add').onsubmit = e => { e.preventDefault(); const i = $('#cc-prod'); i.value.split(',').map(s => s.trim().slice(0, 40)).filter(norm).forEach(p => { if (stack.length < 30 && !stack.some(x => norm(x) === norm(p))) stack.push(p); }); i.value = ''; store.set('stack', stack); mine(); };
$('#cc-chips').onclick = e => { const b = e.target.closest('button'); if (b) { stack.splice(+b.dataset.i, 1); store.set('stack', stack); mine(); } };
const show = () => $$('.p[id]').forEach(p => { p.hidden = off.has(p.id); });
$('#cc-blocks').innerHTML = $$('.p[id]').map(p => `<label><input type="checkbox" value="${p.id}"${off.has(p.id) ? '' : ' checked'}> ${esc($('h2', p).textContent)}</label>`).join('');
$('#cc-blocks').onchange = e => { e.target.checked ? off.delete(e.target.value) : off.add(e.target.value); store.set('off', [...off]); show(); };
$('#tv').onclick = () => { if (document.fullscreenElement) document.exitFullscreen(); else if (document.documentElement.requestFullscreen) document.documentElement.requestFullscreen().catch(() => {}); };
show(); load(); setInterval(load, 3e5);
if (!HOME) fetch('/cdn-cgi/trace', {cache: 'no-store'}).then(r => r.ok ? r.text() : '').then(t => { const c = (/^loc=([A-Z]{2})$/m.exec(t) || [])[1]; if (c && c !== 'XX' && !HOME) { HOME = c; if (S.dash) country(); } }).catch(() => {});
