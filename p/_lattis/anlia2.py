# Site ANLIA Nettoyage — V2 « à l'essentiel » (retour utilisateur 26/11 16h30 : trop long, trop de storytelling,
# cible 40-50 ans, compris en un coup d'œil). Identité Lattis conservée (polices, couleurs, boutons, héros en tuiles).
# Usage : python3 anlia2.py [dossier_sortie]   (défaut : p/anlia-nettoyage)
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

I = {  # icônes au trait, 48x48
 'vitre': '<rect x="8" y="6" width="32" height="36"/><path d="M24 6v36M8 24h32M13 15c4-3 8-3 11 0"/>',
 'sol': '<path d="M4 34l20-11 20 11-20 11z"/><path d="M14 28.5l20 11M34 28.5l-20 11"/><circle cx="30" cy="12" r="7"/><path d="M30 2v3"/>',
 'chantier': '<path d="M6 42V20L24 8l18 12v22z"/><path d="M18 42V30h12v12"/><path d="M34 4l3 3M40 10l3-1M38 3l1-2"/>',
 'bureau': '<path d="M8 42V6h20v36M28 42V18h14v24M13 12h4M19 12h4M13 19h4M19 19h4M13 26h4M19 26h4M33 24h4M33 31h4M4 42h40"/>',
 'commerce': '<path d="M4 16h40l-4-10H8zM7 16v26h34V16M19 42V28h10v14"/>',
 'copro': '<path d="M10 42V6h28v36M16 12h5M27 12h5M16 19h5M27 19h5M16 26h5M27 26h5M21 42v-8h6v8M4 42h40"/>',
 'logement': '<path d="M6 22L24 8l18 14M10 19v23h28V19"/><path d="M20 42V31h8v11M34 4v8"/><path d="M30 30l3 3 6-7"/>',
}
SERVICES = [
 ('vitre', 'Vitres', 'Particuliers et professionnels'),
 ('sol', 'Décapage des sols', 'Remise en état de tous types de sols'),
 ('chantier', 'Fin de chantier', 'Maisons, appartements, locaux'),
 ('bureau', 'Bureaux', 'Entretien ponctuel ou régulier'),
 ('commerce', 'Commerces et vitrines', 'Boutiques, vitrines, locaux'),
 ('copro', 'Copropriétés', 'Parties communes d\'immeubles'),
 ('logement', 'Avant vente ou location', 'Logement propre pour la visite'),
]
ATOUTS = [('Devis gratuit', 'Sans engagement'), ('Sous 24 à 48 h', 'Selon disponibilités'), ('Matériel pro', 'Produits professionnels'), ('Particuliers et pros', 'Ponctuel ou contrat')]
FAQ = [
 ('Le devis est-il gratuit ?', 'Oui, gratuit et sans engagement.'),
 ('En combien de temps venez-vous ?', 'En général sous 24 à 48 heures, selon les disponibilités.'),
 ('Apportez-vous le matériel ?', 'Oui, tout le matériel et les produits professionnels.'),
 ('Faites-vous des contrats réguliers ?', 'Oui, pour les bureaux, commerces et copropriétés.'),
]
LOGO_SVG = f'<path d="M20 4C13 14 8 20 8 26a12 12 0 0 0 24 0c0-6-5-12-12-22z" fill="none" stroke="{ACC}" stroke-width="3.5"/><path d="M14 27a6 6 0 0 0 6 6" stroke="#eeebe5" stroke-width="3" fill="none"/>'

