#!/usr/bin/env python3
"""Génère les pages du site ANV. Usage : python3 _src/build.py (depuis la racine du dépôt).
Modifier les textes ici, jamais directement dans les .html."""
import html, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
V = '13'  # à augmenter quand le CSS ou le JS change
# Lien d'un formulaire de don en ligne ACTIF (HelloAsso par exemple). Vide = les boutons mènent à la page S'engager.
# Le 24/12/2026, la page HelloAsso d'ANV n'avait aucun formulaire ouvert.
DON_EN_LIGNE = ''
DON = DON_EN_LIGNE or 's-engager.html#don'
FORM = 'https://forms.gle/49jUmQCYAVXfT3759'
INSTA = 'https://www.instagram.com/aidons_nous_vivant/'
TIKTOK = 'https://www.tiktok.com/@aidons_nous_vivant'
MORINGA = '221711620021'  # WhatsApp des commandes Moringa Délices
PART = 'mailto:contact@anv-asso.org?subject=Proposition%20de%20partenariat'
EXT = ' target="_blank" rel="noopener"'

MENU = [('association', "L'association"), ('actions', 'Nos actions'), ('realisations', 'Sur le terrain'),
        ('s-engager', "S'engager"), ('contact', 'Contact')]

def img(name, alt, cls='', eager=False, pos=''):
    from PIL import Image
    w, h = Image.open(ROOT / f'images/photos/{name}.jpg').size
    big = 'sizes="(max-width:800px) 100vw, 60vw"' if eager else 'sizes="(max-width:800px) 92vw, 600px"'
    return (f'<img src="images/photos/{name}.jpg" srcset="images/photos/petit/{name}.jpg {min(w, 800)}w, images/photos/{name}.jpg {w}w" {big} width="{w}" height="{h}" alt="{html.escape(alt)}"'
            + (f' class="{cls}"' if cls else '') + (f' style="object-position:{pos}"' if pos else '')
            + ('' if eager else ' loading="lazy"') + '>')

def don(txt='Faire un don', cls='btn'): return f'<a class="{cls}" href="{DON}"{EXT if DON_EN_LIGNE else ""}>{txt}</a>'
def adh(txt='Devenir bénévole', cls='btn'): return f'<a class="{cls}" href="{FORM}"{EXT}>{txt}</a>'

LD = '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'NGO', 'name': 'Aidons Nous Vivant', 'alternateName': 'ANV',
      'url': 'https://anv-asso.org/', 'logo': 'https://anv-asso.org/images/favicon-512.png', 'foundingDate': '2021', 'email': 'contact@anv-asso.org', 'telephone': '+221773607470',
      'areaServed': 'Sénégal', 'sameAs': [INSTA, TIKTOK]}, ensure_ascii=False) + '</script>\n'

