/* dashboards.html : l'onglet choisi (?d=ew|ai|ch) règle la page avant dash.js */
'use strict';
{
const T={
ew:{h:'Cyber attacks worldwide',s:'Attacks, ransomware, exploited flaws and data breaches',base:'https://exploitwatch.net/',list:'dash_list.json'},
ai:{h:'AI threats',s:'Attacks with AI, attacks on AI, and where they happen',base:'https://aithreatwatch.net/',list:'dash_list.json'},
ch:{h:'Cyber attacks in Switzerland',s:'Attacks by canton, ransomware and web-attack pressure',base:'https://exploitwatch.net/',list:'dash_list_ch.json'}};
const q=new URLSearchParams(location.search).get('d'),k=Object.hasOwn(T,q)?q:'ew',t=T[k],b=document.body.dataset;
b.site=b.tab=k;b.base=t.base;b.list=t.list;
document.querySelector('h1').textContent=t.h;document.querySelector('#sub').textContent=t.s;
document.title=t.h+' | The Threat Watch';
if(k==='ch')document.querySelector('#you').remove();
document.querySelectorAll('.tabs a').forEach(a=>{
  if(a.dataset.t===k)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');
  /* la période choisie suit d'un onglet à l'autre */
  a.addEventListener('click',()=>{const d=new URLSearchParams(location.search).get('days');a.href='dashboards.html?d='+a.dataset.t+(d?'&days='+d:'')});
});
}
