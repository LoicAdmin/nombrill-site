"""Contenu des pages NOMBRILL."""

S = 'fill="none" stroke="#16201B" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"'
ILL_CLIP = f'''<svg viewBox="0 0 84 84" aria-hidden="true"><circle cx="42" cy="34" r="16" fill="#F2C230"/><circle cx="42" cy="34" r="6" fill="#ECE6D8" {S}/>
<path d="M39 40 L36 74 M45 40 L48 74" {S}/><circle cx="31" cy="52" r="2.6" fill="#16201B"/><circle cx="31" cy="62" r="2.6" fill="#16201B"/><circle cx="53" cy="52" r="2.6" {S}/><circle cx="53" cy="62" r="2.6" {S}/></svg>'''
ILL_LOCK = f'''<svg viewBox="0 0 84 84" aria-hidden="true"><path d="M42 6 V62" {S}/><rect x="14" y="62" width="56" height="12" rx="3" {S}/>
<ellipse cx="42" cy="44" rx="10" ry="4" fill="#F2C230" stroke="#16201B" stroke-width="2.4"/><path d="M60 20 V40 M55 35 L60 40 L65 35" {S}/></svg>'''
ILL_WRAP = f'''<svg viewBox="0 0 84 84" aria-hidden="true"><rect x="12" y="34" width="60" height="16" rx="4" fill="#16201B"/>
<path d="M8 58 C8 30 20 26 42 26 C64 26 76 30 76 58" {S}/><path d="M8 58 L14 52 M8 58 L3 51 M76 58 L70 52 M76 58 L81 51" {S}/><path d="M42 26 V10" {S}/><ellipse cx="42" cy="26" rx="6" ry="2.5" fill="#F2C230" stroke="#16201B" stroke-width="2"/></svg>'''
ILL_WRING = f'''<svg viewBox="0 0 84 84" aria-hidden="true"><path d="M18 40 H66 L60 76 H24 Z" fill="#ECE6D8" {S}/><path d="M42 4 V54" {S}/>
<path d="M26 22 A18 7 0 1 0 58 22" {S}/><path d="M58 22 L58 14 M58 22 L50 22" {S}/><path d="M34 54 Q42 62 50 54" stroke="#F2C230" stroke-width="5" fill="none" stroke-linecap="round"/></svg>'''

INDEX = f"""
<section class="hero" aria-labelledby="h-hero">
  <div class="wrap split">
    <div class="hero-text">
      <span class="eyebrow">Serpillière pour raclette</span>
      <h1 id="h-hero" data-words>Elle se pose autour du manche, sans rien dévisser.</h1>
      <p class="lead">La toile a un trou au milieu. On la passe autour du manche, on ferme les trois pressions, et un collier la tient en bas.</p>
      <ul class="facts" aria-label="En bref">
        <li><b data-price="classic">14,90 €</b> prix de lancement visé</li>
        <li>Manches de <b>20 à 28 mm</b></li>
      </ul>
      <div class="ctas">
        <a class="btn primary" href="produit.html">Trouver ma taille de manche</a>
        <a class="btn ghost" href="pose.html">Voir la pose</a>
      </div>
    </div>
    <div class="hero-visual">
      <div class="stage" id="stage" data-mode="hero">
        <canvas id="scene" aria-label="NOMBRILL Classic en 3D, sur une raclette, qui tourne lentement"></canvas>
        <div class="poster" id="poster"><video class="photo" poster="img/photo.webp" width="768" height="576" autoplay muted loop playsinline preload="metadata" aria-label="Vidéo de présentation : NOMBRILL Classic posée sur une raclette, vue de face puis de trois quarts"><source src="img/presentation.mp4?v=2" type="video/mp4"><source src="img/presentation.webm?v=2" type="video/webm"></video></div>
        <p class="fallback" id="fallback" hidden></p>
      </div>
    </div>
  </div>
</section>

<section class="sec problem" aria-labelledby="h-problem">
  <div class="wrap split">
    <div class="txt" data-reveal>
      <span class="eyebrow">Le problème</span>
      <h2 id="h-problem">Une serpillière posée sur une raclette finit toujours à côté.</h2>
      <p>Rien ne la tient. Après quelques passages, elle a glissé, la lame frotte le carrelage à nu et il faut se baisser pour la remettre.</p>
      <p>Avec NOMBRILL, le manche passe à travers la toile. Elle est tenue par le milieu, là où on appuie.</p>
    </div>
    <figure class="frame" data-reveal style="--d:120ms">
      <img src="img/glisse.webp" width="1400" height="1000" loading="lazy" alt="Une serpillière classique qui a glissé de sous une raclette et traîne au sol à côté de la lame">
    </figure>
  </div>
</section>

<section class="sec detail" aria-labelledby="h-detail">
  <div class="wrap split">
    <figure class="frame" data-reveal>
      <img src="img/detail.webp" width="1200" height="1200" loading="lazy" alt="Gros plan sur l'œillet renforcé : la couronne jaune cousue au point zigzag et le collier serré autour du manche">
    </figure>
    <div class="txt" data-reveal style="--d:120ms">
      <span class="eyebrow">L'œillet</span>
      <h2 id="h-detail">Le trou du milieu, bordé et renforcé.</h2>
      <ul class="specs">
        <li><b data-count="30" data-pre="Ø ">Ø 30</b><span><strong>Œillet bordé</strong>Un biais cousu tout autour du trou.</span></li>
        <li><b data-count="80" data-pre="Ø ">Ø 80</b><span><strong>Couronne double épaisseur</strong>Deux épaisseurs de tissu autour du trou, là où ça force.</span></li>
        <li><b data-count="3">3</b><span><strong>Pressions en résine</strong>On ouvre, on passe le manche, on referme.</span></li>
        <li><b>20-28</b><span><strong>Collier en silicone</strong>Neuf tailles, de 20 à 28 mm, selon votre manche.</span></li>
      </ul>
    </div>
  </div>
</section>

<section class="sec gestures" aria-labelledby="h-gestes">
  <div class="wrap">
    <div class="sec-head">
      <span class="eyebrow">La pose</span>
      <h2 id="h-gestes">Quatre gestes, sans outil.</h2>
    </div>
    <ol class="steps">
      <li class="step" data-reveal><div class="ill">{ILL_CLIP}</div><span class="n">01</span><h3>Clipser</h3><p>Ouvrez les pressions, passez la toile autour du manche, refermez.</p></li>
      <li class="step" data-reveal><div class="ill">{ILL_LOCK}</div><span class="n">02</span><h3>Bloquer</h3><p>Descendez le collier jusqu'à la raclette.</p></li>
      <li class="step" data-reveal><div class="ill">{ILL_WRAP}</div><span class="n">03</span><h3>Rabattre</h3><p>Glissez les bords dans les deux fentes pour couvrir la lame.</p></li>
      <li class="step" data-reveal><div class="ill">{ILL_WRING}</div><span class="n">04</span><h3>Essorer</h3><p>Dans le seau, bloquez la toile au fond et tournez le manche.</p></li>
    </ol>
    <div class="steps-foot"><a class="more" href="pose.html">Voir la pose en 3D</a></div>
  </div>
</section>

<section class="sec band" aria-labelledby="h-compat">
  <div class="wrap split">
    <div class="txt" data-reveal>
      <span class="eyebrow" style="color:#16201B">Compatibilité</span>
      <h2 id="h-compat">Elle va sur les raclettes à manche central.</h2>
      <ul class="checks">
        <li>Manche vissé ou fixé au centre</li>
        <li>Raclette de 35 à 45 cm de large</li>
        <li>Manche de 20 à 28 mm de diamètre</li>
        <li class="no">Pas pour les raclettes à étrier ou à manche sur le côté</li>
      </ul>
      <p class="compat-tip">Pour vérifier, prenez un mètre ou une règle et mesurez la largeur du manche. Entre 2 et 2,8 cm, ça passe.</p>
      <div class="ctas"><a class="btn primary" href="compatibilite.html">Vérifier ma raclette</a></div>
    </div>
    <figure class="frame" data-reveal style="--d:120ms">
      <img src="img/flat.webp" width="1400" height="1000" loading="lazy" alt="La toile NOMBRILL Classic à plat, vue de dessus, avec l'œillet central, la fente à pressions et les deux fentes latérales">
    </figure>
  </div>
</section>

<section class="sec" aria-labelledby="h-gamme">
  <div class="wrap">
    <div class="sec-head">
      <span class="eyebrow">Bientôt</span>
      <h2 id="h-gamme">D'autres toiles sont en préparation.</h2>
    </div>
    <div class="range">
      <a class="model" data-reveal href="gamme.html#micro"><div class="frame"><img src="img/g_micro.webp" width="900" height="700" loading="lazy" alt="Toile NOMBRILL Duo Micro bleue"></div><span class="who">Sols fragiles</span><h3>Duo Micro</h3><div class="row"><span>Microfibre double face</span></div></a>
      <a class="model" data-reveal href="gamme.html#pro"><div class="frame"><img src="img/g_pro.webp" width="900" height="700" loading="lazy" alt="Toile NOMBRILL Pro à bordure verte"></div><span class="who">Pour les pros</span><h3>Pro</h3><div class="row"><span>Lot de 4, 450 g/m²</span></div></a>
      <a class="model" data-reveal href="gamme.html#dose"><div class="frame"><img src="img/g_dose.webp" width="900" height="700" loading="lazy" alt="Toile NOMBRILL Dose à couronne orangée"></div><span class="who">Avec du savon</span><h3>Dose</h3><div class="row"><span>Poche à pastille de savon</span></div></a>
      <a class="model" data-reveal href="gamme.html#nature"><div class="frame"><img src="img/g_nature.webp" width="900" height="700" loading="lazy" alt="Toile NOMBRILL Nature en lin et chanvre écru"></div><span class="who">Sans plastique</span><h3>Nature</h3><div class="row"><span>Lin et chanvre</span></div></a>
    </div>
    <div class="ctas range-foot"><a class="btn ghost" href="#lancement">Être prévenu du lancement</a></div>
  </div>
</section>

<section class="sec story" aria-labelledby="h-story">
  <div class="wrap">
    <h2 id="h-story" class="sr">D'où vient NOMBRILL</h2>
    <p class="quote" data-reveal>Tout est parti d'une femme de ménage qui avait fait <em>un trou au milieu</em> de sa serpillière.</p>
    <div class="body" data-reveal style="--d:150ms">
      <p>Elle y passait le manche, et la toile ne bougeait plus. Le tissu coupé s'effilochait à chaque lavage. NOMBRILL reprend son idée, avec un trou bordé et un collier pour tenir le tout.</p>
      <div class="ctas"><a class="btn primary" href="produit.html">Découvrir Classic</a></div>
    </div>
  </div>
</section>
"""

