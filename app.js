(() => {
"use strict";
const $ = id => document.getElementById(id);
const APERCU = Boolean(window.APERCU);
let cfg = { date_debut: "2026-12-25", fuseau: "Africa/Casablanca", onesignal_app_id: "" };
let termes = [], alpha = [], liste = [];
let auj = 0, jour = 0, fiche = null, categorie = "";
let anglais = false, svgAnglais = null, quizApercu = null; // aperçu : fichiers chargés à la demande
try { anglais = localStorage.getItem("anglais") === "1"; } catch (e) {}

const isoAujourdhui = () => new Intl.DateTimeFormat("en-CA",
  { timeZone: cfg.fuseau, year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date());
const dateLisible = n => new Date(Date.parse(cfg.date_debut) + n * 86400000)
  .toLocaleDateString("fr-FR", { weekday: "long", day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
const enDonnees = svg => "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svg);
const source = t => APERCU ? enDonnees(anglais && svgAnglais ? svgAnglais[t.id] : t.svg) : `svg/${t.id}${anglais ? ".en" : ""}.svg`;
const nom = t => anglais ? t.en : t.fr;
const simple = s => s.toLowerCase().replace(/œ/g, "oe").normalize("NFD").replace(/[\u0300-\u036f]/g, "");
const termeDuJour = n => termes[n % termes.length];

function montrer(t) {
  const enJour = fiche === null;
  $("date").textContent = enJour
    ? (jour === auj ? "Aujourd'hui, " : "") + dateLisible(jour)
    : "Fiche du dictionnaire";
  const i = enJour ? jour : liste.indexOf(fiche);
  $("prec").disabled = i <= 0;
  $("suiv").disabled = i >= (enJour ? auj : liste.length - 1);
  $("cat").textContent = t.categorie;
  $("titre").textContent = nom(t);
  $("img").src = source(t);
  $("img").alt = `Schéma : ${nom(t)}`;
  $("num").textContent = `Planche ${termes.indexOf(t) + 1} sur ${termes.length}`;
  $("def").textContent = anglais ? t.def_en : t.def_fr;
  $("titre").lang = $("def").lang = anglais ? "en" : "fr";
  // vue 3D : schémas déjà modélisés (à compléter à chaque lot)
  $("vue3d-btn").hidden = !["fondations-fouille", "batiment2-reseaux-batiment", "batiment-toiture-pente",
    "beton-beton-frais", "hydro-assainissement", "beton-composition",
    "beton-elements-ba", "hydro-adduction", "sols-essais-mecaniques", "hydro-port", "sols-mecanique-sols",
    "routes-chaussee", "sols-comportement-sols", "rdm-treillis", "charpente-acier-divers", "fondations-pieux", "beton-ferraillage"].includes(t.scene);
  $("vue3d-btn").href = `vue3d.html?s=${t.scene}&t=${t.id}`;
  fermerQuiz();
}

function fermerQuiz() {
  $("quiz").hidden = true;
  $("quiz-btn").hidden = false;
  $("planche").hidden = false;
}

function melanger(t) {
  for (let i = t.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [t[i], t[j]] = [t[j], t[i]];
  }
  return t;
}

// quiz : le même schéma avec des numéros à la place des noms
async function ouvrirQuiz() {
  const t = fiche || termeDuJour(jour);
  if (APERCU && !quizApercu) quizApercu = await fetch("data/quiz.json").then(r => r.json());
  const mots = termes.filter(x => x.scene === t.scene && x.n).sort((a, b) => a.n - b.n);
  const choix = melanger([...mots]);
  const plan = t.scene + (anglais ? ".en" : "");
  $("quiz-img").src = APERCU ? enDonnees(quizApercu[plan]) : `quiz/${plan}.svg`;
  $("quiz-liste").replaceChildren(...mots.map(mot => {
    const li = document.createElement("li"), num = document.createElement("span");
    const liste = document.createElement("select"), retour = document.createElement("p");
    num.className = "num"; num.textContent = mot.n;
    liste.dataset.id = mot.id;
    liste.setAttribute("aria-label", `Terme numéro ${mot.n}`);
    liste.append(new Option("Choisis le terme…", ""), ...choix.map(c => new Option(nom(c), c.id)));
    li.append(num, liste, retour);
    return li;
  }));
  // un terme déjà choisi est grisé dans les autres listes
  $("quiz-liste").onchange = () => {
    const listes = [...$("quiz-liste").querySelectorAll("select")];
    const pris = new Set(listes.map(s => s.value).filter(Boolean));
    for (const s of listes)
      for (const o of s.options) o.disabled = o.value !== "" && o.value !== s.value && pris.has(o.value);
  };
  $("score").textContent = "";
  $("quiz").hidden = false;
  $("quiz").dataset.scene = t.scene;
  document.dispatchEvent(new CustomEvent("quiz-ouvert", { detail: t.scene }));
  $("quiz-btn").hidden = true;
  $("planche").hidden = true;
  $("quiz").scrollIntoView({ behavior: "smooth" });
}

function corriger() {
  const listes = [...$("quiz-liste").querySelectorAll("select")];
  let bons = 0;
  for (const s of listes) {
    const juste = s.value === s.dataset.id;
    bons += juste;
    s.parentElement.className = juste ? "juste" : "faux";
    s.parentElement.querySelector("p").textContent = juste ? "✓ Bonne réponse"
      : `✗ La réponse est : ${nom(termes.find(x => x.id === s.dataset.id))}`;
  }
  $("score").textContent = `Score : ${bons} sur ${listes.length}`;
  feter(bons, listes.length);
  document.dispatchEvent(new CustomEvent("quiz-fini", { detail: { quiz: $("quiz").dataset.scene, score: bons, total: listes.length } }));
}
const rafraichir = () => montrer(fiche || termeDuJour(jour));

function onglet(nom) {
  $("vue-terme").hidden = nom !== "jour";
  $("vue-dico").hidden = nom !== "dico";
  $("tab-jour").setAttribute("aria-pressed", nom === "jour");
  $("tab-dico").setAttribute("aria-pressed", nom === "dico");
}

function filtrer() {
  const q = simple($("q").value.trim());
  liste = alpha.filter(t => (!categorie || t.categorie === categorie)
    && (!q || simple(t.fr).includes(q) || simple(t.en).includes(q)))
    .sort((a, b) => nom(a).localeCompare(nom(b), anglais ? "en" : "fr"));
  $("compte").textContent = liste.length + (liste.length > 1 ? " termes" : " terme");
  const frag = document.createDocumentFragment();
  for (const t of liste) {
    const li = document.createElement("li"), b = document.createElement("button");
    const mot = document.createElement("b");
    mot.textContent = nom(t);
    b.type = "button"; b.append(mot);
    b.onclick = () => { fiche = t; onglet("jour"); rafraichir(); window.scrollTo(0, 0); };
    li.append(b); frag.append(li);
  }
  $("liste").replaceChildren(frag);
}

function puces() {
  const noms = ["", ...new Set(alpha.map(t => t.categorie))].sort((a, b) => a.localeCompare(b, "fr"));
  $("cats").replaceChildren(...noms.map(nom => {
    const b = document.createElement("button");
    b.type = "button"; b.textContent = nom || "Tous";
    b.setAttribute("aria-pressed", nom === categorie);
    b.onclick = () => { categorie = nom; puces(); filtrer(); };
    return b;
  }));
}

function ouvrirLien() {
  const id = new URLSearchParams(location.search).get("t") || location.hash.slice(1);
  const t = termes.find(x => x.id === id);
  if (!t) return;
  const n = termes.indexOf(t);
  if (n <= auj) { jour = n + Math.floor((auj - n) / termes.length) * termes.length; fiche = null; }
  else fiche = t;
  onglet("jour");
}

function notifications() {
  const btn = $("notif"), info = $("notif-info");
  const dire = texte => { info.textContent = texte; info.hidden = !texte; };
  if (APERCU) return dire("Aperçu : les notifications fonctionneront une fois l'application mise en ligne.");
  if (!cfg.onesignal_app_id) return dire("Les notifications ne sont pas encore configurées (voir GUIDE.md).");
  const ios = /iphone|ipad|ipod/i.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
  const installe = matchMedia("(display-mode: standalone)").matches || navigator.standalone;
  if (ios && !installe) return dire("Sur iPhone : touche Partager, puis « Sur l'écran d'accueil », puis ouvre l'application depuis son icône pour activer les notifications.");
  const base = location.pathname.replace(/[^/]*$/, "");
  const script = document.createElement("script");
  script.src = "https://cdn.onesignal.com/sdks/web/v16/OneSignalSDK.page.js";
  script.defer = true;
  script.onerror = () => dire("Le service de notifications est bloqué (bloqueur de publicités ou pas de connexion).");
  document.head.append(script);
  window.OneSignalDeferred = window.OneSignalDeferred || [];
  window.OneSignalDeferred.push(async OneSignal => {
    await OneSignal.init({
      appId: cfg.onesignal_app_id,
      serviceWorkerPath: (base + "push/onesignal/OneSignalSDKWorker.js").slice(1),
      serviceWorkerParam: { scope: base + "push/onesignal/" },
      allowLocalhostAsSecureOrigin: true,
    });
    if (!OneSignal.Notifications.isPushSupported()) return dire("Ce navigateur ne gère pas les notifications.");
    const etat = () => {
      const actif = OneSignal.User.PushSubscription.optedIn;
      btn.hidden = false; btn.disabled = actif;
      btn.textContent = actif ? "Notifications activées" : "Activer les notifications";
    };
    OneSignal.User.PushSubscription.addEventListener("change", etat);
    btn.onclick = async () => {
      await OneSignal.User.PushSubscription.optIn();
      etat();
      if (window.Notification && Notification.permission === "denied")
        dire("Les notifications sont bloquées. Autorise-les dans les réglages du navigateur pour ce site.");
    };
    etat();
  });
}

async function demarrer() {
  try {
    const [donnees, config] = await Promise.all([
      fetch("data/termes.json").then(r => r.json()),
      APERCU ? Promise.resolve({}) : fetch("config.json", { cache: "no-store" }).then(r => r.json()),
    ]);
    termes = donnees.termes;
    Object.assign(cfg, donnees.config || {}, config);
  } catch (e) {
    $("date").textContent = "Impossible de charger les termes. Vérifie la connexion puis recharge la page.";
    return;
  }
  if (APERCU && anglais) svgAnglais = await fetch("data/en.json").then(r => r.json());
  auj = jour = Math.max(0, Math.round((Date.parse(isoAujourdhui()) - Date.parse(cfg.date_debut)) / 86400000));
  alpha = [...termes].sort((a, b) => a.fr.localeCompare(b.fr, "fr"));
  puces(); filtrer(); ouvrirLien(); rafraichir(); notifications();

  $("tab-jour").onclick = () => { fiche = null; jour = auj; onglet("jour"); rafraichir(); };
  $("tab-dico").onclick = () => onglet("dico");
  $("q").oninput = filtrer;
  const pas = d => {
    if (fiche) fiche = liste[liste.indexOf(fiche) + d] || fiche;
    else jour = Math.min(auj, Math.max(0, jour + d));
    rafraichir();
  };
  $("prec").onclick = () => pas(-1);
  $("suiv").onclick = () => pas(1);
  const agrandir = (src, alt, centre) => {
    const cadre = document.querySelector(".defile");
    $("img-grand").src = src; $("img-grand").alt = alt;
    $("grand").showModal();
    requestAnimationFrame(() => { cadre.scrollLeft = centre * cadre.scrollWidth - cadre.clientWidth / 2; });
  };
  $("zoom").onclick = () => {
    const t = fiche || termeDuJour(jour);
    agrandir(source(t), `Schéma : ${nom(t)}`, t.focus || .5);
  };
  $("quiz-zoom").onclick = () => agrandir($("quiz-img").src, $("quiz-img").alt, .5);
  $("quiz-btn").onclick = $("quiz-encore").onclick = ouvrirQuiz;
  $("quiz-verifier").onclick = corriger;
  $("quiz-fermer").onclick = () => { fermerQuiz(); window.scrollTo(0, 0); };
  $("anglais").checked = anglais;
  $("anglais").onchange = async () => {
    anglais = $("anglais").checked;
    try { localStorage.setItem("anglais", anglais ? "1" : "0"); } catch (e) {}
    if (APERCU && anglais && !svgAnglais) svgAnglais = await fetch("data/en.json").then(r => r.json());
    filtrer(); rafraichir();
  };
  window.addEventListener("hashchange", () => { ouvrirLien(); rafraichir(); });
}
demarrer();
})();

// Animation de fin de quiz : un visage selon la note sur 10
function feter(bons, total) {
  const note = Math.round((bons / total) * 10);
  const visages = ["😭", "😢", "😞", "😟", "😕", "😐", "🙂", "😊", "😄", "🤩", "🥳"];
  const mots = ["Courage !", "On reprend !", "Ne lâche pas !", "Continue !", "Encore un effort !",
    "La moyenne !", "Pas mal !", "Bien !", "Très bien !", "Excellent !", "Parfait !"];
  document.getElementById("fete")?.remove();
  const voile = document.createElement("div");
  voile.id = "fete";
  voile.setAttribute("role", "status");
  voile.style.cssText = "position:fixed;inset:0;z-index:50;display:flex;flex-direction:column;align-items:center;justify-content:center;background:rgba(20,28,40,.85);color:#fff;text-align:center;overflow:hidden";
  voile.innerHTML = `<div style="font-size:130px;line-height:1.2">${visages[note]}</div><b style="font-size:36px">${bons} / ${total}</b><p style="font-size:22px">${mots[note]}</p>`;
  document.body.appendChild(voile);
  let prenom = "";
  try { prenom = JSON.parse(localStorage.getItem("profil")).prenom || ""; } catch (e) {}
  if (prenom) voile.querySelector("p").textContent = `${note >= 5 ? "Bravo" : "Courage"} ${prenom} ! ${note >= 5 ? mots[note] : ""}`;
  const fermer = () => voile.remove();
  voile.onclick = fermer;
  setTimeout(fermer, 3500);
  jouerSon(note);
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const visage = voile.firstChild;
  visage.animate([{ transform: "scale(0) rotate(-180deg)" }, { transform: "scale(1.3) rotate(10deg)" }, { transform: "scale(1)" }],
    { duration: 700, easing: "ease-out" });
  // le visage saute si la note est bonne, secoue la tête sinon
  visage.animate(note >= 5
    ? [{ translate: "0 0" }, { translate: "0 -30px" }, { translate: "0 0" }]
    : [{ rotate: "0deg" }, { rotate: "-14deg" }, { rotate: "14deg" }, { rotate: "0deg" }],
    { delay: 700, duration: 600, iterations: 4 });
  if (note < 8) return;
  for (let i = 0; i < 30; i++) {
    const c = document.createElement("span");
    c.textContent = ["🎉", "⭐", "✨", "🎊"][i % 4];
    c.style.cssText = `position:absolute;top:-40px;left:${Math.random() * 95}%;font-size:26px`;
    voile.appendChild(c);
    c.animate([{ transform: "translateY(0)" }, { transform: `translateY(110vh) rotate(${360 * Math.random()}deg)` }],
      { duration: 1800 + Math.random() * 1400, delay: Math.random() * 600, fill: "forwards" });
  }
}

// Petite mélodie générée par le navigateur (aucun fichier audio)
let audio;
function jouerSon(note) {
  const Ctx = window.AudioContext || window.webkitAudioContext;
  if (!Ctx) return;
  audio = audio || new Ctx();
  audio.resume();
  const notes = note >= 8 ? [523, 659, 784, 1047, 784, 1047]  // fanfare
    : note >= 5 ? [523, 659, 784]                             // joyeux
    : [392, 370, 349, 262];                                   // triste
  notes.forEach((f, i) => {
    const o = audio.createOscillator(), g = audio.createGain();
    const t = audio.currentTime + i * (note < 5 ? 0.28 : 0.13);
    o.type = "triangle";
    o.frequency.value = f;
    g.gain.setValueAtTime(0.25, t);
    g.gain.exponentialRampToValueAtTime(0.001, t + 0.35);
    o.connect(g).connect(audio.destination);
    o.start(t);
    o.stop(t + 0.36);
  });
}
