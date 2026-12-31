// Formules essentielles, avec un mode révision (formule masquée jusqu'au toucher)
(() => {
"use strict";
const FORMULES = {
  "Résistance des matériaux": [
    ["Poutre sur 2 appuis, charge q : moment max", "M = qL² / 8"],
    ["Poutre sur 2 appuis, charge q : effort tranchant max", "V = qL / 2"],
    ["Poutre sur 2 appuis, charge q : flèche max", "f = 5qL⁴ / (384 EI)"],
    ["Charge P au milieu : moment max et flèche", "M = PL / 4 ;  f = PL³ / (48 EI)"],
    ["Console, charge q : moment et flèche", "M = qL² / 2 ;  f = qL⁴ / (8 EI)"],
    ["Contrainte normale en flexion", "σ = M·y / I"],
    ["Inertie d’une section rectangulaire", "I = b·h³ / 12"],
    ["Charge critique d’Euler", "Fc = π²EI / Lf²"]],
  "Béton armé (BAEL 91)": [
    ["Combinaisons de charges", "ELU : 1,35G + 1,5Q ;  ELS : G + Q"],
    ["Résistance du béton en traction (MPa)", "ftj = 0,6 + 0,06 fcj  (fcj ≤ 60)"],
    ["Contrainte de calcul du béton (θ = 1)", "fbu = 0,85 fc28 / γb"],
    ["Contrainte de calcul de l’acier", "fsu = fe / γs  (γs = 1,15)"],
    ["Moment réduit", "μ = Mu / (b·d²·fbu)"],
    ["Axe neutre et bras de levier", "α = 1,25 (1 − √(1 − 2μ)) ;  z = d (1 − 0,4α)"],
    ["Section d’acier (sans acier comprimé)", "As = Mu / (z·fsu)"]],
  "Mécanique des sols": [
    ["Poids volumique sec", "γd = γ / (1 + w)"],
    ["Indice des vides et porosité", "e = n / (1 − n)"],
    ["Contrainte effective (Terzaghi)", "σ′ = σ − u"],
    ["Résistance au cisaillement (Coulomb)", "τ = c′ + σ′·tan φ′"],
    ["Poussée et butée (Rankine)", "Ka = tan²(45° − φ/2) ;  Kp = tan²(45° + φ/2)"]],
  "Hydraulique": [
    ["Pression hydrostatique", "p = ρ·g·h"],
    ["Débit", "Q = V·S"],
    ["Charge (Bernoulli)", "H = z + p/(ρg) + V²/(2g)"],
    ["Manning-Strickler", "V = K·Rh^(2/3)·I^(1/2)"]],
  "Charpente métallique (NV65 et CM66)": [
    ["NV65 : pression dynamique selon la vitesse (daN/m², V en m/s)", "q = V² / 16,3"],
    ["NV65 : pression à la hauteur H (0 à 500 m)", "qH = 2,5·q10·(H + 18) / (H + 60)"],
    ["NV65 : action du vent sur une paroi", "p = qH·ks·km·δ·(ce − ci)"],
    ["NV65 : vent extrême", "Vent extrême = 1,75 × vent normal"],
    ["NV65 : neige extrême", "Neige extrême = (5/3) × neige normale"],
    ["CM66 : vérification en résistance", "σ ≤ σe"],
    ["CM66 : compression avec flambement", "k·σ ≤ σe"],
    ["Élancement et contrainte d’Euler", "λ = lf / i ;  σk = π²E / λ²"]],
  "Fondations": [
    ["Contrainte sous semelle (charge centrée)", "σ = N / (B·L) ≤ σsol"],
    ["Charge excentrée (e ≤ B/6)", "e = M/N ;  σ = (N/A)·(1 ± 6e/B)"],
    ["Semelle rigide : hauteur utile", "d ≥ (B − b) / 4"],
    ["Méthode des bielles", "As = N·(B − b) / (8·d·σs)"]],
  "Topographie": [
    ["Nivellement direct", "Z(B) = Z(A) + L.AR − L.AV"],
    ["Distance horizontale (angle zénithal V)", "Dh = Di·sin V"],
    ["Coordonnées (gisement G)", "ΔX = D·sin G ;  ΔY = D·cos G"],
    ["Pente en %", "p = 100·ΔH / Dh"]],
  "Routes et terrassements": [
    ["Rayon en plan (V en km/h)", "R = V² / (127·(f + dévers))"],
    ["Distance de freinage (m, V en km/h)", "d = V² / (254·(f ± pente))"],
    ["Cubature, moyenne des aires", "Vol = L·(S1 + S2) / 2"],
    ["Foisonnement", "V foisonné = V en place·(1 + f)"]],
  "Assainissement et écoulements": [
    ["Méthode rationnelle (m³/s, mm/h, ha)", "Q = C·i·A / 360"],
    ["Nombre de Reynolds", "Re = V·D / ν"],
    ["Perte de charge (Darcy-Weisbach)", "ΔH = λ·(L/D)·V²/(2g)"],
    ["Écoulement dans les sols (Darcy)", "v = k·i"]],
  "Matériaux et métré": [
    ["Formule de Bolomey", "fc = G·σc·(C/E − 0,5)"],
    ["Masse d’un acier HA par mètre (d en mm)", "m ≈ d² / 162  (kg/m)"],
    ["Loi de Hooke et allongement", "σ = E·ε ;  ΔL = N·L / (E·A)"]],
  "Thermique du bâtiment": [
    ["Résistance d’une couche", "R = e / λ"],
    ["Coefficient de transmission", "U = 1 / (Rsi + ΣR + Rse)"],
    ["Flux à travers une paroi", "Φ = U·A·ΔT"]],
  "Planification (PERT)": [
    ["Durée probable", "t = (a + 4m + b) / 6"],
    ["Écart type d’une tâche", "s = (b − a) / 6"],
    ["Marge totale", "MT = début au plus tard − début au plus tôt"]]
};
const SCHEMAS = {
  'Résistance des matériaux': '<rect x="16" y="72" width="28" height="26" fill="url(#gbeton)" stroke="#3a3a3a" stroke-width="1.5"/><rect x="226" y="72" width="28" height="26" fill="url(#gbeton)" stroke="#3a3a3a" stroke-width="1.5"/><path d="M30 23V45m-4 -7l4 7 4 -7" stroke="#d9782f" fill="none" stroke-width="2"/><path d="M60 23V45m-4 -7l4 7 4 -7" stroke="#d9782f" fill="none" stroke-width="2"/><path d="M90 23V45m-4 -7l4 7 4 -7" stroke="#d9782f" fill="none" stroke-width="2"/><path d="M120 23V45m-4 -7l4 7 4 -7" stroke="#d9782f" fill="none" stroke-width="2"/><path d="M150 23V45m-4 -7l4 7 4 -7" stroke="#d9782f" fill="none" stroke-width="2"/><path d="M180 23V45m-4 -7l4 7 4 -7" stroke="#d9782f" fill="none" stroke-width="2"/><path d="M210 23V45m-4 -7l4 7 4 -7" stroke="#d9782f" fill="none" stroke-width="2"/><path d="M240 23V45m-4 -7l4 7 4 -7" stroke="#d9782f" fill="none" stroke-width="2"/><path d="M30 23H240" stroke="#d9782f" fill="none" stroke-width="2"/><text x="125" y="18" stroke="none" fill="#1F2933">q</text><rect x="30" y="45" width="210" height="12" fill="url(#gacier)" stroke="#3a3a3a" stroke-width="1.5"/><path d="M30 54l-10 18h20zM240 54l-10 18h20z" stroke="#1F2933" fill="none" stroke-width="2"/><path d="M30 56Q135 100 240 56" stroke="#2f6fc0" fill="none" stroke-width="2"/><text x="125" y="94" stroke="none" fill="#1F2933">f</text><path d="M30 112H240m-210 -5v10m210 -10v10" stroke="#1F2933" fill="none" stroke-width="2"/><text x="130" y="128" stroke="none" fill="#1F2933">L</text><path d="M270 30V100h35V30z" stroke="#1F2933" fill="url(#gbeton)" stroke-width="2"/><text x="280" y="118" stroke="none" fill="#1F2933">b</text><text x="310" y="70" stroke="none" fill="#1F2933">h</text>',
  'Béton armé (BAEL 91)': '<path d="M60 15H150V125H60z" stroke="#1F2933" fill="url(#gbeton)" stroke-width="2"/><circle cx="78" cy="110" r="7" fill="url(#gacier)" stroke="#222"/><circle cx="105" cy="110" r="7" fill="url(#gacier)" stroke="#222"/><circle cx="132" cy="110" r="7" fill="url(#gacier)" stroke="#222"/><path d="M60 50H150" stroke="#2f6fc0" fill="none" stroke-width="2"/><text x="155" y="54" stroke="none" fill="#1F2933">axe neutre (α·d)</text><path d="M35 15V110m-5 0h10m-10 -95h10" stroke="#1F2933" fill="none" stroke-width="2"/><text x="18" y="66" stroke="none" fill="#1F2933">d</text><path d="M190 30H250m-8 -5l8 5-8 5" stroke="#2f6fc0" fill="none" stroke-width="2"/><text x="255" y="34" stroke="none" fill="#1F2933">Fbc</text><path d="M190 110H250m-52 -5l-8 5 8 5" stroke="#d9782f" fill="none" stroke-width="2"/><text x="255" y="114" stroke="none" fill="#1F2933">As·fsu</text><path d="M220 30V110" stroke="#1F2933" fill="none" stroke-width="1"/><text x="226" y="80" stroke="none" fill="#1F2933">z</text><rect x="68" y="23" width="74" height="96" rx="6" fill="none" stroke="#4c5663" stroke-width="3"/>',
  'Charpente métallique (NV65 et CM66)': '<rect x="0" y="0" width="340" height="160" fill="url(#gciel)" stroke="none" stroke-width="1.5"/><rect x="0" y="120" width="340" height="40" fill="url(#gherbe)" stroke="none" stroke-width="1.5"/><path d="M110 120V60L170 25L230 60V120z" stroke="#1F2933" fill="url(#gbrique)" stroke-width="2"/><path d="M45 65H100m-8 -5l8 5-8 5" stroke="#2f6fc0" fill="none" stroke-width="2"/><path d="M45 85H100m-8 -5l8 5-8 5" stroke="#2f6fc0" fill="none" stroke-width="2"/><path d="M45 105H100m-8 -5l8 5-8 5" stroke="#2f6fc0" fill="none" stroke-width="2"/><text x="30" y="50" stroke="none" fill="#1F2933">vent q</text><path d="M240 80H280m-8 -5l8 5-8 5" stroke="#d9782f" fill="none" stroke-width="2"/><path d="M145 35L130 8m0 10v-10l9 5" stroke="#d9782f" fill="none" stroke-width="2"/><text x="105" y="75" stroke="none" fill="#1F2933"></text><path d="M20 120H320" stroke="#1F2933" fill="none" stroke-width="2"/><text x="290" y="75" stroke="none" fill="#1F2933">H</text><path d="M104 64L170 23L236 64" stroke="url(#gacier)" fill="none" stroke-width="7"/><rect x="156" y="92" width="28" height="28" fill="url(#gacier)" stroke="#3a3a3a" stroke-width="1.5"/><rect x="132" y="66" width="76" height="18" fill="url(#gciel)" stroke="#3a3a3a" stroke-width="1.5"/><text x="150" y="80" stroke="none" fill="#1F2933">ce − ci</text>',
  'Fondations': '<rect x="0" y="55" width="340" height="105" fill="url(#gsol)" stroke="none" stroke-width="1.5"/><path d="M150 10V40m-6 -9l6 9 6 -9" stroke="#d9782f" fill="none" stroke-width="3"/><text x="160" y="22" stroke="none" fill="#1F2933">N</text><path d="M135 40H165V70H135z" stroke="#1F2933" fill="url(#gbeton)" stroke-width="2"/><path d="M80 70H220V100H80z" stroke="#1F2933" fill="url(#gbeton)" stroke-width="2"/><path d="M90 125V103m-4 7l4 -7 4 7" stroke="#2f6fc0" fill="none" stroke-width="2"/><path d="M120 125V103m-4 7l4 -7 4 7" stroke="#2f6fc0" fill="none" stroke-width="2"/><path d="M150 125V103m-4 7l4 -7 4 7" stroke="#2f6fc0" fill="none" stroke-width="2"/><path d="M180 125V103m-4 7l4 -7 4 7" stroke="#2f6fc0" fill="none" stroke-width="2"/><path d="M210 125V103m-4 7l4 -7 4 7" stroke="#2f6fc0" fill="none" stroke-width="2"/><text x="228" y="120" stroke="none" fill="#1F2933">σ</text><text x="142" y="58" stroke="none" fill="#1F2933">b</text><path d="M80 137H220m-140 -5v10m140 -10v10" stroke="#1F2933" fill="none" stroke-width="2"/><text x="228" y="90" stroke="none" fill="#1F2933">d</text><rect x="136" y="142" width="18" height="15" fill="url(#gciel)" stroke="none" stroke-width="1.5"/><text x="141" y="154" stroke="none" fill="#1F2933">B</text>',
  'Mécanique des sols': '<rect x="0" y="0" width="110" height="125" fill="url(#gciel)" stroke="none" stroke-width="1.5"/><rect x="20" y="125" width="300" height="30" fill="url(#gsol)" stroke="none" stroke-width="1.5"/><path d="M90 20H110V125H90z" stroke="#1F2933" fill="url(#gbeton)" stroke-width="2"/><path d="M110 25H310V125H110z" stroke="none" fill="url(#gsol)" stroke-width="2"/><path d="M110 25L170 125H110z" stroke="#d9782f" fill="#f3c9a0cc" stroke-width="2"/><text x="120" y="118" stroke="none" fill="#1F2933">Ka·γ·H</text><path d="M110 90L220 25" stroke="#2f6fc0" fill="none" stroke-width="2"/><text x="60" y="75" stroke="none" fill="#1F2933">H</text><path d="M75 25V125" stroke="#1F2933" fill="none" stroke-width="2"/><rect x="178" y="70" width="90" height="22" fill="url(#gciel)" stroke="none" stroke-width="1.5"/><text x="190" y="86" stroke="none" fill="#1F2933">45° + φ/2</text>',
  'Hydraulique': '<path d="M20 50H110L200 75H310V100H200L110 110H20z" stroke="none" fill="url(#geau)" stroke-width="2"/><path d="M20 50H110L200 75H310M20 110H110L200 100H310" stroke="#1F2933" fill="none" stroke-width="3"/><path d="M40 80H90m-8 -5l8 5-8 5" stroke="#2f6fc0" fill="none" stroke-width="2"/><text x="55" y="70" stroke="none" fill="#1F2933">V1, S1</text><path d="M230 88H300m-8 -5l8 5-8 5" stroke="#2f6fc0" fill="none" stroke-width="2"/><text x="245" y="70" stroke="none" fill="#1F2933">V2 > V1</text><path d="M20 140H310" stroke="#1F2933" fill="none" stroke-width="1"/><path d="M65 140V110m190 30v-40" stroke="#1F2933" fill="none" stroke-width="1"/><text x="70" y="132" stroke="none" fill="#1F2933">z1</text><text x="260" y="132" stroke="none" fill="#1F2933">z2</text>',
  'Topographie': '<rect x="0" y="0" width="340" height="160" fill="url(#gciel)" stroke="none" stroke-width="1.5"/><path d="M20 120Q120 120 170 95T310 70V160H20z" stroke="none" fill="url(#gherbe)" stroke-width="2"/><path d="M20 120Q120 120 170 95T310 70" stroke="#1F2933" fill="none" stroke-width="2"/><path d="M45 118V20M285 74V20" stroke="#d9782f" fill="none" stroke-width="4"/><path d="M45 40H285" stroke="#2f6fc0" fill="none" stroke-width="2"/><path d="M165 40V95M165 95l-14 30m14 -30l14 30" stroke="#1F2933" fill="none" stroke-width="2"/><text x="52" y="34" stroke="none" fill="#1F2933">L.AR</text><text x="245" y="34" stroke="none" fill="#1F2933">L.AV</text><text x="30" y="140" stroke="none" fill="#1F2933">A</text><text x="280" y="95" stroke="none" fill="#1F2933">B</text><rect x="155" y="32" width="30" height="14" fill="url(#gacier)" stroke="#3a3a3a" stroke-width="1.5"/>',
  'Routes et terrassements': '<rect x="0" y="0" width="340" height="160" fill="url(#gherbe)" stroke="none" stroke-width="1.5"/><path d="M30 130Q80 30 300 30" stroke="#d8c7a3" fill="none" stroke-width="42"/><path d="M30 130Q80 30 300 30" stroke="#4a4d52" fill="none" stroke-width="30"/><path d="M30 130Q80 30 300 30" stroke="#fff" fill="none" stroke-width="2" stroke-dasharray="10 8"/><path d="M150 140L105 62m0 12v-12l11 4" stroke="#fff" fill="none" stroke-width="3"/><rect x="122" y="90" width="22" height="20" fill="url(#gciel)" stroke="#3a3a3a" stroke-width="1.5"/><text x="128" y="105" stroke="none" fill="#1F2933">R</text><rect x="190" y="58" width="22" height="20" fill="url(#gciel)" stroke="#3a3a3a" stroke-width="1.5"/><text x="196" y="73" stroke="none" fill="#1F2933">V</text>',
  'Thermique du bâtiment': '<path d="M110 15H140V125H110z" stroke="#1F2933" fill="url(#gbrique)" stroke-width="2"/><path d="M140 15H180V125H140z" stroke="#1F2933" fill="url(#gisol)" stroke-width="2"/><path d="M180 15H200V125H180z" stroke="#1F2933" fill="url(#gbeton)" stroke-width="2"/><path d="M50 70H280m-10 -6l10 6-10 6" stroke="#d9782f" fill="none" stroke-width="3"/><text x="40" y="50" stroke="none" fill="#1F2933">chaud (int.)</text><text x="225" y="50" stroke="none" fill="#1F2933">froid (ext.)</text><text x="265" y="90" stroke="none" fill="#1F2933">Φ</text><text x="150" y="140" stroke="none" fill="#1F2933">e, λ</text>',
  'Planification (PERT)': '<circle cx="40" cy="75" r="17" fill="#fff" stroke="#1F2933" stroke-width="2"/><text x="36" y="80" stroke="none" fill="#1F2933">1</text><circle cx="160" cy="30" r="17" fill="#fff" stroke="#1F2933" stroke-width="2"/><text x="156" y="35" stroke="none" fill="#1F2933">2</text><circle cx="160" cy="120" r="17" fill="#fff" stroke="#1F2933" stroke-width="2"/><text x="156" y="125" stroke="none" fill="#1F2933">3</text><circle cx="285" cy="75" r="17" fill="#fff" stroke="#1F2933" stroke-width="2"/><text x="281" y="80" stroke="none" fill="#1F2933">4</text><path d="M55 68L143 36M55 82L143 114" stroke="#2f6fc0" fill="none" stroke-width="2"/><path d="M177 36L268 68M177 114L268 82" stroke="#d9782f" fill="none" stroke-width="2"/><text x="80" y="42" stroke="none" fill="#1F2933">A</text><text x="80" y="118" stroke="none" fill="#1F2933">B</text><text x="228" y="42" stroke="none" fill="#1F2933">C</text><text x="228" y="118" stroke="none" fill="#1F2933">D</text>'
};
document.body.insertAdjacentHTML('beforeend', '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><pattern id="gbeton" width="30" height="30" patternUnits="userSpaceOnUse"><rect width="30" height="30" fill="#bfbdb6"/><circle cx="8" cy="19" r="1.2" fill="#e0ded7"/><circle cx="20" cy="16" r="0.8" fill="#77756f"/><circle cx="1" cy="27" r="2.4" fill="#e0ded7"/><circle cx="18" cy="8" r="1.2" fill="#77756f"/><circle cx="16" cy="18" r="2.4" fill="#e0ded7"/><circle cx="21" cy="28" r="1.2" fill="#8f8d86"/><circle cx="21" cy="5" r="2.4" fill="#77756f"/><circle cx="1" cy="22" r="0.8" fill="#8f8d86"/><circle cx="25" cy="19" r="0.8" fill="#e0ded7"/><circle cx="25" cy="1" r="1.8" fill="#e0ded7"/><circle cx="20" cy="24" r="2.4" fill="#77756f"/><circle cx="26" cy="14" r="2.4" fill="#77756f"/><circle cx="26" cy="19" r="2.4" fill="#8f8d86"/><circle cx="29" cy="12" r="0.8" fill="#8f8d86"/><circle cx="5" cy="16" r="1.2" fill="#e0ded7"/><circle cx="22" cy="14" r="1.8" fill="#e0ded7"/><circle cx="17" cy="27" r="2.4" fill="#77756f"/><circle cx="12" cy="18" r="2.4" fill="#77756f"/><circle cx="8" cy="29" r="1.8" fill="#77756f"/><circle cx="1" cy="28" r="1.8" fill="#77756f"/><circle cx="22" cy="23" r="1.2" fill="#77756f"/><circle cx="28" cy="11" r="0.8" fill="#77756f"/><circle cx="21" cy="7" r="1.8" fill="#e0ded7"/><circle cx="4" cy="3" r="2.4" fill="#77756f"/><circle cx="16" cy="3" r="1.8" fill="#8f8d86"/><circle cx="14" cy="29" r="1.2" fill="#8f8d86"/><circle cx="10" cy="14" r="2.4" fill="#8f8d86"/><circle cx="2" cy="20" r="0.8" fill="#e0ded7"/><circle cx="23" cy="19" r="1.8" fill="#77756f"/><circle cx="29" cy="9" r="1.2" fill="#8f8d86"/><circle cx="10" cy="1" r="0.8" fill="#8f8d86"/><circle cx="20" cy="18" r="0.8" fill="#8f8d86"/><circle cx="14" cy="10" r="1.8" fill="#8f8d86"/><circle cx="23" cy="2" r="1.8" fill="#e0ded7"/></pattern><pattern id="gsol" width="34" height="34" patternUnits="userSpaceOnUse"><rect width="34" height="34" fill="#b08a5e"/><circle cx="24" cy="9" r="2.4" fill="#d2b48c"/><circle cx="30" cy="25" r="0.8" fill="#8a6a45"/><circle cx="33" cy="18" r="2.4" fill="#8a6a45"/><circle cx="16" cy="20" r="2.4" fill="#d2b48c"/><circle cx="20" cy="22" r="0.8" fill="#d2b48c"/><circle cx="21" cy="2" r="2.4" fill="#8a6a45"/><circle cx="9" cy="4" r="1.8" fill="#d2b48c"/><circle cx="23" cy="23" r="1.8" fill="#8a6a45"/><circle cx="32" cy="2" r="0.8" fill="#8a6a45"/><circle cx="2" cy="24" r="1.8" fill="#8a6a45"/><circle cx="30" cy="20" r="1.8" fill="#7d5a38"/><circle cx="24" cy="12" r="1.8" fill="#d2b48c"/><circle cx="17" cy="20" r="2.4" fill="#7d5a38"/><circle cx="2" cy="9" r="1.8" fill="#8a6a45"/><circle cx="15" cy="18" r="1.2" fill="#d2b48c"/><circle cx="12" cy="28" r="0.8" fill="#7d5a38"/><circle cx="21" cy="22" r="1.2" fill="#d2b48c"/><circle cx="11" cy="6" r="1.8" fill="#8a6a45"/><circle cx="14" cy="29" r="1.8" fill="#7d5a38"/><circle cx="8" cy="3" r="1.2" fill="#d2b48c"/><circle cx="12" cy="18" r="1.8" fill="#8a6a45"/><circle cx="6" cy="23" r="1.2" fill="#d2b48c"/><circle cx="19" cy="18" r="2.4" fill="#d2b48c"/><circle cx="27" cy="19" r="2.4" fill="#8a6a45"/><circle cx="27" cy="3" r="2.4" fill="#7d5a38"/><circle cx="13" cy="1" r="2.4" fill="#8a6a45"/><circle cx="33" cy="28" r="1.2" fill="#7d5a38"/><circle cx="30" cy="19" r="1.8" fill="#7d5a38"/><circle cx="5" cy="19" r="0.8" fill="#7d5a38"/><circle cx="3" cy="3" r="1.2" fill="#d2b48c"/><circle cx="4" cy="1" r="2.4" fill="#8a6a45"/><circle cx="8" cy="11" r="1.8" fill="#7d5a38"/><circle cx="2" cy="27" r="0.8" fill="#8a6a45"/><circle cx="8" cy="22" r="1.2" fill="#d2b48c"/><circle cx="31" cy="4" r="1.8" fill="#7d5a38"/><circle cx="13" cy="8" r="0.8" fill="#7d5a38"/><circle cx="16" cy="18" r="1.2" fill="#7d5a38"/><circle cx="32" cy="26" r="0.8" fill="#d2b48c"/><circle cx="16" cy="18" r="2.4" fill="#7d5a38"/><circle cx="31" cy="21" r="0.8" fill="#7d5a38"/></pattern><pattern id="gbrique" width="24" height="24" patternUnits="userSpaceOnUse"><rect width="24" height="24" fill="#b5553a"/><path d="M0 0H24M0 8H24M0 16H24M12 0V8M0 8V16M12 16V24" stroke="#e8d5c4" stroke-width="1.5" fill="none"/></pattern><pattern id="gisol" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="#f2d45c"/><path d="M0 7Q3.500 0 7 7T14 7" stroke="#c9a227" fill="none" stroke-width="1.5"/></pattern><linearGradient id="gacier" x1="0" y1="0" x2="0" y2="1"><stop offset="0.0" stop-color="#eef2f6"/><stop offset="0.3333333333333333" stop-color="#8b97a5"/><stop offset="0.6666666666666666" stop-color="#4c5663"/><stop offset="1.0" stop-color="#9aa5b1"/></linearGradient><linearGradient id="geau" x1="0" y1="0" x2="0" y2="1"><stop offset="0.0" stop-color="#9fd4f7"/><stop offset="1.0" stop-color="#2f7fc4"/></linearGradient><linearGradient id="gciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0.0" stop-color="#cfe8fb"/><stop offset="1.0" stop-color="#f7fbff"/></linearGradient><linearGradient id="gherbe" x1="0" y1="0" x2="0" y2="1"><stop offset="0.0" stop-color="#7cb35a"/><stop offset="1.0" stop-color="#8a6a45"/></linearGradient></defs></svg>');
const $ = id => document.getElementById(id);
const el = (balise, texte) => Object.assign(document.createElement(balise), { textContent: texte });

function afficher(vue) {
  const titre = el("h2", "Formules à connaître");
  const revision = el("button", "");
  revision.type = "button"; revision.className = "action";
  let cache = false;
  const champs = [];
  const masquer = (c, oui) => { c.textContent = oui ? "Toucher pour voir" : c.dataset.f; c.style.opacity = oui ? ".55" : "1"; };
  revision.onclick = () => {
    cache = !cache;
    revision.textContent = cache ? "Tout afficher" : "Mode révision";
    champs.forEach(c => masquer(c, cache));
  };
  revision.textContent = "Mode révision";
  vue.replaceChildren(titre, revision);
  for (const [chapitre, liste] of Object.entries(FORMULES)) {
    const d = document.createElement("details");
    d.append(el("summary", chapitre));
    d.firstChild.style.cssText = "font-weight:700;font-size:19px;padding:12px 0;cursor:pointer";
    if (SCHEMAS[chapitre]) {
      const dessin = document.createElement("div");
      dessin.style.cssText = "background:#fff;border-radius:10px;padding:8px";
      dessin.innerHTML = `<svg viewBox="0 0 340 160" width="100%" role="img" aria-label="Schéma : ${chapitre}" style="font:14px system-ui,sans-serif">${SCHEMAS[chapitre]}</svg>`;
      d.appendChild(dessin);
    }
    for (const [nom, formule] of liste) {
      const carte = document.createElement("div");
      carte.style.cssText = "background:#fff;color:#1F2933;border-radius:10px;padding:10px 12px;margin:8px 0";
      const f = el("button", formule);
      f.type = "button"; f.dataset.f = formule;
      f.style.cssText = "display:block;width:100%;text-align:left;border:0;background:none;color:inherit;font:700 18px system-ui,sans-serif;padding:6px 0 0";
      f.onclick = () => { if (cache) masquer(f, f.textContent === formule); };
      champs.push(f);
      carte.append(el("small", nom), f);
      d.appendChild(carte);
    }
    vue.appendChild(d);
  }
  vue.appendChild(el("p", "Vérifie les notations et les conditions d’application avec ton cours."));
}

const dock = $("dock");
if (!dock) return;
const vue = document.createElement("section");
vue.hidden = true;
$("vue-dico").after(vue);
afficher(vue);
for (const id of ["tab-jour", "tab-dico", "tab-classement"])
  $(id).addEventListener("click", () => { vue.hidden = true; });
const b = el("button", ""), i = el("span", "📐");
b.type = "button";
i.style.background = "#6c4fb3";
b.append(i, "Formules");
b.onclick = () => { $("tab-jour").click(); $("vue-terme").hidden = true; vue.hidden = false; scrollTo(0, 0); };
dock.appendChild(b);
})();