def page(slug, title, desc, body):
    nav = ''.join(f'<a href="{s}.html"{" aria-current=page" if s == slug else ""}>{t}</a>' for s, t in MENU)
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">{'<base href="/"><meta name="robots" content="noindex">' if slug == "404" else ""}
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{html.escape(desc)}">
{"" if slug == "404" else f'<link rel="canonical" href="https://anv-asso.org/{"" if slug == "index" else slug + ".html"}">'}
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:image" content="https://anv-asso.org/images/photos/equipe-dakar-2026.jpg">
<meta name="theme-color" content="#EB1C24">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="images/favicon-32.png">
<link rel="apple-touch-icon" href="images/favicon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;700;800&family=Open+Sans:wght@400;600;700&display=swap">
<link rel="stylesheet" href="css/style.css?v={V}">
{LD if slug == "index" else ""}</head>
<body class="p-{slug}">
<a class="skip" href="#contenu">Aller au contenu</a>
<header class="top">
<div class="w">
<a class="logo" href="index.html"><img src="images/logo.svg" width="150" height="152" alt="Aidons Nous Vivant, accueil"></a>
<button id="burger" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
<nav id="menu" aria-label="Menu principal">{nav}{don(cls='btn')}</nav>
</div>
</header>
<main id="contenu">
{body}
</main>
<footer>
<div class="w foot">
<div><img src="images/logo-blanc.svg" width="150" height="152" alt="Aidons Nous Vivant" loading="lazy">
<p>Association humanitaire à but non lucratif, non confessionnelle, non clanique et apolitique. Fondée à Dakar en 2021.</p></div>
<div><h2>L'association</h2><a href="association.html">Notre histoire</a><a href="actions.html">Nos actions</a><a href="realisations.html">Sur le terrain</a></div>
<div><h2>Agir avec nous</h2>{don(cls='')}{adh(cls='')}<a href="s-engager.html#partenaire">Devenir partenaire</a><a href="moringa-delices.html">Moringa Délices</a><a href="s-engager.html#questions">Questions fréquentes</a></div>
<div><h2>Nous joindre</h2><a href="mailto:contact@anv-asso.org">contact@anv-asso.org</a><a href="tel:+221773607470">+221 77 360 74 70</a><a href="{INSTA}"{EXT}>Instagram</a><a href="{TIKTOK}"{EXT}>TikTok</a></div>
</div>
<div class="w legal"><span>© 2026 Aidons Nous Vivant</span><a href="mentions-legales.html">Mentions légales</a><span>Site réalisé par Gaydel Digital</span></div>
</footer>
<nav class="bar" aria-label="Agir">{adh('Bénévole', 'btn noir')}{don()}</nav>
<script src="js/main.js?v={V}"></script>
</body>
</html>
'''

def head(h1, p, photo=None, alt='', pos=''):
    ph = img(photo, alt, eager=True, pos=pos) if photo else ''
    return f'<section class="tete{"" if photo else " seule"}"><div class="t"><h1>{h1}</h1><p>{p}</p></div>{ph}</section>'

APPEL = f'''<section class="appel"><div class="w">
<h2>Votre don part directement sur le terrain</h2>
<div><p>Des repas, des consultations, des médicaments, des kits d'hygiène. Tous nos membres sont bénévoles.</p>
<p class="act">{don('Faire un don', 'btn blanc')}<span>Par Wave ou Orange Money : +221 77 360 74 70</span></p></div>
</div></section>'''

# ---- Actions, de la plus récente à la plus ancienne : (année, date, titre, texte, photo, alt)
ACTIONS = [
 (2026, '25 avril', 'Une journée médicale pour les talibés de Bargny', "176 talibés vus en consultation et 38 par le dentiste, avec une séance sur l'hygiène, des vêtements et des kits distribués sur place. L'action a été financée par le fonds DWG, dont ANV est lauréate en 2026, et menée avec la mairie et le poste de santé de Bargny.", 'bargny-pharmacie', "Un bénévole à la table des médicaments pendant la journée médicale de Bargny"),
 (2026, '14 mars', 'Une maraude à Marseille', "La diaspora a offert un repas chaud aux personnes sans abri de la ville.", None, ''),
 (2026, '7 mars', '500 kits de ndogou à Dakar', "Préparés par les bénévoles puis distribués au jardin de Ouagou Niayes à l'heure de la rupture du jeûne, avec des membres venus de Dakar, Saint-Louis et Kaolack.", 'ndogou-2026-pain', "Une bénévole prépare le pain des kits de ndogou"),
 (2025, 'Novembre', 'Campagne médicale à Fass Ngom', "310 patients de 8 mois à 88 ans reçus gratuitement : médecine générale, soins dentaires, pédiatrie, gériatrie, gynécologie et ORL. Deux urgences diabétiques repérées ont été orientées vers le centre de santé de Mpal.", 'fass-ngom-groupe', "L'équipe de la campagne médicale de Fass Ngom"),
 (2025, '26 juillet', 'Des vivres pour deux daaras de Kaolack', "Riz, pâtes, lait, savon et vêtements remis à 65 talibés de Médina Baye et Ndangane par 16 bénévoles.", 'kaolack-riz', "Un bénévole porte un sac de riz à Kaolack"),
 (2025, 'Juin', 'Don de sang au CNTS', "18 poches collectées au Centre national de transfusion sanguine, autour de la Journée mondiale du donneur de sang.", 'don-de-sang-2025', "Des bénévoles réunis le jour du don de sang"),
 (2025, '4 avril', 'Du bissap pour financer la suite', "Une quinzaine de membres ont vendu du bissap et de l'eau à Saint-Louis, le jour de la fête de l'Indépendance, pour financer les actions à venir.", 'street-marketing', "Des bénévoles autour d'une table de bouteilles de bissap à Saint-Louis"),
 (2025, '22 mars', 'Plus de 1 000 repas à Saint-Louis', "L'objectif du ndogou était de 400 repas. Grâce aux contributions reçues en route, plus de 1 000 ont été servis.", 'ndogou-2025', "Des sacs de repas alignés avant la distribution à Saint-Louis"),
 (2024, 'Ramadan', 'Ndogou dans trois régions', "Distributions à Dakar, à Saint-Louis et à Kaolack.", 'ndogou-2024', "Bénévoles réunis pendant le ramadan 2024"),
 (2024, '', "Des ordonnances prises en charge", "Achat de médicaments prescrits à des enfants atteints de tuberculose et de maladies chroniques.", 'ordonnances', "Des bénévoles d'ANV assis à l'ombre des palmiers"),
 (2023, '', 'Set Sétal sur la plage', "Nettoyage et sensibilisation à la plage de Cassation.", 'set-setal', "Une bénévole ramasse des déchets sur la plage"),
 (2023, 'Ramadan', 'Ndogou à Dakar', "Aux Castors, à l'hôpital CTO, à Pikine Guinaw Rail, au daara Seriñ Hady Touré et au marché Syndica.", 'distribution-rue', "Un bénévole au milieu d'une distribution dans la rue"),
 (2023, '', 'Collecte de vêtements', "Pour le daara Seriñ Fallou Sonhibou et l'église des Martyrs de l'Ouganda.", 'collecte-vetements', "Bénévoles et enfants réunis après la remise des vêtements"),
 (2022, '', 'Don de sang', "À l'école Ibrahima Koité, sous le mot d'ordre « Donne mon sang, sauve des vies ».", 'don-de-sang', "Trois bénévoles devant la banderole du don de sang"),
]

HAUT = {'kaolack-riz': '50% 0', 'ndogou-2026-pain': '50% 0', 'bargny-pharmacie': '50% 70%'}  # cadrage des photos en hauteur
def act(a, h='h3'):
    y, d, t, x, p, alt = a
    return f'<article{"" if p else " class=sans"}>{img(p, alt, pos=HAUT.get(p, "")) if p else ""}<div><p class="date">{(d + " " + str(y)).strip()}</p><{h}>{t}</{h}><p>{x}</p></div></article>'

def nb(n): return f'<span data-n="{n}">{n:,}</span>'.replace(',', '\u202f')
MOSAIQUE = f'''<section class="w"><h2>Ce que nous avons fait en 2025</h2><div class="mosaique">
<a class="m rouge grand" href="realisations.html#a2025"><b>+ {nb(1000)}</b><span>repas servis pendant le ramadan, à Saint-Louis</span></a>
<div class="m photo">{img('sacs-ndogou', "Sacs de ndogou bleus et rouges prêts à être distribués")}</div>
<a class="m bleue" href="realisations.html#a2025"><b>{nb(310)}</b><span>patients soignés gratuitement à Fass Ngom</span></a>
<div class="m photo">{img('fass-ngom-groupe', "L'équipe de la campagne médicale de Fass Ngom")}</div>
<a class="m noire" href="realisations.html#a2025"><b>{nb(65)}</b><span>talibés aidés dans deux daaras de Kaolack</span></a>
<a class="m grise" href="realisations.html#a2025"><b>{nb(18)}</b><span>poches de sang collectées</span></a>
</div></section>'''

FL = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{}"/></svg>'
FL_G, FL_D = FL.format('M20 12H4m7-7-7 7 7 7'), FL.format('M4 12h16m-7-7 7 7-7 7')
RAIL = ''.join(f'<a href="realisations.html#a{y}">{img(ph, alt, pos=HAUT.get(ph, ""))}<div><p class="date">{(d + " " + str(y)).strip()}</p><h3>{t}</h3></div></a>'
               for y, d, t, _, ph, alt in ACTIONS if ph and y >= 2025)
P = {}
P['index'] = ('Aidons Nous Vivant, association humanitaire au Sénégal',
 "Depuis 2021, les bénévoles d'Aidons Nous Vivant agissent au Sénégal pour la santé, l'éducation et l'environnement. Donnez, devenez bénévole ou partenaire.",
 f'''<section class="hero">