CSS_ADD = '''
body{font-size:18px}
.hero{height:auto;min-height:0}.hero .w{height:auto;min-height:min(100svh,860px);padding-top:120px;padding-bottom:56px;gap:24px}
.hero h1{font-size:clamp(54px,8.6vw,138px);line-height:.9}
.hero .sub{font-size:clamp(19px,1.7vw,23px);color:#fff;max-width:30ch;font-weight:500;line-height:1.45}
.hero .acts .btn{height:62px;font-size:16px;padding:0 30px}
.ticks{display:flex;flex-wrap:wrap;gap:10px 26px;font-weight:600;font-size:17px;color:#fff}
.ticks span{display:flex;align-items:center;gap:9px}.ticks span::before{content:"";width:20px;height:20px;flex:none;border-radius:50%;background:var(--tuile) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'%3E%3Cpath d='M5 10.5l3 3 7-7' fill='none' stroke='white' stroke-width='2.4'/%3E%3C/svg%3E") center/100% no-repeat}
.sec{padding-block:clamp(64px,8vw,110px)}
.sec h2{font:800 clamp(40px,5vw,76px)/.92 var(--d);text-transform:uppercase;margin-bottom:clamp(28px,4vw,48px)}
.sec h2 em{font-style:normal;color:var(--tuile)}
.light{background:var(--craie);color:var(--ardoise)}
.grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.svc{background:#fff;border:1px solid var(--line-d);padding:26px 22px;display:grid;gap:10px;align-content:start}
.svc svg{width:48px;height:48px;fill:none;stroke:var(--tuile);stroke-width:2.2;stroke-linejoin:round;stroke-linecap:round}
.svc h3{font:800 30px/1 var(--d);text-transform:uppercase}
.svc p{font-size:16.5px;color:#4a5058;line-height:1.4}
.svc.cta{background:var(--tuile);color:#fff;border:0;text-decoration:none}.svc.cta p{color:#fff}.svc.cta svg{stroke:#fff}
.atouts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1px;background:var(--line)}
.atouts div{background:var(--ardoise2);padding:30px 24px;display:grid;gap:6px}
.atouts b{font:800 34px/1 var(--d);text-transform:uppercase;color:var(--craie)}
.atouts span{color:var(--zinc-l);font-size:16.5px}
.form2{display:grid;grid-template-columns:.9fr 1.1fr;gap:clamp(30px,5vw,80px);align-items:start}
.form2 .intro{display:grid;gap:20px}
.form2 .intro p{color:var(--zinc-l);font-size:19px;max-width:34ch}
.bigtel{font:800 clamp(40px,4.6vw,64px)/1 var(--d);color:var(--tuile);display:inline-block}
.fields{display:grid;gap:16px}
.fields label{display:grid;gap:8px;font-size:16px;font-weight:600;color:var(--zinc-l)}
.fields input,.fields select{height:58px;padding:0 16px;background:var(--ardoise2);border:1px solid rgba(238,235,229,.28);color:var(--craie);font:500 18px var(--t);border-radius:0;width:100%;-webkit-appearance:none;appearance:none}
.fields select{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 20'%3E%3Cpath d='M5 8l5 5 5-5' fill='none' stroke='%23eeebe5' stroke-width='2'/%3E%3C/svg%3E");background-repeat:no-repeat;background-position:right 16px center;background-size:20px}
.fields input:focus,.fields select:focus{outline:2px solid var(--tuile);outline-offset:1px}
.fields .btn{height:62px;justify-content:center;font-size:16px}
.fields .note{font-size:14px;color:var(--zinc)}
.err{color:#ff9b9b;font-size:16px}.done{color:#9fe0b0;font-size:17px;font-weight:600}
.zone2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.zone2 div{background:#fff;border:1px solid var(--line-d);padding:28px 24px;display:grid;gap:10px}
.zone2 h3{font:800 44px/1 var(--d);text-transform:uppercase}.zone2 h3 small{font:700 15px var(--t);color:var(--tuile);margin-left:10px;letter-spacing:.04em}
.zone2 p{color:#4a5058;font-size:16.5px;line-height:1.5}
.zone .w{display:block}
.faq2 details{border-top:1px solid var(--line);padding-block:20px}
.faq2 summary{font-weight:700;font-size:19px;cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:20px}
.faq2 summary::after{content:"+";color:var(--tuile);font-size:26px;line-height:1}.faq2 details[open] summary::after{content:"–"}
.faq2 p{color:var(--zinc-l);margin-top:10px}
.faq2 .cols2{display:grid;grid-template-columns:.8fr 1.2fr;gap:clamp(30px,5vw,80px)}
.ft .cols{grid-template-columns:1.4fr 1fr 1fr}
[data-r]{opacity:0;transform:translateY(24px);transition:opacity .8s var(--ease),transform .8s var(--ease)}[data-r].in{opacity:1;transform:none}
.photos{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px;background:var(--ardoise);position:relative}
.photos figure{position:relative;margin:0;aspect-ratio:4/3;overflow:hidden}.photos img{width:100%;height:100%;object-fit:cover;display:block}
.photos figcaption{position:absolute;left:0;bottom:0;padding:10px 16px;background:var(--ardoise);font:800 26px/1 var(--d);text-transform:uppercase}
.photos small{position:absolute;right:10px;top:8px;font-size:12px;color:#fff;opacity:.85;text-shadow:0 1px 3px #000}
.hero::after{background:linear-gradient(180deg,rgba(21,24,28,.6) 0%,rgba(21,24,28,.35) 40%,rgba(21,24,28,.9) 100%),linear-gradient(90deg,rgba(21,24,28,.85),rgba(21,24,28,.1) 70%)}
.ml{border-top:1px solid var(--line);padding-block:16px;font-size:14px;color:var(--zinc)}.ml summary{cursor:pointer;font-weight:600}.ml p{margin-top:8px;max-width:80ch;line-height:1.6}
@media (max-width:980px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}.atouts{grid-template-columns:repeat(2,minmax(0,1fr))}.form2,.faq2 .cols2{grid-template-columns:1fr}.hero .w{padding-top:104px;min-height:0}.ft .cols>div:first-child{grid-column:1/-1}}
@media (max-width:600px){.photos{grid-template-columns:1fr 1fr}.photos figure:first-child{grid-column:1/-1}.photos figcaption{font-size:20px;padding:8px 12px}.grid{grid-template-columns:1fr 1fr;gap:10px}.svc{padding:18px 14px}.svc h3{font-size:23px}.svc p{font-size:15px}.svc svg{width:38px;height:38px}.zone2{grid-template-columns:1fr}.atouts b{font-size:26px}.atouts div{padding:22px 16px}.hero .acts{display:grid;grid-template-columns:1fr;width:100%}.hero .acts .btn{justify-content:center}.ticks{font-size:16px}}
@media (prefers-reduced-motion:reduce){[data-r]{opacity:1;transform:none}}
'''

