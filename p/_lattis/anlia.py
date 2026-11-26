# Site réel d'ANLIA Nettoyage (société de l'utilisateur), style Lattis validé le 24/10/2026.
# CSS/JS Lattis repris tels quels ; textes, accent, visuels et formulaire réel adaptés.
# Usage : python3 anlia.py [dossier_sortie]   (défaut : p/anlia-nettoyage)
import os, shutil, sys, html, json
H = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(H)
REPO = os.path.dirname(ROOT)
LATTIS = os.path.join(REPO, 'premium', 'lattis-couverture')
e = html.escape

OUT = sys.argv[1] if len(sys.argv) > 1 else f'{ROOT}/anlia-nettoyage'
NAME = 'ANLIA Nettoyage'
TEL = '07 49 30 83 54'; TELH = 'tel:+33749308354'
MAIL = 'anlianettoyage@gmail.com'
ACC, ACC_HI, ACC_RGB = '#2f9fc4', '#45b3d6', '47,159,196'

# Visuels : photos libres déjà dans le dépôt (p/_img) ou illustrations SVG en attendant les photos de l'entreprise.
SVG = {
 'vitre': '<svg viewBox="0 0 400 500" class="ill" aria-hidden="true"><rect width="400" height="500" fill="#1d2127"/><rect x="60" y="60" width="280" height="380" fill="#233847" stroke="#8b939c" stroke-width="10"/><path d="M200 60v380M60 250h280" stroke="#8b939c" stroke-width="8"/><path d="M80 120c40-30 90-30 130 0s90 30 110 0" fill="none" stroke="ACC" stroke-width="6" opacity=".9"/><path d="M80 190c40-30 90-30 130 0s90 30 110 0" fill="none" stroke="ACC" stroke-width="6" opacity=".6"/><path d="M80 320c40-30 90-30 130 0s90 30 110 0" fill="none" stroke="ACC" stroke-width="6" opacity=".35"/><g transform="rotate(-18 270 300)"><rect x="200" y="290" width="150" height="14" rx="3" fill="#eeebe5"/><rect x="268" y="304" width="14" height="110" fill="#c9cfd4"/></g><path d="M110 100l10 10M300 380l12 12M120 400l-8 8" stroke="#eeebe5" stroke-width="4"/></svg>',
 'bureau': '<svg viewBox="0 0 400 500" class="ill" aria-hidden="true"><rect width="400" height="500" fill="#1d2127"/><path d="M60 460V110h160v350M220 460V200h120v260" fill="#233847" stroke="#8b939c" stroke-width="8"/><g fill="ACC" opacity=".85"><rect x="85" y="140" width="40" height="40"/><rect x="155" y="140" width="40" height="40"/><rect x="85" y="210" width="40" height="40"/><rect x="155" y="210" width="40" height="40" opacity=".4"/><rect x="85" y="280" width="40" height="40" opacity=".4"/><rect x="155" y="280" width="40" height="40"/><rect x="245" y="230" width="30" height="30"/><rect x="290" y="230" width="30" height="30" opacity=".4"/><rect x="245" y="290" width="30" height="30" opacity=".4"/><rect x="290" y="290" width="30" height="30"/></g><rect x="110" y="380" width="60" height="80" fill="#eeebe5"/><path d="M30 460h340" stroke="#8b939c" stroke-width="8"/></svg>',
 'sol': '<svg viewBox="0 0 400 500" class="ill" aria-hidden="true"><rect width="400" height="500" fill="#1d2127"/><g stroke="#8b939c" stroke-width="3" fill="none"><path d="M0 300l200-110 200 110-200 110z"/><path d="M50 272.5l200 110M100 245l200 110M150 217.5l200 110M350 272.5l-200 110M300 245l-200 110M250 217.5l-200 110"/></g><path d="M0 300l200-110 100 55-200 110z" fill="ACC" opacity=".22"/><circle cx="240" cy="160" r="54" fill="none" stroke="#eeebe5" stroke-width="10"/><circle cx="240" cy="160" r="20" fill="ACC"/><rect x="232" y="40" width="16" height="80" fill="#c9cfd4"/><path d="M150 330l8-8M175 360l6-6M120 300l10-10" stroke="#eeebe5" stroke-width="4"/></svg>',
}