<div class="t"><h1>Donne ton cœur pour servir</h1>
<p>Au Sénégal, nos bénévoles soignent, nourrissent et accompagnent les enfants, les femmes et les familles qui en ont le plus besoin.</p>
<p class="act">{don(cls='btn blanc')}{adh(cls='lien')}</p></div>
{img('equipe-dakar-2026', "Des dizaines de bénévoles d'Aidons Nous Vivant saluent après la distribution du 7 mars 2026 à Dakar", eager=True, pos='50% 65%')}
</section>
{MOSAIQUE}
<section class="w duo">
<div><h2>Née pendant le Covid, toujours là</h2>
<p>En 2021, à Dakar, des amis refusent de regarder des familles s'enfoncer dans l'isolement et la précarité. Ils commencent par de petites distributions. Aujourd'hui, l'association réunit plus de 60 bénévoles actifs à Dakar, Saint-Louis et Kaolack, et une diaspora qui se mobilise jusqu'à Marseille.</p>
<p>Elle est ouverte à tous, sans distinction de religion, d'origine ou d'opinion.</p>
<p><a class="lien" href="association.html">Lire notre histoire</a></p></div>
{img('benevole-foulard', "Une bénévole en polo Aidons Nous Vivant, masque et foulard rouge", pos='50% 30%')}
</section>
<section class="defile"><div class="w dh"><h2>Dernières nouvelles du terrain</h2><div class="fl"><button type="button" data-dir="-1" aria-label="Actions précédentes">{FL_G}</button><button type="button" data-dir="1" aria-label="Actions suivantes">{FL_D}</button></div></div>
<div class="rail" tabindex="0" role="region" aria-label="Dernières actions">{RAIL}</div></section>
<section class="w"><h2>Trois domaines d'action</h2>
<div class="trois">
<a href="actions.html#sante">{img('fass-ngom-equipe', "L'équipe santé en gilets rouges à Fass Ngom")}<div><h3>Santé</h3><p>Campagnes médicales gratuites, don de sang, prise en charge d'ordonnances.</p></div></a>
<a href="actions.html#education">{img('vivres-kaolack', "Vivres rassemblés pour deux daaras de Kaolack")}<div><h3>Éducation et enfance</h3><p>Vivres, vêtements et soins pour les daaras, soutien à la scolarité.</p></div></a>
<a href="actions.html#environnement">{img('set-setal', "Nettoyage d'une plage par une bénévole")}<div><h3>Environnement</h3><p>Set Sétal et sensibilisation des plus jeunes.</p></div></a>
</div></section>
{APPEL}
<section class="w"><h2>Suivez-nous sur Instagram</h2>
<div class="insta">{''.join(f'<a href="{INSTA}"{EXT} aria-label="{t}, voir sur Instagram">{img(p, t, pos=HAUT.get(p, ""))}</a>' for p, t in [('sac-ndogou','Don de ndogou'),('street-marketing','Vente de bissap à Saint-Louis'),('ndogou-2026-pain','Préparation du ndogou'),('don-de-sang','Don de sang'),('fass-ngom-groupe','Campagne médicale'),('ndogou-2025','Distribution à Saint-Louis')])}</div>
<p><a class="lien" href="{INSTA}"{EXT}>@aidons_nous_vivant</a></p></section>''')

P['association'] = ("L'association | Aidons Nous Vivant", "L'histoire, la mission et les valeurs d'Aidons Nous Vivant, association humanitaire fondée à Dakar en 2021.",
 head("Une histoire d'amitié devenue une association", "Aidons Nous Vivant est née à Dakar en 2021, en pleine pandémie.", 'equipe-2022', "Un groupe de bénévoles souriants après une distribution", '50% 40%') + f'''
