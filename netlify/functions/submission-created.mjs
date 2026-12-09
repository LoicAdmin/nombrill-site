// Netlify lance cette fonction à chaque envoi validé d'un formulaire du site (les envois classés spam sont exclus).
// Pour le formulaire « retour », elle envoie au client un accusé de réception de sa demande de rétractation
// (obligation légale, article L221-21 du Code de la consommation), par l'API d'e-mails de Brevo.
// Réglages dans Netlify (variables d'environnement) : BREVO_API_KEY obligatoire, EXPEDITEUR facultatif (contact@nombrill.fr par défaut).

const ADRESSE_RETOUR = "NOMBRILL, Loïc Martinot, 13 rue de Senlis, 59176 Masny";

function esc(t) {
  return String(t || "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
}

function dateFr(d) {
  return d.toLocaleDateString("fr-FR", { day: "numeric", month: "long", year: "numeric", timeZone: "Europe/Paris" });
}

export function construireMail(data, recuLe = new Date()) {
  const lignes = [
    ["Commande", data.commande],
    ["Article", data.article],
    ["Taille du collier", data.collier],
    ["Quantité", data.quantite],
    ["État de l'article", data.etat],
    ["Motif", data.motif],
  ].filter(([, v]) => v);
  const nom = (data.nom || "").trim();
  const jour = dateFr(recuLe);
  const recapTxt = lignes.map(([k, v]) => `- ${k} : ${v}`).join("\n");
  const recapHtml = lignes.map(([k, v]) => `<li>${esc(k)} : ${esc(v)}</li>`).join("");
  const textContent =
`Bonjour${nom ? " " + nom : ""},

Nous avons bien reçu le ${jour} votre demande de rétractation pour la commande suivante :
${recapTxt}

Pour la suite :
1. Renvoyez le ou les articles dans les 14 jours, à l'adresse : ${ADRESSE_RETOUR}. Les frais de retour restent à votre charge.
2. Nous vous remboursons dans les 14 jours suivant votre demande, par le même moyen de paiement. Le remboursement peut attendre que le colis nous soit parvenu.

Une question ? Répondez simplement à ce message.

Loïc, NOMBRILL
https://nombrill.fr`;
  const htmlContent =
`<p>Bonjour${nom ? " " + esc(nom) : ""},</p>
<p>Nous avons bien reçu le ${esc(jour)} votre demande de rétractation pour la commande suivante :</p>
<ul>${recapHtml}</ul>
<p><b>Pour la suite :</b></p>
<ol><li>Renvoyez le ou les articles dans les 14 jours, à l'adresse : ${esc(ADRESSE_RETOUR)}. Les frais de retour restent à votre charge.</li>
<li>Nous vous remboursons dans les 14 jours suivant votre demande, par le même moyen de paiement. Le remboursement peut attendre que le colis nous soit parvenu.</li></ol>
<p>Une question ? Répondez simplement à ce message.</p>
<p>Loïc, NOMBRILL<br><a href="https://nombrill.fr">nombrill.fr</a></p>`;
  return { subject: "Votre demande de retour NOMBRILL est bien reçue", textContent, htmlContent, nom };
}

export const handler = async (event) => {
  let payload;
  try {
    payload = JSON.parse(event.body).payload;
  } catch (e) {
    return { statusCode: 400, body: "Requête illisible" };
  }
  if (!payload || payload.form_name !== "retour") return { statusCode: 200, body: "Rien à faire" };

  const data = payload.data || {};
  const email = (data.email || "").trim();
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return { statusCode: 200, body: "Pas d'e-mail valide" };

  const cle = process.env.BREVO_API_KEY;
  if (!cle) {
    console.error("BREVO_API_KEY manquante : accusé de réception non envoyé à", email);
    return { statusCode: 200, body: "Clé d'envoi manquante" };
  }
  const expediteur = process.env.EXPEDITEUR || "contact@nombrill.fr";
  const recu = payload.created_at ? new Date(payload.created_at) : new Date();
  const mail = construireMail(data, isNaN(recu) ? new Date() : recu);

  const r = await fetch("https://api.brevo.com/v3/smtp/email", {
    method: "POST",
    headers: { "api-key": cle, "Content-Type": "application/json", accept: "application/json" },
    body: JSON.stringify({
      sender: { email: expediteur, name: "NOMBRILL" },
      to: [{ email, ...(mail.nom ? { name: mail.nom.slice(0, 70) } : {}) }],
      replyTo: { email: expediteur, name: "NOMBRILL" },
      subject: mail.subject,
      htmlContent: mail.htmlContent,
      textContent: mail.textContent,
    }),
  });
  if (!r.ok) {
    console.error("Envoi Brevo refusé", r.status, await r.text());
    return { statusCode: 502, body: "Envoi refusé" };
  }
  return { statusCode: 200, body: "Accusé de réception envoyé" };
};