CARDS = [
 {'v': 'vitre', 't': 'Vitres et vitrines', 'p': 'Vitres, baies vitrées et vitrines de commerces, pour les particuliers comme pour les professionnels.', 'li': ['Particuliers', 'Professionnels', 'Vitrines']},
 {'v': 'img:bm2', 'alt': 'Salle de bain neuve, propre et prête à vivre', 't': 'Fin de chantier', 'p': 'Maisons, appartements et locaux professionnels : on enlève poussières, traces de peinture et résidus pour une remise des clés impeccable.', 'li': ['Maisons', 'Appartements', 'Locaux pros']},
 {'v': 'bureau', 't': 'Bureaux, commerces, copropriétés', 'p': "Entretien régulier ou ponctuel de vos bureaux, commerces et parties communes d'immeubles.", 'li': ['Bureaux', 'Commerces', 'Parties communes']},
 {'v': 'img:bm1', 'alt': 'Salle de bain lumineuse et propre', 'p': 'Un logement propre avant une vente, une visite ou une mise en location : il se présente mieux et se loue plus facilement.', 't': 'Avant vente ou location', 'li': ['Vente', 'Visite', 'Mise en location']},
 {'v': 'sol', 't': 'Décapage des sols', 'p': 'Décapage et remise en état de tous types de sols, avec du matériel et des produits professionnels.', 'li': ['Décapage', 'Remise en état', 'Tous sols']},
]

STEPS = [
 ('Devis gratuit', "Vous nous appelez ou remplissez le formulaire. On fait le point sur le lieu, la surface et ce qu'il faut nettoyer."),
 ('Rendez-vous rapide', 'Intervention possible sous 24 à 48 heures, selon les disponibilités.'),
 ('Le bon matériel', 'Matériel et produits professionnels, adaptés à chaque surface : vitre, sol, sanitaires, bureaux.'),
 ('Seul ou en équipe', "Un intervenant ou une équipe selon la taille du chantier, pour aller vite sans bâcler."),
 ('Contrôle avec vous', "On vérifie le résultat ensemble avant de partir. Ponctuel ou en contrat d'entretien régulier."),
]

# Dessin « une vitre en cinq passes » qui se trace au défilement (5 calques comme la coupe de toit Lattis)
ANAT = ('<g class="ly l1" stroke="#8b939c" stroke-width="10"><path d="M120 370V40h400v330z"/><path d="M60 370h520"/></g>'
        '<g class="ly l2" stroke="#5f7fa6" stroke-width="6"><path d="M320 40v330M120 205h400"/></g>'
        '<g class="ly l3" stroke="#c9cfd4" stroke-width="5"><path d="M150 90c50-30 100-30 150 0M340 90c50-30 100-30 150 0M150 260c50-30 100-30 150 0M340 260c50-30 100-30 150 0"/></g>'
        '<g class="ly l4" stroke="#eeebe5" stroke-width="5"><path d="M160 150h130M350 150h130M160 320h130M350 320h130" stroke-dasharray="2 22"/></g>'
        '<g class="ly l5" stroke="ACC" stroke-width="10"><path d="M180 110l40-40M200 130l70-70M380 290l40-40M400 310l70-70"/></g>')

TOWNS_M = ['Mulhouse', 'Illzach', 'Kingersheim', 'Wittenheim', 'Riedisheim', 'Rixheim', 'Brunstatt-Didenheim', 'Pfastatt', 'Cernay', 'Thann', 'Guebwiller', 'Altkirch', 'Saint-Louis']
TOWNS_B = ['Besançon', 'École-Valentin', 'Saint-Vit', 'Saône', 'Pouilley-les-Vignes', 'Marchaux', 'Ornans', 'Baume-les-Dames']