<section class="w texte"><h2>Comment tout a commencé</h2>
<p>La pandémie de Covid-19 a enfermé des familles entières dans la précarité et l'isolement. Beaucoup se retrouvaient sans ressources et sans soutien. Un groupe d'amis a décidé de ne pas attendre et a multiplié les initiatives pour répondre aux besoins les plus urgents.</p>
<p>Notre devise s'inspire d'une phrase de Mère Teresa, « Donne tes mains pour servir ». Nous avons choisi le cœur, parce que tout le monde n'a pas des mains pour aider, mais que tout le monde a un cœur.</p></section>
<section class="fond"><div class="w duo inv">{img('mary-gail', "Mary Gail, fondatrice d'Aidons Nous Vivant", cls='haute')}
<div><h2>Mary Gail, fondatrice</h2>
<p>Originaire de Saint-Louis, Mary Gail a grandi dans une famille de bénévoles engagés dans la santé et l'humanitaire. En 2021, elle crée Aidons Nous Vivant pour transformer son indignation face aux inégalités en actions concrètes.</p>
<blockquote>« On ne peut pas tout faire, mais si chacun de nous essaie de faire quelque chose, cela sauvera beaucoup de personnes et changera beaucoup de vies. »</blockquote></div></div></section>
<section class="w duo haut"><div><h2>Notre vision</h2><p class="gros">Un monde solidaire où chaque personne, guidée par son cœur, devient une actrice engagée du changement.</p></div>
<div><h2>Notre mission</h2><p class="gros">Mobiliser et soutenir les enfants et les femmes dans la défense de leurs droits et leur lutte contre la pauvreté.</p></div></section>
<section class="bleu"><div class="w"><h2>Nos valeurs</h2><dl class="val">
<div><dt>Humanité</dt><dd>La dignité de chacun passe avant tout, quelle que soit la situation.</dd></div>
<div><dt>Solidarité</dt><dd>Nous avançons ensemble et ne laissons personne de côté.</dd></div>
<div><dt>Engagement</dt><dd>Nous sommes présents sur le terrain et nous tenons nos promesses.</dd></div>
<div><dt>Autonomie</dt><dd>Les femmes et les enfants que nous accompagnons prennent leur avenir en main.</dd></div></dl></div></section>
<section class="w texte"><h2>Comment nous sommes organisés</h2>
<p>L'assemblée générale réunit tous les membres. Elle élit un comité directeur, qui fixe les orientations, décide des projets et suit les comptes.</p>
<p>Sur le terrain, des équipes à Dakar, Saint-Louis et Kaolack s'appuient sur quatre pôles : santé, charité, organisation, marketing et communication. Tout le monde est bénévole.</p></section>
<section class="w texte"><h2>Ils ont agi avec nous</h2>
<ul class="liste"><li>Municipalité de Fass Ngom</li><li>Mairie et poste de santé de Bargny</li><li>Saint-Louis Assistance Médicale (SLAM)</li><li>Programme national de lutte contre les maladies tropicales négligées</li><li>Fonds DWG</li></ul>
<p><a class="lien" href="s-engager.html#partenaire">Devenir partenaire</a></p></section>''' + APPEL)

def dom(i, t, ph, alt, intro, faits, projet, inv):
    return f'''<section id="{i}" class="{'fond' if inv else ''}"><div class="w duo haut{' inv' if inv else ''}">{img(ph, alt) if inv else ''}
