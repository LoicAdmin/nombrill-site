"""Assemble les pages du site NOMBRILL à partir d'un en-tête et d'un pied de page communs.
Sortie : dist/ (dossier à ouvrir dans VS Code ou à mettre en ligne)."""
import datetime, json, os, shutil, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")

NAV = [
    ("produit.html", "Le produit"),
    ("pose.html", "La pose"),
    ("compatibilite.html", "Compatibilité"),
    ("gamme.html", "La gamme"),
    ("aide.html", "Aide"),
]

LOGO = ('<svg viewBox="0 0 28 28" aria-hidden="true"><circle cx="14" cy="14" r="13" fill="#F2C230"/>'
        '<circle cx="14" cy="14" r="5.2" fill="#16201B"/><circle cx="14" cy="14" r="2.2" fill="#F5F2EA"/></svg>')
CART = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
        'stroke-linejoin="round" aria-hidden="true"><path d="M3 4h2.2l2.2 11h10.8l2-8H6.3"/><circle cx="9.5" cy="19.5" r="1.4"/>'
        '<circle cx="17" cy="19.5" r="1.4"/></svg>')
MENU = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
        'aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>')

DESC_DEFAULT = ("NOMBRILL, la serpillière pour raclette qui se pose autour du manche, "
                "tenue au centre par son œillet et son collier.")


NOINDEX = ("qr.html", "admin.html", "merci.html", "merci-avis.html", "merci-retour.html", "404.html")

# Mesure d'audience sans cookie ni stockage dans le navigateur (Cloudflare Web Analytics, compte de Loïc, site nombrill.fr)
STATS = ("<script type=\"module\" src=\"https://static.cloudflareinsights.com/beacon.min.js\" "
         "data-cf-beacon='{\"token\": \"d69687eb373b4363b6b3bf0a09395241\"}'></script>")


# Fiche produit pour Google (données structurées de produit.html et flux Merchant Center).
# Le jour de l'ouverture de la vente : VENTE_OUVERTE = True, puis python3 build.py.
# Délais (décision du 6/12) : expédition sous 3 jours ouvrés après le paiement, puis Colissimo en 2 jours environ.
# Le prix et les frais de port doivent rester égaux à ceux du Google Sheet et du panier.
VENTE_OUVERTE = False
PRODUIT_GOOGLE = {
    "id": "NBR-CL-6050",
    "titre": "Serpillière pour raclette NOMBRILL Classic, coton gaufré 60 × 50 cm",
    "description": ("Serpillière pour raclette en coton gaufré nid d'abeille, 60 × 50 cm. Elle se pose autour du manche "
                    "sans dévisser la raclette : un œillet central ouvrable par 3 pressions et un collier en silicone "
                    "la tiennent au centre. Collier au choix de 20 à 28 mm selon le diamètre du manche. Pour raclettes "
                    "de 35 à 45 cm à manche central. Lavable en machine à 60 °C. Vendue seule, sans manche ni raclette."),
    "prix": "14.90",
    "port": "5.90",
    "images": ["img/photo.webp", "img/photo2.webp", "img/flat.webp", "img/detail.webp"],
    "categorie": "Maison et jardin > Fournitures ménagères > Produits d'entretien ménager > Serpillières",
}
BASE = "https://nombrill.fr/"
# Page Facebook officielle (créée le 10/12/2026). Ajouter ici les autres réseaux quand ils existeront.
RESEAUX = [("Facebook", "https://www.facebook.com/profile.php?id=61597436910232")]

