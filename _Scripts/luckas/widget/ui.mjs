// Interface du chat : file d'attente des questions, indicateur de frappe, historique de la visite.
import { creerLuckas } from '../moteur.mjs';
import { delaiFrappe, decouper } from '../rythme.mjs';

const MAIL = /[\w.+-]+@[\w-]+(?:\.[\w-]+)+/g;
const CLE = 'luckas-fil';

export function demarrer({ racine, base, produitPage = null, enAttente = [], alea = Math.random, attendre = ms => new Promise(r => setTimeout(r, ms)) }) {
  const luckas = creerLuckas(base, { produitPage, alea });
  const fil = racine.querySelector('[data-lk-fil]');
  const frappe = racine.querySelector('[data-lk-frappe]');
  const form = racine.querySelector('[data-lk-form]');
  const champ = racine.querySelector('[data-lk-champ]');
  // Une seule chaîne pour tout ce que Luckas dit : l'accueil puis chaque réponse, dans l'ordre, sans se croiser.
  let chaine = Promise.resolve();
  const enFile = fn => (chaine = chaine.then(fn, fn));
  let historique = [];
  const produitDeLaPage = produitPage ? base.produits.find(p => p.handle === produitPage.handle) : null;
  const nomPage = produitDeLaPage?.nom ?? '';
  // Luckas ne parle jamais en premier (Raji, 2026-10-11) : le champ invite à poser la question sur le produit.
  if (produitDeLaPage) champ.placeholder = `Votre question sur ${produitDeLaPage.designation}`;

  const lire = () => { try { return JSON.parse(sessionStorage.getItem(CLE) || '[]'); } catch { return []; } };
  const sauver = () => { try { sessionStorage.setItem(CLE, JSON.stringify(historique.slice(-60))); } catch { /* navigation privée */ } };

  function afficher({ qui, texte, question = '', produit = '' }) {
    const li = document.createElement('li');
    li.className = `e-lk__msg e-lk__msg--${qui}`;
    if (qui === 'client') li.textContent = texte;
    else {
      let pos = 0;
      for (const m of texte.matchAll(MAIL)) {
        li.append(texte.slice(pos, m.index));
        const a = document.createElement('a');
        const sujet = produit ? `Question sur ${produit}` : 'Question pour Estrora';
        a.href = `mailto:${m[0]}?subject=${encodeURIComponent(sujet)}&body=${encodeURIComponent(question ? `${question}\n\n` : '')}`;
        a.textContent = m[0];
        li.append(a);
        pos = m.index + m[0].length;
      }
      li.append(texte.slice(pos));
    }
    fil.append(li);
    fil.scrollTop = fil.scrollHeight;
  }

  function ajouter(msg) { historique.push(msg); sauver(); afficher(msg); }

  async function dire(texte, contexte = {}) {
    const morceaux = decouper(texte);
    for (let k = 0; k < morceaux.length; k++) {
      frappe.hidden = false;
      const d = delaiFrappe(morceaux[k], alea);
      await attendre(k === 0 ? d : Math.round(d * 0.6));
      frappe.hidden = true;
      ajouter({ qui: 'luckas', texte: morceaux[k], ...contexte });
    }
  }

  function poser(question) {
    ajouter({ qui: 'client', texte: question });
    enFile(async () => {
      const r = luckas.repondre(question);
      const produit = (r.produit ? base.produits.find(p => p.handle === r.produit)?.nom : null) ?? nomPage;
      await dire(r.texte, { question, produit });
    });
  }

  form.addEventListener('submit', e => {
    e.preventDefault();
    const q = champ.value.trim();
    if (!q) return;
    champ.value = '';
    poser(q);
  });

  // Les questions tapées pendant le chargement ont été affichées par le snippet : on les reprend ici.
  racine.querySelectorAll('[data-lk-attente]').forEach(li => li.remove());
  historique = lire();
  historique.forEach(afficher);
  enAttente.forEach(poser);
}