<div><h2>{t}</h2><p>{intro}</p><h3>Ce que nous avons fait</h3><ul class="liste">{''.join(f'<li>{f}</li>' for f in faits)}</ul><h3>Ce que nous voulons développer</h3><p>{projet}</p></div>{'' if inv else img(ph, alt)}</div></section>'''
P['actions'] = ('Nos actions | Aidons Nous Vivant', "Santé, éducation et enfance, environnement : ce que fait Aidons Nous Vivant au Sénégal.",
 head('Ce que nous faisons', "Nos actions s'adressent d'abord aux enfants et aux femmes, là où l'accès aux soins, à l'école ou à un repas n'est pas acquis.", 'sac-ndogou', "Un bénévole tient un sac de ndogou", '60% 30%')
 + dom('sante', 'Santé', 'bargny-consultation', "Consultation médicale pendant la journée de Bargny", "Nous amenons des soignants bénévoles là où les familles peinent à consulter, et nous faisons de la prévention.",
   ["310 patients reçus gratuitement à Fass Ngom en 2025", "176 talibés consultés à Bargny en 2026", "18 poches de sang collectées en 2025", "Des ordonnances payées pour des enfants malades"],
   "Des campagnes plus régulières et davantage de prévention : santé maternelle et infantile, nutrition, vaccination, santé mentale.", False)
 + dom('education', 'Éducation et enfance', 'kaolack-riz', "Un bénévole porte un sac de riz destiné à un daara", "Un enfant qui a faim ou qui est malade n'apprend pas. Nous soutenons donc les daaras et les écoles par des choses simples et utiles.",
   ["Vivres, produits d'hygiène et vêtements pour 65 talibés à Kaolack", "Collectes de vêtements en 2023", "Séance d'hygiène et kits distribués aux talibés de Bargny"],
   "L'aide aux devoirs, les fournitures scolaires et la lutte contre le décrochage, en particulier celui des filles.", True)
 + dom('environnement', 'Environnement', 'set-setal', "Une bénévole nettoie une plage", "Un quartier propre protège aussi la santé de ceux qui y vivent.",
   ["Set Sétal à la plage de Cassation en 2023", "Sensibilisation au respect du littoral"],
   "Des ateliers avec les enfants : tri des déchets, économies d'eau, petits jardins scolaires.", False)
 + f'''<section class="fond"><div class="w duo inv">{img('sacs-ndogou', "Des dizaines de sacs de ndogou bleus et rouges prêts à être distribués")}<div><h2>Et chaque ramadan, le ndogou</h2>