ADMIN = """
<section class="page-head" aria-labelledby="h-admin">
  <div class="wrap">
    <nav class="crumbs" aria-label="Fil d'Ariane"><a href="index.html">Accueil</a> / Administration</nav>
    <h1 id="h-admin">Administration</h1>
    <p>Modifiez les prix, le statut, le stock et les textes des toiles, le bandeau d'annonce et les frais de port. Les visiteurs voient les changements tout de suite.</p>
  </div>
</section>
<div class="wrap admin">
  <p class="admin-note" id="admin-note" aria-live="polite">Vérification de l'accès…</p>
  <p><a class="btn primary" id="sheet-link" href="#" target="_blank" rel="noopener" hidden>Ouvrir le Google Sheet</a></p>
  <div id="admin" hidden>
    <section>
      <h2>Toiles</h2>
      <div class="tablewrap"><table>
        <thead><tr><th scope="col">Toile</th><th scope="col">Prix (€)</th><th scope="col">Statut</th><th scope="col">Stock</th><th scope="col">Description</th><th scope="col"><span class="sr">Action</span></th></tr></thead>
        <tbody id="rows"></tbody>
      </table></div>
    </section>
    <section class="panel-card" style="margin-top:40px">
      <h2>Bandeau d'annonce</h2>
      <label class="check"><input type="checkbox" id="b-on"> Afficher le bandeau en haut de chaque page</label>
      <label for="b-txt">Texte du bandeau</label>
      <input type="text" id="b-txt" maxlength="140">
      <h2 style="margin-top:12px">Frais de port (€), selon le nombre de serpillières</h2>
      <div class="ship" id="ship"></div>
      <div><button type="button" class="btn primary" id="save-site">Enregistrer le bandeau et la livraison</button></div>
    </section>
  </div>
</div>
"""

NOTFOUND = """
<section class="wrap done" aria-labelledby="h-404">
  <h1 id="h-404">Cette page n'existe pas.</h1>
  <p>Le lien est peut-être ancien ou mal recopié.</p>
  <div class="ctas"><a class="btn primary" href="index.html">Retour à l'accueil</a><a class="btn ghost" href="produit.html">Voir NOMBRILL Classic</a></div>
</section>
"""

PAGES = [
    ("index.html", "NOMBRILL, la serpillière pour raclette qui se pose sans dévisser", INDEX, {"scripts": '<script src="assets/viewer3d.js?v=20261108c"></script>'}),
]


def crumbs(label):
    return f'<nav class="crumbs" aria-label="Fil d\'Ariane"><a href="index.html">Accueil</a> / {label}</nav>'


SIZES = "".join(
    f'<label><input type="radio" name="collier" value="{n}"{" checked" if n == 24 else ""}><span>{n}</span></label>'
    for n in range(20, 29))