FAQ = [
 ('Le devis est-il gratuit ?', 'Oui, le devis est gratuit et personnalisé. Appelez le 07 49 30 83 54 ou remplissez le formulaire, on vous rappelle.'),
 ('En combien de temps pouvez-vous intervenir ?', 'En général sous 24 à 48 heures, selon les disponibilités.'),
 ('Travaillez-vous pour les particuliers ?', 'Oui, pour les particuliers comme pour les professionnels, en intervention ponctuelle ou en contrat d\'entretien régulier.'),
 ('Où intervenez-vous ?', 'À Mulhouse et dans un rayon de 30 km, et à Besançon et dans un rayon de 30 km. Nous venons chez vous, nous n\'avons pas de local qui reçoit du public.'),
 ('Apportez-vous le matériel ?', 'Oui, nous venons avec notre matériel et nos produits professionnels.'),
]

LOGO_SVG = f'<path d="M20 4C13 14 8 20 8 26a12 12 0 0 0 24 0c0-6-5-12-12-22z" fill="none" stroke="{ACC}" stroke-width="3.5"/><path d="M14 27a6 6 0 0 0 6 6" stroke="#eeebe5" stroke-width="3" fill="none"/>'

def vis(k, i):
    if k['v'].startswith('img:'):
        n = k['v'][4:]
        return f'<img src="img/{n}.webp" alt="{e(k["alt"])}" loading="lazy">'
    return SVG[k['v']].replace('ACC', ACC)

