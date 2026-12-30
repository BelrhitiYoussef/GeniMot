// Prénom et nom, série de jours (streak), un seul essai par quiz et classement cumulé
(() => {
"use strict";
const URL_CLASSEMENT = "https://script.google.com/macros/s/AKfycbyUhEnSS0F0m6dHczqittaIHrmLWvlQny783EY25RfZb_Oh4XuLiSfviQqK0LewUmPyhw/exec"; // URL Apps Script qui finit par /exec
const $ = id => document.getElementById(id);
const lire = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) || d; } catch (e) { return d; } };
const ecrire = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
const el = (balise, texte) => Object.assign(document.createElement(balise), { textContent: texte });

const PALIERS = [
  { jours: 7, nom: "Casque de chantier", icone: "👷", couleurs: ["#ff9f43", "#c96a12"] },
  { jours: 30, nom: "Grue à tour", icone: "🏗️", couleurs: ["#4cc9f0", "#1b7fb0"] },
  { jours: 90, nom: "Pont", icone: "🌉", couleurs: ["#ffd43b", "#d18b00"] },
  { jours: 365, nom: "Gratte-ciel", icone: "🏙️", couleurs: ["#b57bff", "#6c2fd6"] }];
const DESSINS = {
  7: '<path d="M30 54a20 22 0 0 1 40 0Z"/><path d="M25 57H75"/><path d="M50 30V44" stroke="#c96a12"/>',
  30: '<path d="M38 62V24M38 26H76M38 26H24M24 26L38 18L70 26M68 27V44M30 62H47" fill="none"/><rect x="62" y="44" width="12" height="9"/>',
  90: '<path d="M22 54H78M24 62V54M76 62V54M26 54Q50 18 74 54M38 41V54M50 36V54M62 41V54" fill="none"/>',
  365: '<path d="M27 62V42H40M40 62V24H58V62M58 35H73V62M22 62H78M49 24V17M46 33h6M46 42h6M46 51h6M32 51h2M65 45h2M65 54h2" fill="none"/>' };