PRODUIT = f"""
<section class="pdp" aria-labelledby="h-prod">
  <div class="wrap">
    {crumbs("NOMBRILL Classic")}
    <div class="split" style="margin-top:24px">
      <div class="gallery">
        <div class="frame main"><img id="main-img" src="img/photo.webp" width="696" height="597" alt="Visuel de présentation : NOMBRILL Classic en coton gaufré posée sur une raclette, collier jaune autour du manche"></div>
        <div class="thumbs" aria-label="Autres vues">
          <button type="button" aria-pressed="true" data-src="img/photo.webp" data-alt="Visuel de présentation : NOMBRILL Classic en coton gaufré posée sur une raclette, collier jaune autour du manche"><img src="img/photo.webp" alt="" width="140" height="120"><span class="sr">Visuel de présentation</span></button>
          <button type="button" aria-pressed="false" data-src="img/photo2.webp" data-alt="Visuel de présentation : la toile vue de trois quarts, avec la fente bordée de vert et ses pressions"><img src="img/photo2.webp" alt="" width="140" height="120"><span class="sr">Vue de trois quarts</span></button>
          <button type="button" aria-pressed="false" data-src="img/flat.webp" data-alt="La toile à plat, vue de dessus, avec l'œillet, la fente à pressions et les fentes latérales"><img src="img/flat.webp" alt="" width="140" height="100"><span class="sr">À plat</span></button>
          <button type="button" aria-pressed="false" data-src="img/detail.webp" data-alt="Gros plan sur l'œillet renforcé et le collier jaune serré autour du manche"><img src="img/detail.webp" alt="" width="120" height="120"><span class="sr">Gros plan sur l'œillet</span></button>
        </div>
      </div>
      <div class="buybox">
        <span class="eyebrow">Serpillière pour raclette, 60 × 50 cm</span>
        <h1 id="h-prod">NOMBRILL Classic</h1>
        <div class="price"><span data-price="classic">14,90 €</span> <small>prix de lancement visé, TVA non applicable (article 293 B du CGI)</small></div>
        <p class="stock" data-stock="classic" hidden></p>
        <p style="color:var(--muted)">Coton gaufré, pour le ménage de tous les jours. Vendue seule, sans manche ni raclette.</p>
        <div class="opt">
          <div class="opt-head"><span id="l-size">Diamètre du manche, en mm</span><a href="compatibilite.html">Mesurer mon manche</a></div>
          <fieldset class="sizes" aria-labelledby="l-size">{SIZES}</fieldset>
        </div>
        <div class="buyrow">
          <div class="stepper"><button type="button" id="minus" aria-label="Une de moins">−</button><input id="qty" type="number" min="1" max="20" value="1" inputmode="numeric" aria-label="Quantité"><button type="button" id="plus" aria-label="Une de plus">+</button></div>
          <button type="button" class="btn primary" id="add">Ajouter au panier</button>
        </div>
        <p class="soon" data-soon>Lancement prévu début 2027. <a href="#lancement">Être prévenu du lancement</a></p>
        <ul class="reassure">
          <li>Colissimo à domicile, <span data-ship="1">5,90 €</span> par commande</li>
          <li>14 jours pour changer d'avis</li>
          <li>Garantie légale de conformité de 2 ans</li>
        </ul>
        <div class="acc">
          <details open><summary>Caractéristiques</summary><div class="body"><dl>
            <dt>Toile</dt><dd>60 × 50 cm, coins arrondis, bordure en biais</dd>
            <dt>Matière</dt><dd>Coton gaufré nid d'abeille. La composition exacte sera donnée au lancement.</dd>
            <dt>Œillet</dt><dd>Ø 30 mm, ouvrable par 3 pressions en résine</dd>
            <dt>Couronne</dt><dd>Ø 80 mm, double épaisseur</dd>
            <dt>Collier</dt><dd>Silicone, une taille par diamètre de 20 à 28 mm</dd>
            <dt>Raclettes</dt><dd>35 à 45 cm, manche central vissé ou fixe</dd>
          </dl></div></details>
          <details><summary>Entretien</summary><div class="body"><p>Lavage en machine à 60 °C, pressions fermées. Pas d'eau de Javel pure. Séchage à l'air libre : rangée humide, la toile prend une odeur.</p></div></details>
          <details open><summary>Sécurité et fabricant</summary><div class="body"><ul>
            <li>Fabricant : Loïc Martinot EI, NOMBRILL, 13 rue de Senlis, 59176 Masny, France, <a href="mailto:contact@nombrill.fr">contact@nombrill.fr</a>.</li>
            <li>Référence : NBR-CL-6050. Le numéro de lot est imprimé sur l'étiquette cousue.</li>
            <li>Tenir hors de portée des jeunes enfants : contient de petites pièces (pressions, collier).</li>
            <li>Laissez sécher le sol avant de marcher dessus.</li>
            <li>Avec un produit de nettoyage, suivez les consignes de son fabricant, puis rincez la toile.</li>
            <li>N'utilisez plus la toile si une pression ou le collier est abîmé.</li>
            <li>Entretien : lavage en machine 60 °C maximum, pressions fermées. Pas d'eau de Javel pure. Séchage à l'air, pas de sèche-linge.</li>
          </ul></div></details>
          <details><summary>Livraison et retours</summary><div class="body"><p>Colissimo à domicile en France métropolitaine : <span data-ship="1">5,90 €</span> par commande, quel que soit le nombre de serpillières. Le total s'affiche dans le panier avant le paiement. Expédition sous 3 jours ouvrés après le paiement, puis 2 jours ouvrables environ de transport.</p><p>Vous avez 14 jours après réception pour vous rétracter. <a href="retractation.html">Comment faire</a></p></div></details>
        </div>
      </div>
    </div>
  </div>
</section>
"""

POSE = f"""
<section class="page-head" aria-labelledby="h-pose">
  <div class="wrap">
    {crumbs("La pose")}
    <h1 id="h-pose">La pose en quatre gestes, en 3D.</h1>
    <p>Tournez la vue avec la souris ou le doigt. Le bouton Démonstration enchaîne les quatre gestes avec une légende pour chacun.</p>
  </div>
</section>
<section aria-label="Vue 3D" style="padding-bottom:96px">
  <div class="wrap">
    <div class="stage" id="stage">
      <canvas id="scene" aria-label="NOMBRILL Classic en 3D, que l'on peut faire tourner"></canvas>
      <div class="poster" id="poster"><img src="img/photo.webp" alt="" width="696" height="597"><button type="button" class="btn primary" id="load3d">Afficher en 3D</button></div>
      <p class="fallback" id="fallback" hidden>La vue 3D n'a pas pu démarrer sur cet appareil. Les quatre gestes sont décrits plus bas.</p>
      <p class="hint" id="stage-hint" hidden>Faites glisser pour tourner</p>
      <div class="caption" id="demo-caption" hidden aria-live="polite"><span class="num" id="demo-num">1</span><span class="demo-steps"><i></i><i></i><i></i><i></i></span><span id="demo-text"></span></div>
    </div>
    <div class="controls">
      <div class="seg" role="group" aria-label="Position de la toile">
        <button type="button" data-state="flat" aria-pressed="false">À plat</button>
        <button type="button" data-state="drape" aria-pressed="true">Sur la raclette</button>
        <button type="button" data-state="twist" aria-pressed="false">Essorage</button>
      </div>
      <button type="button" class="btn ghost" id="demo-btn">Démonstration</button>
    </div>
    <ol class="steps pose-steps">
      <li class="step" data-reveal><div class="ill">{ILL_CLIP}</div><span class="n">01</span><h3>Clipser</h3><p>Ouvrez les trois pressions, glissez la toile autour du manche, refermez. Pas besoin de dévisser.</p></li>
      <li class="step" data-reveal><div class="ill">{ILL_LOCK}</div><span class="n">02</span><h3>Bloquer</h3><p>Descendez le collier jusqu'à la raclette pour bloquer la toile.</p></li>
      <li class="step" data-reveal><div class="ill">{ILL_WRAP}</div><span class="n">03</span><h3>Rabattre</h3><p>Glissez les bords dans les deux fentes latérales pour couvrir la lame en caoutchouc.</p></li>
      <li class="step" data-reveal><div class="ill">{ILL_WRING}</div><span class="n">04</span><h3>Essorer</h3><p>Dans le seau, bloquez la toile au fond et tournez le manche. Pas besoin de toucher la toile mouillée.</p></li>
    </ol>
  </div>
</section>
"""