<p>C'est notre rendez-vous de l'année. Les bénévoles préparent et distribuent des repas de rupture du jeûne aux personnes sans abri, aux travailleurs précaires, aux étudiants et aux talibés : plus de 1 000 repas en 2025, 500 kits en 2026.</p>
<p><a class="lien" href="realisations.html">Voir toutes nos actions</a></p></div></div></section>''' + APPEL)

ans = sorted({a[0] for a in ACTIONS}, reverse=True)
P['realisations'] = ('Sur le terrain | Aidons Nous Vivant', "Toutes les actions d'Aidons Nous Vivant depuis 2022, année par année.",
 head('Sur le terrain depuis 2022', "Nos actions, année par année.", 'ndogou-2025', "Des repas prêts à être distribués à Saint-Louis")
 + f'<nav class="w annees" aria-label="Années">{"".join(f"<a href=#a{y}>{y}</a>" for y in ans)}</nav>'
 + ''.join(f'<section class="w an" id="a{y}"><h2>{y}</h2><div class="fil">{"".join(act(a) for a in ACTIONS if a[0]==y)}</div></section>' for y in ans) + APPEL)

EN_LIGNE = (f'<div><h3>En ligne, par carte</h3><p>Paiement sécurisé sur HelloAsso.</p><p>{don("Donner en ligne")}</p></div>' if DON_EN_LIGNE else
  '<div><h3>Un autre moyen de paiement ?</h3><p>Vous vivez hors du Sénégal ou préférez donner autrement : écrivez-nous à <a href="mailto:contact@anv-asso.org?subject=Faire%20un%20don">contact@anv-asso.org</a>.</p></div>')
P['s-engager'] = ("S'engager | Aidons Nous Vivant", "Faire un don, devenir bénévole ou partenaire d'Aidons Nous Vivant.",
 head('Agir avec nous', "Un don, quelques heures ou un partenariat&nbsp;: tout sert.", 'don-de-sang', "Trois bénévoles souriants le jour d'un don de sang", '50% 40%') + f'''