def build():
    os.makedirs(OUT + '/img', exist_ok=True)
    if os.path.isdir(OUT + '/fonts'): shutil.rmtree(OUT + '/fonts')
    shutil.copytree(LATTIS + '/fonts', OUT + '/fonts')
    for n in ['bm1', 'bm2']: shutil.copy(f'{ROOT}/_img/{n}.webp', f'{OUT}/img/{n}.webp')
    css = open(H + '/base.css').read()
    css = (css.replace('--tuile:#c4532f', f'--tuile:{ACC}').replace('--tuile-hi:#d9643c', f'--tuile-hi:{ACC_HI}')
              .replace('196,83,47', ACC_RGB).replace('url(img/toit.webp)', 'url(img/bm2.webp)'))
    css += ('.cut .l4{stroke-linecap:butt}.hero{height:auto;min-height:100svh}.hero .w{height:auto;min-height:100svh;padding-top:120px}'
            '@media (max-width:980px){.hero .w{padding-top:110px}.ft .cols>div:first-child{grid-column:1/-1}}'
            '.ft .big{font-size:clamp(56px,14vw,240px)}'
            '.card .ph svg.ill{width:100%;height:100%;display:block;transform:scale(1.18)}'
            '.who{display:grid;grid-template-columns:1fr 1fr;gap:12px}.who label{display:grid;gap:6px;font-size:13px;font-weight:600;color:var(--zinc-l)}'
            '.who input{height:52px;padding:0 14px;background:transparent;border:1px solid var(--line);color:var(--craie);font:500 16px var(--t);border-radius:0}'
            '.who input:focus{outline:2px solid var(--tuile);outline-offset:1px}.who .full{grid-column:1/-1}'
            '@media (max-width:600px){.who{grid-template-columns:1fr}}'
            '.towns h3{flex-basis:100%;font:700 12px/1 var(--t);letter-spacing:.22em;text-transform:uppercase;color:var(--tuile);margin-top:18px}'
            '.zone .lead{color:#4a5058;max-width:30ch;margin-top:18px;font-size:17px}'
            '.err{color:#e88;font-size:14px}')
    js = open(H + '/base.js').read()
    # Le formulaire de devis envoie vraiment la demande (Netlify Forms) ; sinon il ouvre l'e-mail prérempli.
    js = js.replace("$('#send').addEventListener('click',function(){$('#done').hidden=false;bump($('#done'));});", '')
    js += r'''
(function(){var f=document.getElementById('form'),b=document.getElementById('send'),ok=document.getElementById('done'),ko=document.getElementById('err');
function v(s){var x=document.querySelector(s);return x?x.textContent:''}
b.addEventListener('click',function(){var nom=f.nom.value.trim(),tel=f.tel.value.trim();ko.hidden=true;
 if(!nom||tel.replace(/\D/g,'').length<10){ko.textContent='Indiquez votre nom et un numéro de téléphone valide.';ko.hidden=false;return;}
 var d={'form-name':'devis',nom:nom,telephone:tel,ville:f.ville.value.trim(),lieu:v('#tType'),surface:v('#tSurf'),prestation:v('#tSit')};
 var body=Object.keys(d).map(function(k){return encodeURIComponent(k)+'='+encodeURIComponent(d[k])}).join('&');
 b.disabled=true;
 fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:body}).then(function(r){if(!r.ok)throw 0;ok.hidden=false;b.hidden=true;})
 .catch(function(){b.disabled=false;var t='Demande de devis%0D%0A'+Object.keys(d).slice(1).map(function(k){return k+' : '+encodeURIComponent(d[k])}).join('%0D%0A');location.href='mailto:''' + MAIL + r'''?subject=Demande%20de%20devis&body='+t;});
});})();'''
    logo = f'<svg viewBox="0 0 40 40" aria-hidden="true">{LOGO_SVG}</svg>ANLIA'
    band = ''.join(f'<span>{e(w)}</span>' for w in ['Vitres', 'Fin de chantier', 'Bureaux', 'Décapage des sols', 'Copropriétés', 'Vitrines', 'Devis gratuit'] * 2)
    h1 = ''.join(f'<span class="ln"><span>{l}</span></span>' for l in ['Propre,', 'net,', '<em>sans souci.</em>'])
    steps = ''.join(f'<div class="step{" on" if i == 0 else ""}"><b>{i+1}</b><h3>{e(t)}</h3><p>{e(p)}</p></div>' for i, (t, p) in enumerate(STEPS))
    cards = ''.join(f'<article class="card"><div class="ph"><span class="n">{i+1:02d}</span>{vis(k, i)}</div><h3>{e(k["t"])}</h3><p>{e(k["p"])}</p><ul>{"".join(f"<li>{e(x)}</li>" for x in k["li"])}</ul></article>' for i, k in enumerate(CARDS))
    OPTS = [('Maison, appartement', '<path d="M5 27V13L23 3l18 10v14zM18 27v-8h10v8"/>'),
            ('Bureaux', '<path d="M4 28V4h20v24M24 28V12h18v16M9 9h4M15 9h4M9 15h4M15 15h4M29 17h4M35 17h4M2 28h42"/>'),
            ('Commerce', '<path d="M3 12h40l-3-8H6zM5 12v16h36V12M17 28v-9h12v9"/>'),
            ('Copropriété', '<path d="M8 28V4h30v24M14 9h5M27 9h5M14 15h5M27 15h5M14 21h5M27 21h5M3 28h40"/>')]
    opts = ''.join(f'<button type="button" class="opt" aria-pressed="{"true" if i == 0 else "false"}" data-v="{e(v)}"><svg viewBox="0 0 46 30">{svg}</svg><span>{e(v)}</span></button>' for i, (v, svg) in enumerate(OPTS))
    CHIPS = ['Vitres', 'Fin de chantier', 'Entretien régulier', 'Décapage des sols', 'Avant vente ou location']
    chips = ''.join(f'<button type="button" class="chip" aria-pressed="{"true" if i == 0 else "false"}" data-v="{e(v)}">{e(v)}</button>' for i, v in enumerate(CHIPS))
    towns = '<h3>Secteur Mulhouse · 30 km</h3>' + ''.join(f'<span>{e(t)}</span>' for t in TOWNS_M) + '<h3>Secteur Besançon · 30 km</h3>' + ''.join(f'<span>{e(t)}</span>' for t in TOWNS_B)
    faq = ''.join(f'<details><summary>{e(q)}</summary><div class="a"><p>{e(r)}</p></div></details>' for q, r in FAQ)
    big = ''.join(f'<span>{ch}</span>' for ch in 'ANLIA')
    nav = ''.join(f'<a href="#{h}">{e(t)}</a>' for h, t in [('services', 'Prestations'), ('methode', 'Méthode'), ('devis', 'Devis'), ('zone', 'Secteur')])
    ld = {'@context': 'https://schema.org', '@type': 'HouseCleaning' if False else 'LocalBusiness', 'name': NAME, 'telephone': '+33749308354', 'email': MAIL,
          'description': 'Entreprise de nettoyage à Mulhouse et Besançon : vitres, fin de chantier, bureaux, commerces, copropriétés, décapage des sols.',
          'areaServed': [{'@type': 'City', 'name': t} for t in TOWNS_M + TOWNS_B], 'priceRange': 'Devis gratuit'}
    page = f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>ANLIA Nettoyage · Entreprise de nettoyage à Mulhouse et Besançon</title>