COMPAT = f"""
<section class="page-head" aria-labelledby="h-compat">
  <div class="wrap">
    {crumbs("Compatibilité")}
    <h1 id="h-compat">Elle va sur votre raclette ?</h1>
    <p>Décrivez votre raclette : la réponse donne le modèle et la taille du collier. Le plus simple : mesurez le diamètre du manche avec un mètre ou une règle. Entre 2 et 2,8 cm, c'est compatible, sur une raclette à manche central de 35 à 45 cm. Pour une mesure plus fine, utilisez un pied à coulisse, ou faites le tour du manche avec une ficelle et divisez par 3,14.</p>
  </div>
</section>
<section style="padding-bottom:112px">
  <div class="wrap compat">
    <form id="compat-form" novalidate>
      <fieldset><legend>Comment le manche est-il fixé ?</legend><div class="choices">
        <label><input type="radio" name="fix" value="visse" checked><span>Vissé au centre</span></label>
        <label><input type="radio" name="fix" value="fixe"><span>Fixé au centre</span></label>
        <label><input type="radio" name="fix" value="etrier"><span>Deux branches (étrier)</span></label>
        <label><input type="radio" name="fix" value="cote"><span>Sur le côté</span></label>
      </div></fieldset>
      <fieldset><legend>Largeur de la raclette</legend><div class="choices">
        <label><input type="radio" name="width" value="45" checked><span>35 à 45 cm</span></label>
        <label><input type="radio" name="width" value="55"><span>46 à 55 cm</span></label>
        <label><input type="radio" name="width" value="more"><span>Plus de 55 cm</span></label>
      </div></fieldset>
      <fieldset><legend><label for="dia">Diamètre du manche</label></legend>
        <div class="dia"><input type="range" id="dia" min="16" max="32" step="0.5" value="23.5"><output id="dia-out" for="dia">23,5 mm</output></div>
        <p class="hintline">Les manches de raclette courants font entre 22 et 25 mm.</p>
      </fieldset>
    </form>
    <div class="verdict" id="verdict" data-state="ok" aria-live="polite">
      <span class="pill" id="v-pill">Compatible</span>
      <h2 id="v-title">NOMBRILL Classic</h2>
      <p id="v-text"></p>
      <dl><dt>Collier</dt><dd id="v-collar">24 mm</dd><dt>Pose</dt><dd id="v-pose"></dd></dl>
      <a class="btn primary" id="v-go" href="produit.html">Choisir Classic</a>
    </div>
  </div>
</section>
"""

MODELS = [
    ("classic", "flat", "Classic", "Disponible au lancement", "Foyers", "14,90 €", "Coton gaufré, 60 × 50 cm, pour le ménage de tous les jours.", True),
    ("pack", "photo2", "Pack de démarrage", "Au lancement", "Pour bien démarrer", "29,90 €", "Le collier à la taille de votre manche et 3 toiles Classic, pour en avoir toujours une propre. Ensuite, des recharges de 2 toiles.", False),
    ("micro", "g_micro", "Duo Micro", "Plus tard", "Sols fragiles", "14,90 €", "Microfibre double face, 60 × 50 cm. On la retourne sur le manche sans l'enlever, pour le parquet vitrifié et le béton ciré.", False),
    ("pro", "g_pro", "Pro", "Plus tard", "Pour les pros", "34,90 € les 4", "70 × 60 cm, 450 g/m², collier renforcé et bordure au code couleur d'hygiène, pour les raclettes jusqu'à 55 cm.", False),
    ("dose", "g_dose", "Dose", "Plus tard", "Avec du savon", "12,90 €", "Une poche autour de l'œillet accueille une pastille de savon noir, qui se dilue pendant le lavage.", False),
    ("nature", "g_nature", "Nature", "Plus tard", "Sans plastique", "13,90 €", "Lin et chanvre non teints, collier en caoutchouc naturel, sans plastique dans la toile.", False),
]
rows = ""
for mid, img, name, tag, who, price, text, live in MODELS:
    act = '<a class="btn primary" href="produit.html">Trouver ma taille de manche</a>' if live else ""
    prix = (f'<div class="price"><span data-price="{mid}" data-unit>{price}</span> <small>prix visé</small></div>'
            if mid in ("classic", "pack") else "")
    rows += f"""<article class="model-row{' live' if live else ''}" id="{mid}" data-reveal>
      <div class="frame"><img src="img/{img}.webp" width="900" height="700" loading="lazy" alt="NOMBRILL {name}"></div>
      <div class="info"><span class="tag" data-status="{mid}">{tag}</span><span class="eyebrow">{who}</span><h2>{name}</h2><p data-desc="{mid}">{text}</p>{prix}<p class="stock" data-stock="{mid}" hidden></p>{act}</div>
    </article>"""

GAMME = f"""
<section class="page-head" aria-labelledby="h-gamme">
  <div class="wrap">
    {crumbs("La gamme")}
    <h1 id="h-gamme">Cinq toiles, un même œillet.</h1>
    <p>Classic sort en premier, lancement prévu début 2027. D'autres toiles sont en préparation : elles gardent toutes l'œillet, les pressions et le collier. <a href="#lancement">Être prévenu du lancement</a></p>
  </div>
</section>
<section style="padding-bottom:112px"><div class="wrap models">{rows}</div></section>
"""

FAQ = [
    ("Faut-il démonter la raclette pour la poser ?", "Non. La toile s'ouvre par une fente fermée par trois pressions en résine : on l'ouvre, on la passe autour du manche et on referme. Cela marche aussi sur les manches fixes, rivetés ou télescopiques."),
    ("Comment choisir la taille du collier ?", "Le collier existe pour chaque diamètre de manche de 20 à 28 mm. Mesurez la largeur du manche avec un mètre ou une règle. Pour plus de précision, utilisez un pied à coulisse, ou faites le tour du manche avec une ficelle et divisez la longueur par 3,14. La page <a href=\"compatibilite.html\">Compatibilité</a> donne la taille directement."),
    ("Ma raclette a deux branches, ça marche ?", "Non. Les raclettes à étrier et celles dont le manche est fixé sur le côté ne passent pas par le centre de la toile."),
    ("Sur quels sols l'utiliser ?", "Tous les sols durs qu'on lave à l'eau : carrelage, lino et vinyle, tomettes. Pour le parquet vitrifié et le béton ciré, mieux vaut une microfibre bien essorée. Ce sera la Duo Micro."),
    ("Le manche ou la raclette sont-ils fournis ?", "Non. NOMBRILL est vendue seule, pour s'adapter à la raclette que vous avez déjà."),
    ("Comment laver la serpillière ?", "En machine à 60 °C maximum, pressions fermées pour qu'elles ne s'accrochent pas. Évitez l'eau de Javel pure et faites sécher à l'air libre."),
    ("Combien coûte la livraison ?", "Colissimo à domicile en France métropolitaine : <span data-ship='1'>5,90 €</span> par commande, quel que soit le nombre de serpillières. Le total s'affiche dans le panier avant le paiement. Expédition sous 3 jours ouvrés après le paiement, puis 2 jours ouvrables environ de transport."),
    ("Comment renvoyer un article ?", "Vous avez 14 jours après réception pour changer d'avis. La marche à suivre est sur la page <a href=\"retractation.html\">Retours</a>."),
    ("Quand sera-t-elle disponible ?", "Lancement prévu début 2027, après les tests du prototype. Classic sort en premier, les autres toiles suivront. Pour être prévenu le jour de l'ouverture, laissez votre e-mail en bas de cette page."),
]
import json as _j, re as _r
FAQ_LD = ('<script type="application/ld+json">' + _j.dumps({
    "@context": "https://schema.org", "@type": "FAQPage",
    "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": _r.sub(r"<[^>]+>", "", a)}}
                   for q, a in FAQ]}, ensure_ascii=False) + "</script>")