function badge(p, taille, verrou) {
  const [clair, fonce] = verrou ? ["#cfd4da", "#9aa3ad"] : p.couleurs;
  const id = "m" + Math.random().toString(36).slice(2, 8);
  const metal = verrou ? "#6b7078" : "#f3d27a";
  return `<svg width="${taille}" height="${taille}" viewBox="0 0 100 100" role="img" aria-label="Badge ${p.nom}">
    <defs><radialGradient id="${id}e" cx=".35" cy=".25" r=".9"><stop offset="0" stop-color="${clair}"/><stop offset="1" stop-color="${fonce}"/></radialGradient>
    <linearGradient id="${id}r" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".3" stop-color="${metal}"/><stop offset=".65" stop-color="#5a4a22"/><stop offset="1" stop-color="${metal}"/></linearGradient></defs>
    <circle cx="50" cy="50" r="48" fill="url(#${id}r)"/>
    <circle cx="50" cy="50" r="41" fill="url(#${id}e)" stroke="#0006" stroke-width="1.5"/>
    <circle cx="50" cy="50" r="36" fill="none" stroke="url(#${id}r)" stroke-width="1.5"/>
    <path d="M13 42A38 38 0 0 1 87 42Q50 26 13 42Z" fill="#fff" opacity=".22"/>
    <g fill="#fff" stroke="#fff" stroke-width="4" stroke-linecap="round">${DESSINS[p.jours]}</g>
    <text x="50" y="76" text-anchor="middle" font-family="system-ui" font-weight="900" font-size="12" fill="#fff" stroke="none">${p.jours} JOURS</text></svg>`;
}
function collection(gagnes) {
  const d = document.createElement("dialog");
  d.style.cssText = "border:0;border-radius:18px;max-width:320px;background:#000;color:#fff;font-family:system-ui,sans-serif";
  d.innerHTML = `<b style="font-size:20px">Mes badges</b><div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:14px 0;text-align:center">${
    PALIERS.map(p => `<div>${badge(p, 96, !gagnes[p.jours])}<br>${p.nom}${gagnes[p.jours] ? ` ×${gagnes[p.jours]}` : " 🔒"}</div>`).join("")
  }</div><form method="dialog"><button class="action">Fermer</button></form>`;
  d.onclose = () => d.remove();
  document.body.appendChild(d);
  d.showModal();
}
function feterBadge(v, n) {
  const p = PALIERS.filter(p => n % p.jours === 0).pop();
  if (!p) return;
  const m = document.createElement("div");
  m.style.cssText = "display:flex;align-items:center;gap:12px;font-weight:700;font-size:19px";
  m.innerHTML = `<span style="display:block">${badge(p, 110)}</span>Badge ${p.nom} débloqué !`;
  v.querySelector("button").before(m);
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  m.firstChild.animate([{ transform: "scale(0) rotateY(0deg)" }, { transform: "scale(1.3) rotateY(720deg)" }, { transform: "scale(1) rotateY(1080deg)" }],
    { duration: 1800, delay: 1500, fill: "backwards" });
  for (let i = 0; i < 40; i++) {
    const c = document.createElement("span");
    c.style.cssText = `position:absolute;top:-20px;left:${Math.random() * 98}%;width:8px;height:14px;background:${["#ff9500", "#5ad1ff", "#7ee07e", "#ff6b9d"][i % 4]}`;
    v.appendChild(c);
    c.animate([{ transform: "none" }, { transform: `translateY(110vh) rotate(${720 * Math.random()}deg)` }],
      { duration: 1800 + Math.random() * 1500, delay: 1500 + Math.random() * 700, fill: "forwards" });
  }
}
// ---- animation du streak ----
function animerSerie(n) {
  const calme = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const v = document.createElement("div");
  v.setAttribute("role", "status");
  v.style.cssText = "position:fixed;inset:0;z-index:60;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;background:#141c2a;color:#fff;font-family:system-ui,sans-serif";
  const jours = Array.from({ length: 7 }, (_, i) => {
    const d = new Date(Date.now() - (6 - i) * 86400000);
    const actif = 6 - i < n;
    return `<div style="text-align:center;font-size:13px">${"DLMMJVS"[d.getDay()]}<div class="pt" style="width:34px;height:34px;margin-top:4px;border-radius:50%;line-height:34px;font-size:18px;background:${actif ? "#ff9500" : "#3a4558"}">${actif ? "✓" : ""}</div></div>`;
  }).join("");
  v.innerHTML = `<div style="font-size:120px;line-height:1.2">🔥</div>
    <b style="font-size:88px;line-height:1;color:#ff9500">${Math.max(n - 1, 0)}</b>
    <b style="font-size:24px">jour${n > 1 ? "s" : ""} de suite !</b>
    <div style="display:flex;gap:8px">${jours}</div>
    <p style="margin:0">Reviens demain pour garder ta flamme.</p>
    <button type="button" style="margin-top:12px;border:0;border-radius:14px;padding:14px 48px;background:#ff9500;color:#141c2a;font-weight:700;font-size:18px">Continuer</button>`;
  document.body.appendChild(v);
  const prenom = lire("profil", {}).prenom;
  if (prenom) {
    const bravo = document.createElement("b");
    bravo.style.fontSize = "28px";
    bravo.textContent = `Bravo ${prenom} !`;
    v.prepend(bravo);
  }
  feterBadge(v, n);
  v.querySelector("button").onclick = () => v.remove();
  const flamme = v.children[prenom ? 1 : 0], nombre = v.children[prenom ? 2 : 1];
  if (calme) { nombre.textContent = n; return; }
  flamme.animate([{ transform: "scale(0)" }, { transform: "scale(1.35)" }, { transform: "scale(1)" }], { duration: 700, easing: "ease-out" });
  flamme.animate([{ rotate: "-4deg", scale: "1" }, { rotate: "4deg", scale: "1.08" }], { delay: 700, duration: 450, iterations: Infinity, direction: "alternate" });
  setTimeout(() => {
    nombre.textContent = n;
    nombre.animate([{ transform: "translateY(40px) scale(.5)", opacity: 0 }, { transform: "translateY(-8px) scale(1.25)", opacity: 1 }, { transform: "none" }], { duration: 500 });
  }, 800);
  v.querySelectorAll(".pt").forEach((p, i) => p.animate([{ transform: "scale(0)" }, { transform: "scale(1.2)" }, { transform: "scale(1)" }], { duration: 350, delay: 900 + i * 110, fill: "backwards" }));
}
// Son généré par le navigateur ; iPhone ne l'autorise qu'après un toucher
let audio;
function sonSerie(n) {
  const Ctx = window.AudioContext || window.webkitAudioContext;
  if (!Ctx) return;
  audio = audio || new Ctx();
  audio.resume();
  const jouer = (f, quand, duree) => {
    const o = audio.createOscillator(), g = audio.createGain(), t = audio.currentTime + quand;
    o.type = "triangle"; o.frequency.value = f;
    g.gain.setValueAtTime(0.22, t);
    g.gain.exponentialRampToValueAtTime(0.001, t + duree);
    o.connect(g).connect(audio.destination);
    o.start(t); o.stop(t + duree);
  };
  [392, 523, 659].forEach((f, i) => jouer(f, i * 0.09, 0.3));
  jouer(1047, 0.8, 0.5); // le compteur change
  if (PALIERS.some(p => n % p.jours === 0)) [784, 988, 1175, 1568].forEach((f, i) => jouer(f, 1.5 + i * 0.14, 0.6));
}
function annoncerSerie(n) {
  const b = document.createElement("button");
  b.type = "button";
  b.style.cssText = "position:fixed;inset:0;z-index:60;width:100%;border:0;background:#141c2a;color:#fff;font:700 22px system-ui,sans-serif";
  b.innerHTML = '<span style="font-size:120px;display:block">🔥</span>Touche pour allumer ta flamme';
  b.onclick = () => { b.remove(); sonSerie(n); animerSerie(n); };
  document.body.appendChild(b);
}
// ---- streak ----
let aFeter = 0;
const jourIso = ms => new Intl.DateTimeFormat("en-CA", { timeZone: "Africa/Casablanca" }).format(new Date(ms));
const flamme = el("p", "");
flamme.style.cssText = "font-weight:700;font-size:20px;margin:8px 0";
document.querySelector(".onglets").before(flamme);
flamme.style.cursor = "pointer";
flamme.onclick = () => collection(lire("serie", {}).badges || {});
function serie() {
  const auj = jourIso(Date.now()), s = lire("serie", { dernier: "", n: 0 });
  if (s.dernier !== auj) {
    s.n = s.dernier === jourIso(Date.now() - 86400000) ? s.n + 1 : 1;
    s.dernier = auj;
    s.badges = s.badges || {};
    for (const p of PALIERS) if (s.n % p.jours === 0) s.badges[p.jours] = (s.badges[p.jours] || 0) + 1;
    ecrire("serie", s);
    if (lire("profil", null)) annoncerSerie(s.n); else aFeter = s.n;
  }
  const mes = PALIERS.filter(p => (s.badges || {})[p.jours]).map(p => `${p.icone}×${s.badges[p.jours]}`);
  flamme.textContent = `🔥 ${s.n} jour${s.n > 1 ? "s" : ""} de suite ${mes.join(" ")} ›`;
}
serie();
document.addEventListener("visibilitychange", () => { if (!document.hidden) serie(); });