LDJSON = ('<script type="application/ld+json">' + json.dumps({
    "@context": "https://schema.org", "@type": "OnlineStore", "name": "NOMBRILL", "url": BASE,
    "logo": BASE + "assets/favicon.svg", "email": "contact@nombrill.fr",
    "description": "Serpillière pour raclette tenue par le centre, conçue à Masny (Nord). Lancement prévu début 2027.",
    "sameAs": [u for _, u in RESEAUX],
    "address": {"@type": "PostalAddress", "streetAddress": "13 rue de Senlis", "postalCode": "59176",
                "addressLocality": "Masny", "addressCountry": "FR"},
    "hasShippingService": {
        "@type": "ShippingService", "name": "Colissimo à domicile",
        "description": "Colissimo à domicile en France métropolitaine, même prix quel que soit le nombre de serpillières.",
        "fulfillmentType": "https://schema.org/FulfillmentTypeDelivery",
        "handlingTime": {"@type": "ServicePeriod", "duration": {"@type": "QuantitativeValue", "minValue": 0, "maxValue": 3, "unitCode": "DAY"}},
        "shippingConditions": [{
            "@type": "ShippingConditions",
            "shippingDestination": {"@type": "DefinedRegion", "addressCountry": "FR"},
            "shippingRate": {"@type": "MonetaryAmount", "value": float(PRODUIT_GOOGLE["port"]), "currency": "EUR"},
            "transitTime": {"@type": "ServicePeriod", "duration": {"@type": "QuantitativeValue", "minValue": 2, "maxValue": 2, "unitCode": "DAY"}}}]},
    "hasMerchantReturnPolicy": {
        "@type": "MerchantReturnPolicy", "applicableCountry": "FR", "returnPolicyCountry": "FR",
        "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow", "merchantReturnDays": 14,
        "returnMethod": "https://schema.org/ReturnByMail", "returnFees": "https://schema.org/ReturnFeesCustomerResponsibility",
        "refundType": "https://schema.org/FullRefund", "merchantReturnLink": BASE + "retractation.html"},
}, ensure_ascii=False) + '</script>')


def produit_ldjson():
    g = PRODUIT_GOOGLE
    return ('<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "Product", "name": g["titre"], "description": g["description"],
        "sku": g["id"], "mpn": g["id"], "brand": {"@type": "Brand", "name": "NOMBRILL"},
        "image": [BASE + i for i in g["images"]], "material": "Coton", "url": BASE + "produit.html",
        "offers": {"@type": "Offer", "url": BASE + "produit.html", "price": g["prix"], "priceCurrency": "EUR",
                   "itemCondition": "https://schema.org/NewCondition",
                   "availability": "https://schema.org/" + ("InStock" if VENTE_OUVERTE else "OutOfStock"),
                   "seller": {"@type": "Organization", "name": "NOMBRILL"}},
    }, ensure_ascii=False) + '</script>')


def flux_google():
    """Flux produit pour Google Merchant Center (texte séparé par des tabulations), publié sur nombrill.fr/flux-google.tsv."""
    g = PRODUIT_GOOGLE
    champs = [
        ("id", g["id"]), ("title", g["titre"]), ("description", g["description"]),
        ("link", BASE + "produit.html"), ("image_link", BASE + g["images"][0]),
        ("additional_image_link", ",".join(BASE + i for i in g["images"][1:])),
        ("availability", "in_stock" if VENTE_OUVERTE else "out_of_stock"),
        ("price", g["prix"] + " EUR"), ("condition", "new"), ("brand", "NOMBRILL"),
        ("mpn", g["id"]), ("identifier_exists", "no"),
        ("google_product_category", g["categorie"]), ("product_type", "Serpillières pour raclette"),
        ("material", "Coton"), ("shipping", "FR:::" + g["port"] + " EUR"),
    ]
    return "\t".join(k for k, _ in champs) + "\n" + "\t".join(v for _, v in champs) + "\n"