faq_html = "".join(f"<details><summary>{q}</summary><div class=\"body\"><p>{a}</p></div></details>" for q, a in FAQ)

AIDE = f"""
<section class="page-head" aria-labelledby="h-aide">
  <div class="wrap">
    {crumbs("Aide")}
    <h1 id="h-aide">Questions fréquentes</h1>
    <p>Pose, compatibilité, entretien, livraison.</p>
  </div>
</section>
<section class="faq-short" aria-labelledby="h-bref">
  <div class="wrap">
    <h2 id="h-bref">En bref</h2>
    <dl>
      <dt>Quelle raclette ?</dt><dd>Une raclette à manche central, vissé ou fixe, de 35 à 45 cm de large. Pas les raclettes à étrier ni à manche sur le côté.</dd>
      <dt>Quel manche ?</dt><dd>Mesurez son diamètre avec un mètre ou une règle : entre 2 et 2,8 cm, c'est compatible. <a href="compatibilite.html">Trouver ma taille de manche</a></dd>
      <dt>Lavage ?</dt><dd>En machine, 60 °C maximum, pressions fermées. Séchage à l'air libre.</dd>
      <dt>Livraison ?</dt><dd>Colissimo à domicile, en France métropolitaine, <span data-ship="1">5,90 €</span> par commande, expédiée sous 3 jours ouvrés.</dd>
      <dt>Quand ouvre la vente ?</dt><dd>Lancement prévu début 2027. <a href="#lancement">Être prévenu du lancement</a></dd>
    </dl>
  </div>
</section>
<section style="padding-bottom:112px">
  <div class="wrap faq-grid">
    <div class="acc">{faq_html}</div>
    <aside class="contact-card"><h2>Une autre question ?</h2><p>Écrivez-nous, réponse sous 48 h ouvrées.</p><p><b><a href="mailto:contact@nombrill.fr">contact@nombrill.fr</a></b></p><p>Un avis, une idée ? <a href="avis.html">Donnez votre avis</a></p></aside>
  </div>
</section>
"""


def legal(fid, label, h1, inner):
    return f"""
<section class="page-head" aria-labelledby="h-{fid}">
  <div class="wrap">{crumbs(label)}<h1 id="h-{fid}">{h1}</h1></div>
</section>
<section><div class="wrap legal-doc">{inner}</div></section>
"""


CGV = legal("cgv", "Conditions de vente", "Conditions générales de vente", """
<p class="warn">La vente en ligne n'est pas encore ouverte. Ces conditions s'appliqueront à partir de l'ouverture de la boutique et seront complétées à cette date.</p>
<h2>1. Vendeur</h2><p>Loïc Martinot, entrepreneur individuel (EI) au régime micro-entrepreneur, nom commercial NOMBRILL, immatriculé au registre national des entreprises et au registre du commerce et des sociétés : 132 616 491 R.C.S. Douai, SIRET 132 616 491 00016, adresse : 13 rue de Senlis, 59176 Masny. Contact : <a href="mailto:contact@nombrill.fr">contact@nombrill.fr</a>.</p>
<h2>2. Produits</h2><p>Les produits vendus sont les serpillières NOMBRILL décrites sur ce site, vendues sans manche ni raclette. Le client choisit la taille du collier selon le diamètre de son manche.</p>
<h2>3. Prix</h2><p>Les prix sont indiqués en euros. TVA non applicable, article 293 B du CGI (franchise en base de TVA). Les frais de livraison s'ajoutent selon le nombre d'articles et sont indiqués dans le panier, avant la commande.</p>
<h2>4. Commande</h2><p>La commande est passée par le panier, après acceptation des présentes conditions, puis validée sur la page de paiement. Un e-mail de confirmation récapitule la commande.</p>
<h2>5. Paiement</h2><p>Le paiement se fait en une fois, à la commande, par carte bancaire via un prestataire de paiement sécurisé, précisé à l'ouverture de la vente. Le vendeur n'a jamais accès aux données bancaires.</p>
<h2>6. Livraison</h2><p>Livraison en France métropolitaine par Colissimo, à domicile. La commande est expédiée sous 3 jours ouvrés après le paiement, puis Colissimo la livre en 2 jours ouvrables environ, soit 2 à 5 jours ouvrables en tout. Le numéro de suivi est envoyé par e-mail à l'expédition. En cas de retard, le client peut résoudre la vente dans les conditions prévues par le Code de la consommation.</p>
<h2>7. Droit de rétractation</h2><p>Le client dispose de 14 jours à compter de la réception pour se rétracter, sans avoir à se justifier. Les frais de retour sont à sa charge. Le remboursement intervient dans les 14 jours suivant la rétractation, par le même moyen de paiement. Un produit lavé ou utilisé au-delà de ce qui est nécessaire pour l'essayer peut faire l'objet d'une déduction.</p><p>Le client exerce ce droit avec le formulaire de demande de retour de la page <a href="retractation.html">Retours</a>, ou par toute déclaration claire envoyée à <a href="mailto:contact@nombrill.fr">contact@nombrill.fr</a>. Il peut aussi utiliser le modèle ci-dessous.</p>
<p class="form"><b>Modèle de formulaire de rétractation</b><br>À l'attention de Loïc Martinot, 13 rue de Senlis, 59176 Masny, <a href="mailto:contact@nombrill.fr">contact@nombrill.fr</a> : je vous notifie par la présente ma rétractation du contrat portant sur la vente du bien ci-dessous. Commandé le : … Reçu le : … Nom : … Adresse : … Signature (sauf envoi par e-mail) : … Date : …</p>
<h2>8. Garanties</h2><p>Les produits bénéficient de la garantie légale de conformité de 2 ans et de la garantie contre les vices cachés.</p>
<h2>9. Réclamations et médiation</h2><p>Toute réclamation est d'abord adressée par écrit à <a href="mailto:contact@nombrill.fr">contact@nombrill.fr</a>. Conformément aux dispositions du Code de la consommation concernant « le processus de médiation des litiges de la consommation », après nous avoir sollicités et à défaut de réponse vous satisfaisant, vous avez la possibilité de recourir gratuitement à une procédure de médiation de la consommation auprès de : CM2C, 49 rue de Ponthieu, 75008 Paris. Tél. : 01 89 47 00 14. Site internet : <a href="https://www.cm2c.net/declarer-un-litige.php">https://www.cm2c.net/declarer-un-litige.php</a>. Mail : <a href="mailto:litiges@cm2c.net">litiges@cm2c.net</a>.</p>
<h2>10. Données personnelles</h2><p>Voir la page <a href="confidentialite.html">Données personnelles</a>.</p>
<h2>11. Emballages</h2><p>Le numéro d'identifiant unique REP des emballages sera indiqué ici à l'ouverture de la vente.</p>
<h2>12. Droit applicable</h2><p>Droit français.</p>
""")