// ---- prénom et nom ----
let profil = lire("profil", null);
function demanderNom() {
  const d = document.createElement("dialog");
  d.innerHTML = `<form style="display:grid;gap:10px;max-width:300px">
    <b>Bienvenue sur GéniMot</b>
    <input name="prenom" placeholder="Prénom" required maxlength="19" style="font-size:16px;padding:10px">
    <input name="nom" placeholder="Nom" required maxlength="20" style="font-size:16px;padding:10px">
    <small>Ton prénom, ton nom et tes points seront visibles par les autres dans le classement.</small>
    <button class="action">Continuer</button></form>`;
  document.body.appendChild(d);
  d.oncancel = e => e.preventDefault();
  d.firstChild.onsubmit = e => {
    e.preventDefault();
    const f = e.target.elements, p = f.prenom.value.trim(), n = f.nom.value.trim();
    if (!p || !n) return;
    profil = { appareil: Date.now().toString(36) + Math.random().toString(36).slice(2, 10), prenom: p, nom: `${p} ${n}` };
    ecrire("profil", profil);
    d.close(); d.remove(); envoyer();
    if (aFeter) { sonSerie(aFeter); animerSerie(aFeter); }
  };
  d.showModal();
}

// ---- un seul essai ----
function bloquer() {
  $("quiz-verifier").disabled = $("quiz-encore").disabled = true;
}
document.addEventListener("quiz-ouvert", e => {
  const fait = lire("faits", {})[e.detail];
  $("quiz-verifier").disabled = $("quiz-encore").disabled = false;
  if (!fait) return;
  bloquer();
  $("quiz-liste").querySelectorAll("select").forEach(s => s.disabled = true);
  $("score").textContent = `Quiz déjà passé : ${fait.score} sur ${fait.total}`;
});
document.addEventListener("quiz-fini", e => {
  const { quiz, score, total } = e.detail, faits = lire("faits", {});
  bloquer();
  if (faits[quiz]) return;
  faits[quiz] = { score, total, envoye: false };
  ecrire("faits", faits);
  envoyer();
});