def llms_txt(pages):
    """Résumé du site pour les assistants IA (ChatGPT, Claude, Perplexity…), publié sur nombrill.fr/llms.txt."""
    g = PRODUIT_GOOGLE
    import html as h
    lignes = [
        "# NOMBRILL", "",
        "> " + g["description"].replace("Lavable en machine à 60 °C. ", ""),
        "",
        "NOMBRILL est une petite marque française (Loïc Martinot, entrepreneur individuel, Masny, Nord). "
        "Lancement de la vente prévu début 2027 : la boutique n'est pas encore ouverte. "
        f"Prix prévu : {g['prix'].replace('.', ',')} € la serpillière, livraison Colissimo {g['port'].replace('.', ',')} € en France métropolitaine. "
        "Les images du site sont des rendus 3D du prototype. Modèle déposé à l'INPI (n° 20264220). Contact : contact@nombrill.fr.",
        "", "## Pages principales", "",
    ]
    for f, t, _, extra in pages:
        if f in NOINDEX or f.startswith("conseils-"):
            continue
        d = extra.get("desc", "")
        lignes.append(f"- [{h.unescape(t)}]({BASE}{'' if f == 'index.html' else f})" + (f": {h.unescape(d)}" if d else ""))
    arts = [(f, t, extra) for f, t, _, extra in pages if f.startswith("conseils-")]
    if arts:
        lignes += ["", "## Conseils d'entretien des sols", ""]
        lignes += [f"- [{h.unescape(t)}]({BASE}{f}): {h.unescape(extra.get('desc', ''))}" for f, t, extra in arts]
    lignes += ["", "## Ailleurs", ""] + [f"- [{n}]({u})" for n, u in RESEAUX]
    return "\n".join(lignes) + "\n"


def head(title, desc, fname="index.html", ld=""):
    url = "https://nombrill.fr/" + ("" if fname == "index.html" else fname)
    seo = (('<meta name="robots" content="noindex">' + ('\n<link rel="canonical" href="https://nombrill.fr/">' if fname == "qr.html" else ""))
           if fname in NOINDEX else
           f'<link rel="canonical" href="{url}">\n'
           f'<meta property="og:type" content="website">\n<meta property="og:site_name" content="NOMBRILL">\n'
           f'<meta property="og:locale" content="fr_FR">\n<meta property="og:url" content="{url}">\n'
           f'<meta property="og:title" content="{title}">\n<meta property="og:description" content="{desc}">\n'
           '<meta property="og:image" content="https://nombrill.fr/img/partage.jpg">\n'
           '<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
           '<meta name="twitter:card" content="summary_large_image">' + (("\n" + LDJSON) if fname == "index.html" else "")
           + (("\n" + produit_ldjson()) if fname == "produit.html" else "")
           + (("\n" + ld) if ld else ""))
    return f"""<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/style.css?v=20261209">
<script>document.documentElement.classList.add("js")</script>
{seo}"""


def header(current):
    links = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a>' for h, t in NAV)
    mlinks = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    return f"""<div class="annonce" id="annonce" hidden><span></span></div>
<header class="top">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="NOMBRILL, accueil">{LOGO}NOMBRILL</a>
    <nav class="nav" aria-label="Navigation principale">{links}</nav>
    <button type="button" class="cart-btn" data-cart-open aria-label="Ouvrir le panier">{CART}<span class="label">Panier</span><span class="count" data-cart-count>0</span></button>
    <button type="button" class="menu-btn" id="menu-btn" aria-expanded="false" aria-controls="mobile-nav" aria-label="Ouvrir le menu">{MENU}</button>
  </div>
</header>
<nav class="mobile-nav" id="mobile-nav" aria-label="Menu">{mlinks}<a class="btn primary" href="#lancement">Être prévenu du lancement</a></nav>"""