<meta name="description" content="ANLIA Nettoyage : vitres, fin de chantier, bureaux, commerces, copropriétés et décapage des sols à Mulhouse et Besançon (30 km). Particuliers et pros. Devis gratuit, intervention sous 24 à 48 h.">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#15181c">
<link rel="preload" href="fonts/bigshoulders-normal-500-900.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="fonts/bigshoulders.css">
<link rel="stylesheet" href="fonts/manrope.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{css}</style>
</head>
<body>
<header class="hd" id="hd"><div class="w">
  <a class="logo" href="#top" aria-label="{NAME}, accueil">{logo}</a>
  <nav class="nav" aria-label="Navigation">{nav}</nav>
  <a class="urg" href="{TELH}"><i></i>{TEL}</a>
  <a class="btn go" href="#devis" data-mag><span>Devis gratuit</span></a>
</div></header>

<main id="top">
<section class="hero" aria-label="Accueil">
  <div class="tiles" id="tiles" aria-hidden="true"></div>
  <div class="w">
    <p class="k" data-in><b>●</b>&nbsp; Entreprise de nettoyage · Mulhouse · Besançon</p>
    <h1 id="h1" aria-label="Propre, net, sans souci.">{h1}</h1>
    <div class="row">
      <p data-in>Vitres, fin de chantier, bureaux, commerces, copropriétés et sols. Pour les particuliers et les professionnels, avec une intervention possible sous 24 à 48 heures.</p>
      <div class="acts" data-in><a class="btn go" href="#devis" data-mag><span>Devis gratuit</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a><a class="btn ghost" href="{TELH}"><span>Appeler</span></a></div>
    </div>
  </div>
  <div class="scroll" aria-hidden="true">Défiler</div>
</section>

<div class="band" aria-hidden="true"><div class="tr">{band}</div></div>

<section class="sv" id="services">
  <div class="w head">
    <div><p class="k" style="margin-bottom:22px"><b>01</b>&nbsp; Prestations</p><h2>Du sol <em>aux vitres.</em></h2></div>
    <p>Une seule entreprise pour tout nettoyer, en intervention ponctuelle ou en contrat d'entretien régulier.</p>
  </div>
  <div class="rail" id="rail">{cards}</div>
</section>

<section class="anat" id="methode">
  <div class="w">
    <div>
      <p class="k" style="margin-bottom:22px"><b>02</b>&nbsp; Méthode</p>
      <h2 style="margin-bottom:40px">Une intervention, <em>cinq étapes.</em></h2>
      <svg class="cut" id="cut" viewBox="0 0 640 400" role="img" aria-label="Une vitre nettoyée passe après passe">{ANAT.replace('ACC', ACC)}</svg>
    </div>
    <div class="steps" id="steps">{steps}</div>
  </div>
</section>

<section class="storm" id="vite">
  <canvas id="rain" aria-hidden="true"></canvas>
  <div class="flash" id="flash" aria-hidden="true"></div>
  <div class="w">
    <p class="k"><b>03</b>&nbsp; Rapidité</p>
    <h2 id="stormT">Besoin d'un nettoyage <span class="fl">rapide&nbsp;?</span></h2>
    <p>Une remise de clés, une visite, une ouverture de commerce ? Appelez-nous : on peut souvent intervenir sous 24 à 48 heures, selon les disponibilités.</p>
    <div class="acts"><a class="btn go" href="{TELH}" data-mag><span>Appeler le {TEL}</span></a><a class="btn ghost" href="#devis"><span>Demander un devis</span></a></div>
  </div>
</section>

