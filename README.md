# Aidons Nous Vivant — Site web

Site vitrine de l'association humanitaire **Aidons Nous Vivant (ANV)** — Sénégal.

Association à but non lucratif, non confessionnelle, non clanique et apolitique.
Domaines d'action : **Santé · Éducation · Environnement**.

## Contenu

Site statique de sept pages. Les textes sont dans `_src/build.py`, qui génère les `.html` :

    python3 _src/build.py   (demande Pillow)

- `css/style.css` : couleurs et polices de la charte ANV 2025
- `images/photos/` : photos des actions

## Mise en ligne

Site 100 % statique : il suffit d'envoyer `index.html` et le dossier `images/`
à la racine de l'hébergement (IONOS, Gandi, Netlify, GitHub Pages…), puis de
pointer le domaine **anv-asso.org** dessus.

## Contact

- Mail : contact@anv-asso.org
- Tél : +221 77 360 74 70
- Dakar · Saint-Louis · Kaolack — Sénégal
- Don : les boutons mènent à `s-engager.html#don` (Wave / Orange Money). Dès qu'un formulaire HelloAsso est ouvert, mettre son lien dans `DON_EN_LIGNE` (`_src/build.py`) et régénérer. Ancien lien, sans formulaire ouvert le 24/12/2026 : https://www.helloasso.com/associations/aidons-nous-vivant-senegal/formulaires/1

---
Réalisé par Gaydel Digital.