<section id="don" class="w duo haut"><div><h2>Faire un don</h2><p>Votre don finance les repas, les campagnes médicales, les médicaments et les kits distribués aux enfants.</p></div>
<div class="moyens"><div><h3>Wave ou Orange Money</h3><p>Envoyez votre don au numéro de l'association :</p><p class="num"><a href="tel:+221773607470">+221 77 360 74 70</a></p><button class="lien" type="button" data-copie="+221773607470">Copier le numéro</button></div>
{EN_LIGNE}</div></section>
<section id="benevole" class="fond"><div class="w duo inv">{img('ndogou-2026-pain', "Une bénévole prépare les repas de ndogou", cls='haute')}<div><h2>Devenir bénévole</h2>
<p>L'association est ouverte à tous. Vous pouvez aider à préparer une distribution, accueillir les patients d'une campagne médicale, collecter des dons ou prêter main-forte à la communication.</p>
<p>Remplissez le formulaire d'adhésion et l'équipe vous recontacte.</p><p>{adh("Remplir le formulaire d'adhésion", 'btn')}</p></div></div></section>
<section id="partenaire" class="w duo haut"><div><h2>Devenir partenaire</h2><p>Mairies, structures de santé, entreprises et fondations rendent possibles nos plus grandes actions.</p><p><a class="btn noir" href="{PART}">Nous écrire</a></p><p>contact@anv-asso.org</p></div>
<div><h3>Ce que vous pouvez apporter</h3><ul class="liste"><li>Un financement pour une action précise</li><li>Des médicaments, du matériel ou des denrées</li><li>Un local, un transport, une restauration</li><li>Le temps et le savoir-faire de vos équipes</li></ul></div></section>
<section id="questions" class="fond"><div class="w texte"><h2>Questions fréquentes</h2>
<details><summary>À quoi sert mon don ?</summary><p>À financer nos actions de santé, d'éducation et d'environnement, ainsi que les distributions de ndogou. Les membres sont tous bénévoles.</p></details>
<details><summary>Qui peut rejoindre l'association ?</summary><p>Toute personne qui accepte ses statuts, sans distinction de religion, d'origine ou d'opinion.</p></details>
<details><summary>J'habite hors du Sénégal, puis-je aider ?</summary><p>Oui. La diaspora donne, collecte et organise ses propres actions, comme la maraude de Marseille en mars 2026.</p></details>
<details><summary>Puis-je donner des vêtements ou des médicaments ?</summary><p>Écrivez-nous d'abord à contact@anv-asso.org : nous vous dirons ce qui est utile pour la prochaine action et où le déposer.</p></details></div></section>''')

def wa(quoi):
    from urllib.parse import quote
    return f'https://wa.me/{MORINGA}?text=' + quote(f'Bonjour, je souhaite commander {quoi} Moringa Délices.')
PRODUITS = [('huile', 'Huile de soin', 'Pour la peau et les cheveux.', '4&nbsp;500 F CFA', "l'huile de soin"),
 ('poudre', 'Poudre de moringa', 'À ajouter aux plats et aux boissons.', '3 000 F CFA', 'la poudre de moringa'),
 ('savon', 'Savon au moringa', 'En trois tailles : 1&nbsp;500, 2&nbsp;500 ou 4&nbsp;000&nbsp;F&nbsp;CFA.', 'Dès 1 500 F CFA', 'le savon au moringa')]
P['moringa-delices'] = ('Moringa Délices, la marque solidaire | Aidons Nous Vivant', "Huile, poudre et savon au moringa : la marque solidaire qui aide à financer les actions d'Aidons Nous Vivant.",
 head('Moringa Délices', "La marque solidaire qui aide à financer les actions d'Aidons Nous Vivant.", 'moringa-coffret', "Un coffret Moringa Délices avec une huile de soin, un sachet de poudre et un savon", '50% 55%') + f"""
<section class="w"><h2>Nos produits</h2><div class="trois">
{''.join(f'<a href="{wa(q)}"{EXT}>{img("moringa-" + i, n)}<div><h3>{n}</h3><p>{x}</p><p class="prix">{p}</p><span class="cde">Commander</span></div></a>' for i, n, x, p, q in PRODUITS)}
</div></section>
<section class="w duo">{img('moringa-ensemble', "Le savon, l'huile et la poudre de moringa posés sur un tissu brodé")}
<div><h2>À offrir ou à s'offrir</h2><dl class="offres">
<div><dt>Coffret Fondateur</dt><dd>La poudre, l'huile et le savon dans un coffret.</dd><dd class="prix">9 500 F CFA</dd></div>
<div><dt>Duo Éclat</dt><dd>La poudre et l'huile de soin.</dd><dd class="prix">7 000 F CFA</dd></div></dl>
<p><a class="btn" href="{wa('un coffret')}"{EXT}>Commander sur WhatsApp</a></p></div></section>
<section class="appel"><div class="w"><h2>100 % des bénéfices pour nos actions</h2>
<div><p>Des repas, des consultations, des médicaments : chaque achat aide ANV à agir sur le terrain.</p></div></div></section>
<section class="w duo haut"><div><h2>Une marque née de l'engagement</h2>
<p>Lauréate d'une bourse internationale, Mary Gail, fondatrice d'Aidons Nous Vivant, a obtenu le financement qui a permis de créer Moringa Délices. La marque a été lancée le 14 février 2026.</p>
<p>Elle est portée par des membres de l'association et gère ses propres finances.</p></div>
<div class="moyens"><div><h3>Pour commander</h3><p>Écrivez sur WhatsApp, en précisant le produit et votre quartier.</p><p class="num"><a href="{wa('un produit')}"{EXT}>+221 71 162 00 21</a></p><p><a href="mailto:moringadelices@gmail.com">moringadelices@gmail.com</a></p></div></div></section>""")