MENTIONS = legal("mentions", "Mentions légales", "Mentions légales", """
<h2>Éditeur</h2><p>Loïc Martinot, entrepreneur individuel (EI), nom commercial NOMBRILL, 13 rue de Senlis, 59176 Masny. Immatriculé au registre national des entreprises et au registre du commerce et des sociétés : 132 616 491 R.C.S. Douai, SIRET 132 616 491 00016. TVA non applicable, article 293 B du CGI. Contact : <a href="mailto:contact@nombrill.fr">contact@nombrill.fr</a>. Directeur de la publication : Loïc Martinot.</p>
<h2>Hébergement</h2><p>Netlify, Inc., 2325 3rd Street, Suite 296, San Francisco, CA 94107, États-Unis, <a href="https://www.netlify.com">netlify.com</a>.</p>
<h2>Contact</h2><p><a href="mailto:contact@nombrill.fr">contact@nombrill.fr</a></p>
<h2>Médiateur de la consommation</h2><p>Conformément aux dispositions du Code de la consommation concernant « le processus de médiation des litiges de la consommation », après nous avoir sollicités et à défaut de réponse vous satisfaisant, vous avez la possibilité de recourir gratuitement à une procédure de médiation de la consommation auprès de : CM2C, 49 rue de Ponthieu, 75008 Paris. Tél. : 01 89 47 00 14. Site internet : <a href="https://www.cm2c.net/declarer-un-litige.php">https://www.cm2c.net/declarer-un-litige.php</a>. Mail : <a href="mailto:litiges@cm2c.net">litiges@cm2c.net</a>.</p>
<h2>Propriété intellectuelle</h2><p>La marque NOMBRILL (demande de marque déposée à l'INPI le 3 décembre 2026, n° 5327897), les textes, les images et le modèle de serpillière (dessin et modèle déposé à l'INPI le 8 novembre 2026, n° 20264220, enregistré et publié au BOPI n° 2026/25 du 4 décembre 2026) sont protégés. Toute reproduction sans accord est interdite.</p>
<h2>Images</h2><p>Les images du produit sont des rendus 3D et des visuels de présentation du prototype NOMBRILL Classic, créés par ordinateur. Le produit livré peut présenter de légères différences.</p>
""")

CONFID = legal("donnees", "Données personnelles", "Données personnelles", """
<p>Responsable du traitement : Loïc Martinot, EI NOMBRILL, 13 rue de Senlis, 59176 Masny.</p>
<h2>Cookies et stockage dans le navigateur</h2><p>Le site ne dépose aucun cookie de mesure d'audience, de publicité ou de réseau social. Le contenu du panier et une copie temporaire des textes du site sont gardés dans votre navigateur (stockage local et stockage de session), uniquement pour faire fonctionner le site. Ces éléments ne demandent pas de consentement, et vous pouvez les effacer à tout moment dans les réglages de votre navigateur. Les polices et les scripts du site sont hébergés sur le site, à l'exception de l'outil de mesure d'audience décrit ci-dessous.</p>
<h2>Mesure d'audience</h2><p>Le site compte ses visites avec Cloudflare Web Analytics (Cloudflare, Inc., États-Unis), sans cookie et sans rien enregistrer dans votre navigateur. Le service donne des chiffres globaux (pages vues, visites, pages d'arrivée, type d'appareil) et ne suit pas les visiteurs individuellement. Pour cela, votre navigateur charge un petit script depuis les serveurs de Cloudflare, qui reçoivent, comme tout serveur web, votre adresse IP et l'adresse de la page consultée. Base légale : notre intérêt légitime à connaître la fréquentation du site.</p>
<h2>Inscription au lancement</h2><p>Si vous laissez votre e-mail dans le formulaire « Prévenez-moi du lancement », il sert uniquement à vous envoyer un message le jour de l'ouverture de la boutique. Il est enregistré par notre hébergeur Netlify (États-Unis, encadré par les clauses contractuelles types de la Commission européenne), n'est jamais vendu ni transmis, et il est supprimé au plus tard 3 mois après l'ouverture. Base légale : votre consentement, que vous pouvez retirer à tout moment par simple e-mail.</p>
<h2>Formulaire d'avis</h2><p>Si vous écrivez via la page « Votre avis », votre message, votre note et, si vous les donnez, votre prénom et votre e-mail sont enregistrés par notre hébergeur Netlify (États-Unis, encadré par les clauses contractuelles types de la Commission européenne). Ils servent à vous répondre et à améliorer le produit, et sont supprimés au plus tard 2 ans après votre message. Votre avis n'est publié sur le site que si vous avez coché la case prévue, avec votre prénom seulement. Base légale : votre consentement, que vous pouvez retirer à tout moment par simple e-mail.</p>
<h2>Demande de retour</h2><p>Si vous utilisez le formulaire de la page « Retours », vos nom, e-mail, adresse et références de commande servent uniquement à traiter votre retour et votre remboursement. Ils sont enregistrés par notre hébergeur Netlify et conservés avec les données de la commande, pendant la durée légale. Base légale : l'exécution du contrat de vente.</p>
<h2>Commandes</h2><p>À l'ouverture de la vente, les données de commande (nom, adresse, e-mail) serviront à traiter le paiement et la livraison, et seront conservées pendant la durée légale.</p>
<p>Vous pouvez accéder à vos données, les faire rectifier ou supprimer en écrivant à <a href="mailto:contact@nombrill.fr">contact@nombrill.fr</a>. Vous pouvez aussi saisir la CNIL.</p>
""")

AVIS_FORM = """
<form class="avis" id="avis-form" name="avis" method="POST" action="/merci-avis.html" data-netlify="true" netlify-honeypot="site-web" data-avis>
  <input type="hidden" name="form-name" value="avis">
  <p class="hp"><label>Ne pas remplir <input name="site-web" tabindex="-1" autocomplete="off"></label></p>
  <div class="row">
    <fieldset><legend>C'est à propos de…</legend><div class="choices">
      <label><input type="radio" name="sujet" value="Avis sur le produit" checked><span>Mon avis sur le produit</span></label>
      <label><input type="radio" name="sujet" value="Idée ou suggestion"><span>Une idée, une suggestion</span></label>
      <label><input type="radio" name="sujet" value="Problème sur le site"><span>Un problème sur le site</span></label>
      <label><input type="radio" name="sujet" value="Autre"><span>Autre chose</span></label>
    </div></fieldset>
    <fieldset class="note"><legend>Votre note <span class="opt">(facultatif)</span></legend>
      <div class="stars">
        <input type="radio" id="note5" name="note" value="5"><label for="note5" title="5 sur 5"><span class="sr">5 sur 5</span></label>
        <input type="radio" id="note4" name="note" value="4"><label for="note4" title="4 sur 5"><span class="sr">4 sur 5</span></label>
        <input type="radio" id="note3" name="note" value="3"><label for="note3" title="3 sur 5"><span class="sr">3 sur 5</span></label>
        <input type="radio" id="note2" name="note" value="2"><label for="note2" title="2 sur 5"><span class="sr">2 sur 5</span></label>
        <input type="radio" id="note1" name="note" value="1"><label for="note1" title="1 sur 5"><span class="sr">1 sur 5</span></label>
      </div>
    </fieldset>
    <p><label for="avis-msg">Votre message</label><textarea id="avis-msg" name="message" rows="6" required maxlength="3000" placeholder="Ce qui vous plaît, ce qui vous gêne, ce qui vous manque…"></textarea></p>
    <div class="duo">
      <p><label for="avis-nom">Prénom <span class="opt">(facultatif)</span></label><input id="avis-nom" name="prenom" autocomplete="given-name" maxlength="60"></p>
      <p><label for="avis-mail">E-mail <span class="opt">(facultatif, pour vous répondre)</span></label><input id="avis-mail" type="email" name="email" autocomplete="email" placeholder="vous@exemple.fr"></p>
    </div>
    <p class="check"><label><input type="checkbox" name="publication" value="oui"> J'accepte que mon avis soit publié sur le site, avec mon prénom seulement.</label></p>
    <p><button class="btn primary" type="submit">Envoyer</button></p>
    <p class="fine">Vos réponses sont enregistrées par notre hébergeur Netlify et ne servent qu'à améliorer NOMBRILL et à vous répondre. <a href="confidentialite.html">En savoir plus</a></p>
  </div>
  <p class="ok" role="status" hidden>Merci, votre message est bien arrivé !</p>
</form>
"""