JS = r'''(function(){
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches,d=document,$=function(s){return d.querySelector(s)},$$=function(s){return [].slice.call(d.querySelectorAll(s))};
var tiles=$('#tiles'),C=innerWidth<700?5:10,R=innerWidth<700?7:6;
tiles.style.setProperty('--c',C);tiles.style.setProperty('--r',R);
for(var y=0;y<R;y++)for(var x=0;x<C;x++){var i=d.createElement('i');i.style.backgroundPosition=(x/(C-1)*100)+'% '+(y/(R-1)*100)+'%';tiles.appendChild(i);}
var hd=$('#hd');function onS(){hd.classList.toggle('solid',scrollY>40)}addEventListener('scroll',onS,{passive:true});onS();
if('IntersectionObserver' in window&&!reduce){var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target)}})},{rootMargin:'0px 0px -8% 0px'});$$('[data-r]').forEach(function(el,k){el.style.transitionDelay=(k%4)*60+'ms';io.observe(el)})}else $$('[data-r]').forEach(function(el){el.classList.add('in')});
if(!reduce&&window.gsap){gsap.timeline({defaults:{ease:'expo.out'}}).from('#tiles i',{rotateX:-92,opacity:0,duration:1,stagger:{grid:[R,C],from:'start',axis:'y',amount:.7}}).from('#h1 .ln>span',{yPercent:110,duration:1.1,stagger:.08},'-=.5').from('[data-in]',{y:20,opacity:0,duration:.9,stagger:.07},'-=.7');}
var f=$('#form'),b=$('#send'),ok=$('#done'),ko=$('#err');
b.addEventListener('click',function(){var nom=f.nom.value.trim(),tel=f.tel.value.trim();ko.hidden=true;
 if(!nom||tel.replace(/\D/g,'').length<10){ko.textContent='Merci d\'indiquer votre nom et votre numéro de téléphone.';ko.hidden=false;return;}
 var dt={'form-name':'devis',nom:nom,telephone:tel,prestation:f.prestation.value,ville:f.ville.value.trim()};
 var body=Object.keys(dt).map(function(k){return encodeURIComponent(k)+'='+encodeURIComponent(dt[k])}).join('&');b.disabled=true;
 fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:body}).then(function(r){if(!r.ok)throw 0;ok.hidden=false;b.hidden=true;})
 .catch(function(){b.disabled=false;location.href='mailto:MAIL?subject=Demande%20de%20devis&body='+encodeURIComponent('Nom : '+nom+'\nTéléphone : '+tel+'\nPrestation : '+dt.prestation+'\nVille : '+dt.ville);});
});})();'''.replace('MAIL', MAIL)