P['contact'] = ('Contact | Aidons Nous Vivant', "Écrire ou téléphoner à Aidons Nous Vivant.",
 head('Nous écrire, nous appeler', "Une question, une idée, une situation à nous signaler ?") + f'''
<section class="w duo haut"><div class="coord"><h2>Nos coordonnées</h2>
<p><b>E-mail</b><a href="mailto:contact@anv-asso.org">contact@anv-asso.org</a></p><p><b>Téléphone</b><a href="tel:+221773607470">+221 77 360 74 70</a></p>
<p><b>Nos équipes</b>Dakar, Saint-Louis et Kaolack</p><p><b>Réseaux</b><a href="{INSTA}"{EXT}>Instagram</a>, <a href="{TIKTOK}"{EXT}>TikTok</a></p></div>
<form id="cform"><h2>Votre message</h2>
<label for="cf-nom">Nom</label><input id="cf-nom" autocomplete="name" required>
<label for="cf-suj">Sujet</label><select id="cf-suj"><option>Question générale</option><option>Don</option><option>Bénévolat</option><option>Partenariat</option><option>Presse</option></select>
<label for="cf-msg">Message</label><textarea id="cf-msg" rows="6" required></textarea>
<button class="btn" type="submit">Préparer l'e-mail</button><p class="note">Votre messagerie s'ouvre avec le message prêt à envoyer.</p></form></section>''')

P['mentions-legales'] = ('Mentions légales | Aidons Nous Vivant', "Mentions légales du site d'Aidons Nous Vivant.",
 head('Mentions légales', "Qui publie ce site et comment nous joindre.") + '''
<section class="w texte"><h2>Éditeur</h2><p>Association Aidons Nous Vivant, association à but non lucratif fondée à Dakar (Sénégal) en 2021.<br>E-mail : contact@anv-asso.org<br>Téléphone : +221 77 360 74 70</p>
<h2>Réalisation et hébergement</h2><p>Site réalisé par Gaydel Digital. Hébergement : GitHub Pages, GitHub Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.</p>
<h2>Données personnelles</h2><p>Ce site ne dépose pas de cookie de suivi et n'enregistre pas les messages : le formulaire de contact ouvre votre propre messagerie. Les adhésions passent par Google Forms et les dons par des services de paiement externes, qui appliquent leurs propres règles. Les polices de caractères sont chargées depuis Google Fonts.</p>
<h2>Photos</h2><p>Les photos montrent les actions de l'association. Si vous y apparaissez et souhaitez le retrait d'une image, écrivez-nous et nous la retirerons.</p></section>''')

P['404'] = ('Page introuvable | Aidons Nous Vivant', "Cette page n'existe pas.",
 head('Cette page est introuvable', "Elle a peut-être été déplacée.") + '<section class="w"><p><a class="btn" href="index.html">Retour à l\'accueil</a></p></section>')

from PIL import Image
(ROOT / 'images/photos/petit').mkdir(exist_ok=True)
for f in (ROOT / 'images/photos').glob('*.jpg'):
    out = f.parent / 'petit' / f.name
    if not out.exists() or out.stat().st_mtime < f.stat().st_mtime:
        im = Image.open(f); im.thumbnail((800, 4000)); im.save(out, quality=76, progressive=True, icc_profile=im.info.get('icc_profile'))
(ROOT / 'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: https://anv-asso.org/sitemap.xml\n')
(ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'<url><loc>https://anv-asso.org/{"" if s == "index" else s + ".html"}</loc></url>\n' for s in P if s != '404') + '</urlset>\n')
for s, (t, d, b) in P.items():
    (ROOT / f'{s}.html').write_text(page(s, t, d, b), encoding='utf-8')
print(len(P), 'pages')