RETRACT = legal("retour", "Retours", "Retours et droit de rétractation", """
<p>Vous avez 14 jours à compter de la réception de votre commande pour changer d'avis, sans donner de raison. Les frais de retour restent à votre charge.</p>
<h2>Comment faire</h2>
<ol><li>Remplissez le formulaire de retour ci-dessous, ou envoyez une déclaration claire à <a href="mailto:contact@nombrill.fr">contact@nombrill.fr</a>. Vous recevez un accusé de réception par e-mail.</li><li>Renvoyez le produit à 13 rue de Senlis, 59176 Masny dans les 14 jours suivant votre déclaration.</li><li>Vous êtes remboursé dans les 14 jours, par le même moyen de paiement.</li></ol>
<h2 id="demande">Demander un retour</h2>
<form class="avis" id="retour-form" name="retour" method="POST" action="/merci-retour.html" data-netlify="true" netlify-honeypot="site-web" data-avis>
  <input type="hidden" name="form-name" value="retour">
  <p class="hp"><label>Ne pas remplir <input name="site-web" tabindex="-1" autocomplete="off"></label></p>
  <div class="row">
    <div class="duo">
      <p><label for="r-nom">Nom et prénom</label><input id="r-nom" name="nom" required autocomplete="name" maxlength="100"></p>
      <p><label for="r-mail">E-mail</label><input id="r-mail" type="email" name="email" required autocomplete="email" placeholder="vous@exemple.fr"></p>
    </div>
    <p><label for="r-adr">Adresse de livraison</label><input id="r-adr" name="adresse" required autocomplete="street-address" maxlength="200"></p>
    <div class="duo">
      <p><label for="r-cmd">Numéro ou date de commande</label><input id="r-cmd" name="commande" required maxlength="60"></p>
      <p><label for="r-recu">Reçu le <span class="opt">(facultatif)</span></label><input id="r-recu" type="date" name="recu_le"></p>
    </div>
    <div class="duo">
      <p><label for="r-art">Article à retourner</label><select id="r-art" name="article" required><option value="">Choisir…</option><option>NOMBRILL Classic</option><option>Pack de démarrage (1 collier et 3 toiles)</option></select></p>
      <p><label for="r-col">Taille du collier</label><select id="r-col" name="collier"><option value="">Je ne sais pas</option><option>20 mm</option><option>21 mm</option><option>22 mm</option><option>23 mm</option><option>24 mm</option><option>25 mm</option><option>26 mm</option><option>27 mm</option><option>28 mm</option></select></p>
    </div>
    <div class="duo">
      <p><label for="r-qte">Quantité</label><select id="r-qte" name="quantite"><option>1</option><option>2</option><option>3</option><option>4</option><option>5 ou plus</option></select></p>
      <p><label for="r-etat">État de l'article</label><select id="r-etat" name="etat" required><option value="">Choisir…</option><option>Neuf, jamais sorti de l'emballage</option><option>Essayé une fois</option><option>Utilisé ou lavé</option></select></p>
    </div>
    <fieldset><legend>Motif du retour <span class="opt">(facultatif, vous n'avez pas à vous justifier)</span></legend><div class="choices">
      <label><input type="radio" name="motif" value="Ne va pas sur ma raclette"><span>Ne va pas sur ma raclette</span></label>
      <label><input type="radio" name="motif" value="Mauvaise taille de collier"><span>Mauvaise taille de collier</span></label>
      <label><input type="radio" name="motif" value="Article abîmé ou défectueux"><span>Article abîmé ou défectueux</span></label>
      <label><input type="radio" name="motif" value="Erreur dans la commande"><span>Erreur dans la commande</span></label>
      <label><input type="radio" name="motif" value="Ne me convient pas"><span>Ne me convient pas</span></label>
      <label><input type="radio" name="motif" value="Autre"><span>Autre</span></label>
    </div></fieldset>
    <p><label for="r-msg">Précisions <span class="opt">(facultatif)</span></label><textarea id="r-msg" name="precisions" rows="3" maxlength="2000"></textarea></p>
    <p class="check"><label><input type="checkbox" name="declaration" value="oui" required> Je vous notifie ma rétractation du contrat de vente des articles ci-dessus.</label></p>
    <p><button class="btn primary" type="submit">Envoyer ma demande de retour</button></p>
    <p class="fine">Votre demande est enregistrée par notre hébergeur Netlify et sert uniquement à traiter votre retour. <a href="confidentialite.html">En savoir plus</a></p>
  </div>
  <p class="ok" role="status" hidden>Demande reçue. Vous allez recevoir un accusé de réception par e-mail avec la marche à suivre pour renvoyer le colis.</p>
</form>
<p>Un avis ou une idée plutôt qu'un retour ? <a href="avis.html">Donnez votre avis</a>.</p>
""")

AVIS = legal("avis", "Votre avis", "Votre avis nous aide", """
<p>Une remarque sur le site, une idée, une question, ou votre avis après avoir essayé NOMBRILL : écrivez-nous ici. Chaque message est lu par Loïc, qui fabrique NOMBRILL. Si vous laissez votre e-mail, il vous répond.</p>
""" + AVIS_FORM + """
""")

MERCI_RETOUR = legal("merci-retour", "Retours", "Demande de retour reçue", """
<p>Votre demande est bien arrivée. Vous allez recevoir un accusé de réception par e-mail, avec l'adresse et la marche à suivre pour renvoyer le colis.</p>
<p><a href="index.html">Retour à l'accueil</a></p>
""")

MERCI_AVIS = legal("merci-avis", "Votre avis", "Merci pour votre message", """
<p>Il est bien arrivé et sera lu avec attention. Si vous avez laissé votre e-mail, vous aurez une réponse sous 48 h ouvrées.</p>
<p><a href="index.html">Retour à l'accueil</a></p>
""")