def build():
    os.makedirs(OUT + '/img', exist_ok=True)
    if os.path.isdir(OUT + '/fonts'): shutil.rmtree(OUT + '/fonts')
    shutil.copytree(LATTIS + '/fonts', OUT + '/fonts')
    for n in ['bm1', 'bm2']:
        if os.path.exists(f'{OUT}/img/{n}.webp'): os.remove(f'{OUT}/img/{n}.webp')
    for n in ['net-equipe', 'net-vitre', 'net-bureau', 'net-sol']: shutil.copy(f'{ROOT}/_img/{n}.webp', f'{OUT}/img/{n}.webp')
    css = open(H + '/base.css').read()
    css = (css.replace('--tuile:#c4532f', f'--tuile:{ACC}').replace('--tuile-hi:#d9643c', f'--tuile-hi:{ACC_HI}')
              .replace('196,83,47', ACC_RGB).replace('url(img/toit.webp)', 'url(img/net-equipe.webp)')) + CSS_ADD
    logo = f'<svg viewBox="0 0 40 40" aria-hidden="true">{LOGO_SVG}</svg>ANLIA'
    h1 = ''.join(f'<span class="ln"><span>{l}</span></span>' for l in ['Entreprise', 'de nettoyage', '<em>Mulhouse · Besançon</em>'])
    svcs = ''.join(f'<div class="svc" data-r><svg viewBox="0 0 48 48" aria-hidden="true">{I[k]}</svg><h3>{e(t)}</h3><p>{e(p)}</p></div>' for k, t, p in SERVICES)
    svcs += f'<a class="svc cta" href="#devis" data-r><svg viewBox="0 0 48 48" aria-hidden="true"><path d="M8 24h30M28 14l10 10-10 10"/></svg><h3>Devis gratuit</h3><p>Réponse rapide</p></a>'
    atouts = ''.join(f'<div data-r><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in ATOUTS)
    opts = ''.join(f'<option>{e(t)}</option>' for _, t, _ in SERVICES) + '<option>Autre</option>'
    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(r)}</p></details>' for q, r in FAQ)
    TM = 'Illzach, Kingersheim, Wittenheim, Riedisheim, Rixheim, Brunstatt-Didenheim, Cernay, Thann, Guebwiller, Altkirch, Saint-Louis…'
    TB = 'École-Valentin, Saint-Vit, Saône, Pouilley-les-Vignes, Marchaux, Ornans, Baume-les-Dames…'
    ld = {'@context': 'https://schema.org', '@type': 'LocalBusiness', 'name': NAME, 'telephone': '+33749308354', 'email': MAIL,
          'description': 'Entreprise de nettoyage à Mulhouse et Besançon : vitres, décapage des sols, fin de chantier, bureaux, commerces, copropriétés.',
          'areaServed': [{'@type': 'City', 'name': 'Mulhouse'}, {'@type': 'City', 'name': 'Besançon'}]}
    page = f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ANLIA Nettoyage · Entreprise de nettoyage à Mulhouse et Besançon</title>
<meta name="description" content="Nettoyage de vitres, sols, fin de chantier, bureaux, commerces et copropriétés à Mulhouse et Besançon. Particuliers et pros. Devis gratuit, intervention sous 24 à 48 h. 07 49 30 83 54.">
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
  <nav class="nav" aria-label="Navigation"><a href="#services">Prestations</a><a href="#zone">Secteur</a><a href="#devis">Devis</a></nav>
  <a class="urg" href="{TELH}"><i></i>{TEL}</a>
  <a class="btn go" href="#devis"><span>Devis gratuit</span></a>
</div></header>

<main id="top">
<section class="hero" aria-label="Accueil">
  <div class="tiles" id="tiles" aria-hidden="true"></div>
  <div class="w">
    <h1 id="h1" aria-label="Entreprise de nettoyage, Mulhouse et Besançon">{h1}</h1>
    <p class="sub" data-in>Vitres, sols, fin de chantier, bureaux, commerces et copropriétés. Pour les particuliers et les professionnels.</p>
    <div class="ticks" data-in><span>Devis gratuit</span><span>Intervention sous 24 à 48 h</span><span>Matériel professionnel</span></div>
    <div class="acts" data-in><a class="btn go" href="{TELH}"><span>Appeler le {TEL}</span></a><a class="btn ghost" href="#devis"><span>Demander un devis</span></a></div>
  </div>
</section>

<section class="sec light" id="services">
  <div class="w">
    <h2>Nos <em>prestations</em></h2>
    <div class="grid">{svcs}</div>
  </div>
</section>

<section class="photos" aria-label="Photos"><figure data-r><img src="img/net-vitre.webp" alt="Nettoyage d'une vitre à la raclette" loading="lazy"><figcaption>Vitres</figcaption></figure><figure data-r><img src="img/net-bureau.webp" alt="Aspiration de la moquette d'un bureau" loading="lazy"><figcaption>Bureaux</figcaption></figure><figure data-r><img src="img/net-sol.webp" alt="Nettoyage d'un sol carrelé" loading="lazy"><figcaption>Sols</figcaption></figure><small>Photos d'illustration</small></section>

