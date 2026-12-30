/* État des cinq sites, vérifié dans le navigateur : la date des données compte, pas seulement la réponse du serveur. */
(() => {
  const S = [['ExploitWatch', 'https://exploitwatch.net/summary.json', 2], ['Swiss Threat Watch (figures)', 'https://exploitwatch.net/swiss.json', 2], ['AI Threat Watch', 'https://aithreatwatch.net/summary.json', 3],
    ['The Threat Watch (this portal)', 'https://thethreatwatch.com/robots.txt', 0], ['Swiss Threat Watch (pages)', 'https://swissthreatwatch.ch/robots.txt', 0], ['CyberLabX', 'https://cyberlabx.ch/robots.txt', 0]];
  const cell = 'style="padding:9px 6px;border-bottom:1px solid var(--line);vertical-align:top"', col = {ok: '#3fb950', late: '#d29922', no: '#f85149'};
  async function one([name, url, max]) {
    try {
      const r = await fetch(url, {cache: 'no-store', signal: AbortSignal.timeout(20000)});
      if (!r.ok) return [name, 'no', 'No answer', `error ${r.status}`];
      if (!max) return [name, 'ok', 'Online', 'no live figures on these pages'];
      const t = new Date((await r.json()).generated), h = (Date.now() - t) / 36e5;
      if (isNaN(h)) return [name, 'late', 'Date not readable', '–'];
      return [name, h > max ? 'late' : 'ok', h > max ? 'Late' : 'Up to date', `${t.toLocaleString('en-GB', {dateStyle: 'medium', timeStyle: 'short'})} (${h < 1 ? Math.max(0, Math.round(h * 60)) + ' min' : h.toFixed(1) + ' h'} ago)`];
    } catch (e) { return [name, 'no', 'No answer', '–']; }
  }
  async function run() {
    const rows = await Promise.all(S.map(one));
    document.getElementById('st').innerHTML = rows.map(([n, k, t, d]) => `<tr><td ${cell}>${n}</td><td ${cell}><b style="color:${col[k]}">● ${t}</b></td><td ${cell}>${d}</td></tr>`).join('');
    document.getElementById('at').textContent = 'Checked at ' + new Date().toLocaleTimeString('en-GB') + ', your local time.';
  }
  run(); setInterval(run, 300000);
})();