MERCI = """
<section class="wrap done" aria-labelledby="h-merci">
  <h1 id="h-merci">Merci pour votre commande.</h1>
  <p>Votre paiement est enregistré. Vous recevez la confirmation par e-mail de la part de notre prestataire de paiement, puis le numéro de suivi Colissimo à l'expédition.</p>
  <p>Une question sur votre commande : <a href="mailto:contact@nombrill.fr">contact@nombrill.fr</a></p>
  <div class="ctas"><a class="btn primary" href="pose.html">Revoir la pose</a><a class="btn ghost" href="index.html">Retour à l'accueil</a></div>
</section>
"""

PAGES = [
    ("index.html", "NOMBRILL, la serpillière pour raclette qui se pose sans dévisser", INDEX, {"scripts": '<script src="assets/viewer3d.js?v=20261108c"></script>'}),
    # Copie de l'accueil ouverte par le QR code imprimé (nombrill.fr/qr) : ses visites se comptent à part dans les statistiques
    ("qr.html", "NOMBRILL, la serpillière pour raclette qui se pose sans dévisser", INDEX, {"scripts": '<script src="assets/viewer3d.js?v=20261108c"></script>'}),
    ("produit.html", "NOMBRILL Classic, serpillière pour raclette 60 × 50 cm", PRODUIT,
     {"scripts": '<script src="assets/produit.js"></script>',
      "desc": "NOMBRILL Classic : serpillière pour raclette en coton gaufré, 60 × 50 cm, avec œillet central, fente à pressions et collier de 20 à 28 mm."}),
    ("pose.html", "Poser une serpillière sur une raclette en quatre gestes, NOMBRILL", POSE,
     {"scripts": '<script src="assets/viewer3d.js?v=20261108c"></script>',
      "desc": "Comment poser la serpillière NOMBRILL sur une raclette : clipser, bloquer, rabattre, essorer. Démonstration en 3D."}),
    ("compatibilite.html", "Quelle serpillière pour ma raclette ? Compatibilité et taille du manche, NOMBRILL", COMPAT,
     {"scripts": '<script src="assets/compat.js"></script>',
      "desc": "Vérifiez si NOMBRILL va sur votre raclette : raclette à manche central de 35 à 45 cm, manche de 2 à 2,8 cm de diamètre. Trouvez la taille du collier."}),
    ("gamme.html", "Serpillières pour raclette NOMBRILL : Classic et les toiles à venir", GAMME, {"desc": "Les serpillières pour raclette NOMBRILL : Classic en coton gaufré au lancement, puis Duo Micro, Pro, Dose et Nature."}),
    ("aide.html", "Questions fréquentes sur la serpillière pour raclette NOMBRILL", AIDE, {"desc": "Quelle raclette, quel manche, lavage, livraison et date de lancement : les réponses sur la serpillière pour raclette NOMBRILL.", "ld": FAQ_LD}),
    ("cgv.html", "Conditions générales de vente, NOMBRILL", CGV, {}),
    ("mentions.html", "Mentions légales, NOMBRILL", MENTIONS, {}),
    ("confidentialite.html", "Données personnelles, NOMBRILL", CONFID, {}),
    ("retractation.html", "Retours et rétractation, NOMBRILL", RETRACT, {}),
    ("admin.html", "Administration, NOMBRILL", ADMIN, {"scripts": '<script src="assets/admin.js"></script>'}),
    ("avis.html", "Donner votre avis, NOMBRILL", AVIS,
     {"desc": "Un avis, une idée ou une question sur la serpillière pour raclette NOMBRILL : écrivez-nous, chaque message est lu."}),
    ("merci-avis.html", "Merci pour votre message, NOMBRILL", MERCI_AVIS, {}),
    ("merci-retour.html", "Demande de retour reçue, NOMBRILL", MERCI_RETOUR, {}),
    ("404.html", "Page introuvable, NOMBRILL", NOTFOUND, {}),
    ("merci.html", "Merci pour votre commande, NOMBRILL", MERCI, {"body_attr": " data-clear-cart"}),
]


# ---------- Conseils : articles écrits dans le dossier articles/ ----------
import os as _os, re as _re, html as _html, json as _json

_ART_DIR = _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), "articles")
_MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
         "septembre", "octobre", "novembre", "décembre"]


def _date_fr(d):
    a, m, j = d.split("-")
    return f"{int(j)} {_MOIS[int(m) - 1]} {a}"


def _lire_articles():
    out = []
    if not _os.path.isdir(_ART_DIR):
        return out
    for n in sorted(_os.listdir(_ART_DIR), reverse=True):
        if not n.endswith(".html"):
            continue
        txt = open(_os.path.join(_ART_DIR, n), encoding="utf-8").read()
        m = _re.match(r"\s*<!--(.*?)-->(.*)", txt, _re.S)
        if not m:
            continue
        meta = dict(l.split(":", 1) for l in m.group(1).strip().splitlines() if ":" in l)
        meta = {k.strip(): v.strip() for k, v in meta.items()}
        slug = _re.sub(r"^\d{4}-\d{2}-\d{2}-", "", n[:-5])
        out.append({"fichier": f"conseils-{slug}.html", "titre": meta["titre"],
                    "description": meta["description"], "date": meta["date"], "corps": m.group(2).strip()})
    return out


ARTICLES = _lire_articles()

_liste = "".join(
    f'<li><a href="{a["fichier"]}"><strong>{a["titre"]}</strong></a><br>'
    f'<span>{_date_fr(a["date"])} · {a["description"]}</span></li>' for a in ARTICLES)
CONSEILS = legal("conseils", "Conseils", "Conseils pour laver ses sols",
                 "<p>Des réponses simples aux questions qu'on se pose en faisant le ménage.</p>"
                 f'<ul class="articles">{_liste}</ul>')

PAGES.append(("conseils.html", "Conseils pour laver ses sols, NOMBRILL", CONSEILS,
              {"desc": "Conseils pratiques pour laver carrelage, lino et tomettes avec une raclette et une serpillière."}))
for _a in ARTICLES:
    _corps = (f'<p class="date">Publié le {_date_fr(_a["date"])}</p>{_a["corps"]}'
              '<p class="fin"><a href="conseils.html">Tous les conseils</a> · '
              '<a href="produit.html">Découvrir NOMBRILL Classic</a></p>')
    PAGES.append((_a["fichier"], _html.escape(_a["titre"]) + ", NOMBRILL",
                  legal("art", '<a href="conseils.html">Conseils</a> / ' + _a["titre"], _a["titre"], _corps),
                  {"desc": _html.escape(_a["description"], quote=True),
                   "ld": '<script type="application/ld+json">' + _json.dumps({
                       "@context": "https://schema.org", "@type": "BlogPosting", "headline": _a["titre"],
                       "description": _a["description"], "datePublished": _a["date"], "inLanguage": "fr",
                       "url": "https://nombrill.fr/" + _a["fichier"],
                       "mainEntityOfPage": "https://nombrill.fr/" + _a["fichier"],
                       "image": "https://nombrill.fr/img/partage.jpg",
                       "author": {"@type": "Organization", "name": "NOMBRILL", "url": "https://nombrill.fr/"},
                       "publisher": {"@type": "Organization", "name": "NOMBRILL", "url": "https://nombrill.fr/"}},
                       ensure_ascii=False) + "</script>"}))