<section class="atouts-wrap" aria-label="Nos engagements"><div class="atouts">{atouts}</div></section>

<section class="sec devis" id="devis">
  <div class="w form2">
    <div class="intro">
      <h2 style="margin:0">Devis <em>gratuit</em></h2>
      <p>Le plus simple : appelez-nous.</p>
      <a class="bigtel" href="{TELH}">{TEL}</a>
      <p>Ou laissez votre numéro, on vous rappelle.</p>
    </div>
    <form id="form" name="devis" method="POST" data-netlify="true" netlify-honeypot="bot" novalidate onsubmit="return false" class="fields">
      <input type="hidden" name="form-name" value="devis"><p hidden><label>Ne pas remplir <input name="bot"></label></p>
      <label>Votre nom<input name="nom" autocomplete="name" required></label>
      <label>Votre téléphone<input name="tel" type="tel" autocomplete="tel" inputmode="tel" required></label>
      <label>Ce dont vous avez besoin<select name="prestation">{opts}</select></label>
      <label>Votre ville<input name="ville" autocomplete="address-level2"></label>
      <button class="btn go" type="button" id="send"><span>Être rappelé</span></button>
      <p class="err" id="err" hidden></p>
      <p class="done" id="done" hidden>Merci, c'est envoyé. On vous rappelle rapidement.</p>
      <p class="note">Vous pouvez aussi écrire à <a href="mailto:{MAIL}" style="text-decoration:underline">{MAIL}</a></p>
    </form>
  </div>
</section>

<section class="sec light zone" id="zone">
  <div class="w">
    <h2>Où <em>intervenons-nous ?</em></h2>
    <div class="zone2">
      <div data-r><h3>Mulhouse<small>+ 30 km</small></h3><p>{TM}</p></div>
      <div data-r><h3>Besançon<small>+ 30 km</small></h3><p>{TB}</p></div>
    </div>
  </div>
</section>

<section class="sec faq2">
  <div class="w cols2">
    <h2>Questions <em>fréquentes</em></h2>
    <div>{faq}</div>
  </div>
</section>
</main>

<footer class="ft">
  <div class="w">
    <div class="cols">
      <div><a class="logo" href="#top">{logo}</a><p style="margin-top:14px;max-width:32ch;line-height:1.6">Entreprise de nettoyage pour particuliers et professionnels.</p></div>
      <div><h4>Contact</h4><a href="{TELH}">{TEL}</a><a href="mailto:{MAIL}">{MAIL}</a></div>
      <div><h4>Secteur</h4><p>Mulhouse et 30 km autour</p><p>Besançon et 30 km autour</p></div>
    </div>
  </div>
  <div class="w"><details class="ml"><summary>Mentions légales</summary><p>ANLIA, SAS (nom commercial ANLIA Nettoyage). Siège : 12 rue de la Sablonnière, 68120 Pfastatt. SIREN 929 108 611, SIRET 929 108 611 00021, RCS Mulhouse. Président et directeur de la publication : Idir Djorf. Contact : 07 49 30 83 54, anlianettoyage@gmail.com. Hébergement du site : Netlify, Inc., San Francisco, Californie, États-Unis (www.netlify.com). Photos d'illustration : Pexels et Unsplash (licences libres).</p></details></div>
  <div class="w"><div class="cp"><span>© ANLIA Nettoyage · SIRET 929 108 611 00021</span><span>Site réalisé par <a href="https://agenceturbo.fr">Agence Turbo</a></span></div></div>
</footer>

<div class="dock"><a class="btn ghost" href="{TELH}"><span>Appeler</span></a><a class="btn go" href="#devis"><span>Devis gratuit</span></a></div>
<script src="lib/gsap.min.js"></script>
<script>{JS}</script>
</body>
</html>
'''
    os.makedirs(OUT + '/lib', exist_ok=True)
    for f in ['ScrollTrigger.min.js', 'lenis.min.js']:
        if os.path.exists(f'{OUT}/lib/{f}'): os.remove(f'{OUT}/lib/{f}')
    shutil.copy(f'{REPO}/lib/gsap.min.js', f'{OUT}/lib/gsap.min.js')
    open(OUT + '/index.html', 'w').write(page)
    print(OUT)

build()