<section class="devis" id="devis">
  <div class="w">
    <div class="intro">
      <p class="k"><b>04</b>&nbsp; Devis gratuit</p>
      <h2>Trois questions, <em>un rappel.</em></h2>
      <p>Répondez depuis votre téléphone : on vous rappelle avec un devis gratuit et personnalisé. Vous pouvez aussi nous écrire à <a href="mailto:{MAIL}" style="text-decoration:underline">{MAIL}</a>.</p>
    </div>
    <form id="form" name="devis" method="POST" data-netlify="true" netlify-honeypot="bot" novalidate onsubmit="return false">
      <input type="hidden" name="form-name" value="devis"><p hidden><label>Ne pas remplir <input name="bot"></label></p>
      <div class="q"><h3><small>01</small>Le lieu</h3><div class="opts" data-g="type">{opts}</div></div>
      <div class="q"><h3><small>02</small>Surface à nettoyer</h3>
        <div class="range"><output id="surfO">120<small>m²</small></output><input id="surf" type="range" min="20" max="1000" step="10" value="120" aria-label="Surface à nettoyer en mètres carrés"></div>
      </div>
      <div class="q"><h3><small>03</small>La prestation</h3><div class="chips" data-g="sit">{chips}</div></div>
      <div class="q"><h3><small>04</small>Vos coordonnées</h3><div class="who">
        <label>Nom<input name="nom" autocomplete="name" required></label>
        <label>Téléphone<input name="tel" type="tel" autocomplete="tel" inputmode="tel" required></label>
        <label class="full">Ville<input name="ville" autocomplete="address-level2"></label>
      </div></div>
      <div class="ticket" aria-live="polite">
        <div class="tt"><b>Votre demande</b><span>Devis gratuit</span></div>
        <dl><dt>Lieu</dt><dd id="tType">{e(OPTS[0][0])}</dd><dt>Surface</dt><dd id="tSurf">120 m²</dd><dt>Prestation</dt><dd id="tSit">{e(CHIPS[0])}</dd></dl>
        <button class="btn go" type="button" id="send"><span>Être rappelé</span></button>
        <p class="err" id="err" hidden></p>
        <p class="done" id="done" hidden>Merci, votre demande est bien partie. On vous rappelle rapidement.</p>
      </div>
    </form>
  </div>
</section>

<section class="zone" id="zone">
  <div class="w">
    <div><p class="k"><b>05</b>&nbsp; Secteur</p>
    <p class="lead">Nous intervenons chez vous, à Mulhouse et Besançon et dans un rayon de 30 km autour de chaque ville.</p></div>
    <div class="towns" id="towns">{towns}</div>
  </div>
</section>

<section class="faq">
  <div class="w">
    <h2>Avant <em>d'appeler.</em></h2>
    <div>{faq}</div>
  </div>
</section>
</main>

<footer class="ft">
  <div class="w">
    <div class="cols">
      <div><a class="logo" href="#top">{logo}</a><p style="margin-top:14px;max-width:32ch;line-height:1.6">Nettoyage de vitres, fin de chantier, bureaux, commerces, copropriétés et sols, pour les particuliers et les professionnels.</p></div>
      <div><h4>Contact</h4><a href="{TELH}">{TEL}</a><a href="mailto:{MAIL}">{MAIL}</a><a href="#devis">Devis gratuit</a></div>
      <div><h4>Prestations</h4>{''.join(f'<a href="#services">{e(k["t"])}</a>' for k in CARDS[:4])}</div>
      <div><h4>Secteur</h4><p>Mulhouse et 30 km autour</p><p>Besançon et 30 km autour</p><p>Intervention à domicile et sur site</p></div>
    </div>
  </div>
  <div class="big" id="big" aria-hidden="true">{big}</div>
  <div class="w"><div class="cp"><span>© ANLIA Nettoyage</span><span>Site réalisé par <a href="https://agenceturbo.fr">Agence Turbo</a></span></div></div>
</footer>

<div class="dock"><a class="btn ghost" href="{TELH}"><span>Appeler</span></a><a class="btn go" href="#devis"><span>Devis</span></a></div>

<script src="lib/gsap.min.js"></script>
<script src="lib/ScrollTrigger.min.js"></script>
<script src="lib/lenis.min.js"></script>
<script>{js}</script>
</body>
</html>
'''
    os.makedirs(OUT + '/lib', exist_ok=True)
    for f in ['gsap.min.js', 'ScrollTrigger.min.js', 'lenis.min.js']: shutil.copy(f'{REPO}/lib/{f}', f'{OUT}/lib/{f}')
    open(OUT + '/index.html', 'w').write(page)
    print(OUT)

build()