// envoie les scores en attente (réessaie à la prochaine ouverture)
async function envoyer() {
  if (!URL_CLASSEMENT || !profil) return;
  for (const [quiz, f] of Object.entries(lire("faits", {}))) {
    if (f.envoye) continue;
    try {
      const r = await fetch(URL_CLASSEMENT, { method: "POST",
        body: JSON.stringify({ ...profil, quiz, score: f.score, total: f.total }) }).then(r => r.json());
      if (!r.ok) continue;
      const faits = lire("faits", {});
      faits[quiz].envoye = true;
      ecrire("faits", faits);
    } catch (e) { return; }
  }
}

// ---- onglet classement ----
const onglet = el("button", "Classement");
onglet.type = "button"; onglet.id = "tab-classement"; onglet.setAttribute("aria-pressed", "false");
$("tab-dico").after(onglet);
const vue = document.createElement("section");
vue.hidden = true;
$("vue-dico").after(vue);
for (const id of ["tab-jour", "tab-dico"]) $(id).addEventListener("click", () => {
  vue.hidden = true; onglet.setAttribute("aria-pressed", "false");
});
onglet.onclick = async () => {
  $("vue-terme").hidden = $("vue-dico").hidden = true;
  vue.hidden = false;
  for (const id of ["tab-jour", "tab-dico"]) $(id).setAttribute("aria-pressed", "false");
  onglet.setAttribute("aria-pressed", "true");
  if (!URL_CLASSEMENT) { vue.replaceChildren(el("p", "Le classement arrive bientôt.")); return; }
  vue.replaceChildren(el("p", "Chargement…"));
  try {
    await envoyer();
    const { classement } = await fetch(URL_CLASSEMENT).then(r => r.json());
    const ol = document.createElement("ol");
    ol.append(...classement.map(c => {
      const li = el("li", `${c.nom} : ${c.points} pts (${c.quiz} quiz)`);
      li.style.cssText = "padding:6px 0" + (profil && c.nom === profil.nom ? ";font-weight:700" : "");
      return li;
    }));
    vue.replaceChildren(el("h2", "Classement général"), classement.length ? ol : el("p", "Aucun score pour l'instant."));
  } catch (e) {
    vue.replaceChildren(el("p", "Classement indisponible. Vérifie ta connexion."));
  }
};
// ---- barre du bas, comme le dock de l'iPhone ----
const style = el("style", `body{padding-bottom:calc(110px + env(safe-area-inset-bottom,0px))}
#tab-classement{display:none}
#dock{position:fixed;left:10px;right:10px;bottom:calc(10px + env(safe-area-inset-bottom,0px));z-index:40;max-width:460px;margin:auto;display:flex;padding:8px;border-radius:30px;background:rgba(32,40,51,.82);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px)}
#dock button{flex:1;border:0;background:none;color:#fff;font:600 12px system-ui,sans-serif;padding:4px 0}
#dock span{display:block;width:48px;height:48px;margin:0 auto 4px;border-radius:14px;font-size:27px;line-height:48px}`);
document.head.appendChild(style);
const dock = document.createElement("nav");
dock.id = "dock";
const accueil = () => { $("tab-jour").click(); scrollTo(0, 0); };
for (const [icone, texte, couleur, action] of [
  ["🏠", "Accueil", "#234478", accueil],
  ["📝", "Quiz", "#d9782f", () => { accueil(); $("quiz-btn").click(); setTimeout(() => $("quiz").scrollIntoView(), 300); }],
  ["🧊", "Vue 3D", "#2f8f6f", () => {
    accueil();
    const lien = $("vue3d-btn");
    if (lien.hidden) alert("La vue 3D de ce schéma arrive bientôt.");
    else location.href = lien.href;
  }],
  ["🏆", "Classement", "#b8860b", () => { onglet.click(); scrollTo(0, 0); }]]) {
  const b = el("button", ""), i = el("span", icone);
  b.type = "button";
  i.style.background = couleur;
  b.append(i, texte);
  b.onclick = action;
  dock.appendChild(b);
}
document.body.appendChild(dock);
if (profil) envoyer(); else demanderNom();
})();