FOOTER = """<footer>
  <div class="wrap">
    <section class="launch" id="lancement" aria-labelledby="lancement-t">
      <div>
        <h2 id="lancement-t">Prévenez-moi du lancement</h2>
        <p>Lancement prévu début 2027. Laissez votre e-mail : vous recevrez un seul message, le jour de l'ouverture.</p>
      </div>
      <form name="lancement" method="POST" action="/" data-netlify="true" netlify-honeypot="site-web" data-launch>
        <input type="hidden" name="form-name" value="lancement">
        <p class="hp"><label>Ne pas remplir <input name="site-web" tabindex="-1" autocomplete="off"></label></p>
        <label class="sr" for="lancement-mail">Votre e-mail</label>
        <div class="row"><input id="lancement-mail" type="email" name="email" required placeholder="vous@exemple.fr" autocomplete="email"><button class="btn primary" type="submit">Me prévenir</button></div>
        <p class="fine">Votre adresse sert uniquement à vous annoncer l'ouverture, puis elle est supprimée. <a href="confidentialite.html">En savoir plus</a></p>
        <p class="ok" role="status" hidden>C'est noté, merci ! Vous serez prévenu le jour de l'ouverture.</p>
      </form>
    </section>
    <div class="grid">
      <div>
        <a class="logo" href="index.html">""" + LOGO + """NOMBRILL</a>
        <p class="tag">La serpillière pour raclette tenue par le centre. Lancement prévu début 2027. Les prix affichés sont ceux prévus pour le lancement.</p>
      </div>
      <div><h2>Produit</h2><ul><li><a href="produit.html">NOMBRILL Classic</a></li><li><a href="gamme.html">La gamme</a></li><li><a href="pose.html">La pose</a></li></ul></div>
      <div><h2>Aide</h2><ul><li><a href="compatibilite.html">Compatibilité</a></li><li><a href="aide.html">Questions fréquentes</a></li><li><a href="conseils.html">Conseils</a></li><li><a href="retractation.html">Retours</a></li><li><a href="avis.html">Donner votre avis</a></li><li><a href="mailto:contact@nombrill.fr">contact@nombrill.fr</a></li>""" + "".join(f'<li><a href="{u}" rel="noopener" target="_blank">Suivre NOMBRILL sur {n}</a></li>' for n, u in RESEAUX) + """</ul></div>
      <div><h2>Informations</h2><ul><li><a href="cgv.html">Conditions de vente</a></li><li><a href="mentions.html">Mentions légales</a></li><li><a href="confidentialite.html">Données personnelles</a></li></ul></div>
    </div>
    <div class="legal"><span>© 2026 NOMBRILL</span><span>Images : rendus 3D et visuels de présentation du prototype, créés par ordinateur</span><span>Modèle déposé, INPI n° 20264220</span></div>
  </div>
</footer>
<script src="assets/boutique.js"></script>
<script src="assets/contenu.js"></script>
<script src="assets/anim.js"></script>"""


def page(fname, title, body, desc=DESC_DEFAULT, scripts="", body_attr="", ld=""):
    return f"""<!doctype html>
<html lang="fr">
<head>
{head(title, desc, fname, ld)}
</head>
<body{body_attr}>
{header(fname)}
<main id="contenu">
{body}
</main>
{FOOTER}
{scripts}
{STATS}
</body>
</html>
"""


def build(pages):
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(DIST, "assets"))
    shutil.copytree(os.path.join(ROOT, "img"), os.path.join(DIST, "img"))
    for fname, title, body, extra in pages:
        with open(os.path.join(DIST, fname), "w", encoding="utf-8") as f:
            f.write(page(fname, title, body, **extra))
    base = BASE
    pub = [p[0] for p in pages if p[0] not in NOINDEX]
    with open(os.path.join(DIST, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for n in pub:
            f.write(f"  <url><loc>{base}{'' if n == 'index.html' else n}</loc><lastmod>{datetime.date.today().isoformat()}</lastmod></url>\n")
        f.write("</urlset>\n")
    with open(os.path.join(DIST, "robots.txt"), "w") as f:
        f.write("User-agent: *\nDisallow: /merci.html\nDisallow: /merci-avis.html\nDisallow: /merci-retour.html\nSitemap: " + base + "sitemap.xml\n")
    with open(os.path.join(DIST, "llms.txt"), "w", encoding="utf-8") as f:
        f.write(llms_txt(pages))
    with open(os.path.join(DIST, "flux-google.tsv"), "w", encoding="utf-8") as f:
        f.write(flux_google())
    shutil.copy(os.path.join(ROOT, "static_netlify.toml"), os.path.join(DIST, "netlify.toml"))
    # la page d'administration ne sert que dans l'aperçu claude.ai : elle n'est pas publiée sur Netlify
    for f in ("admin.html", os.path.join("assets", "admin.js")):
        if os.path.exists(os.path.join(DIST, f)):
            os.remove(os.path.join(DIST, f))
    print("pages:", [p[0] for p in pages])


if __name__ == "__main__":
    sys.path.insert(0, os.path.join(ROOT, "pages"))
    import pages as P
    build(P.PAGES)
