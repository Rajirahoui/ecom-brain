// Le moteur de Luckas : comprend une question et choisit une réponse écrite dans la base.
// Il ne fabrique aucun texte : il choisit, puis remplit un gabarit avec des données vérifiées.
import { jetons, racine, VIDES } from './normaliser.mjs';
import { creerVocabulaire } from './vocabulaire.mjs';
import { creerIndex } from './index.mjs';
import { creerDetecteur } from './produits.mjs';
import { remplir } from './gabarit.mjs';
import { distance } from './distance.mjs';

const SALUTS = new Set(['bonjour', 'bonsoir', 'salut', 'coucou', 'hello', 'hey']);
// « bonjours », « saluts » : la salutation se reconnaît à sa racine.
const estSalut = m => SALUTS.has(m) || SALUTS.has(racine(m)) ||
  // Faute de frappe sur une salutation : 1 lettre jusqu'à 7 lettres, 2 à partir de 8 (« bonjourrs »), même initiale.
  // « salon » n'est pas « salut ».
  (m.length >= 5 && [...SALUTS].some(s => s.length >= 5 && s[0] === m[0] && distance(m, s, 2) <= (m.length >= 8 ? 2 : 1)));

// L'index ne dépend que des intentions, des familles et des produits : on le prépare une fois par base
// (le banc crée un Luckas neuf pour chaque question).
const preparations = new WeakMap();
function preparer(base) {
  const deja = preparations.get(base.intentions);
  if (deja && deja.familles === base.familles && deja.produitsSource === base.produits) return deja;
  const mots = new Set();
  for (const i of base.intentions) for (const f of i.formulations) for (const m of jetons(f)) mots.add(m);
  const voc = creerVocabulaire({ familles: base.familles, mots, vides: VIDES });
  const docs = [];
  for (const i of base.intentions) for (const f of i.formulations) docs.push({ id: i.id, termes: jetons(f).map(voc.canon) });
  const prep = {
    familles: base.familles,
    produitsSource: base.produits,
    voc,
    index: creerIndex(docs),
    parId: new Map(base.intentions.map(i => [i.id, i])),
    produits: new Map(base.produits.map(p => [p.handle, p])),
    detecter: creerDetecteur(base.produits)
  };
  preparations.set(base.intentions, prep);
  return prep;
}

export function creerLuckas(base, { produitPage = null, alea = Math.random } = {}) {
  const { voc, index, parId, produits, detecter } = preparer(base);

  const derniers = new Map();
  let dernierProduit = null;
  let attente = null;

  function choisir(liste, cle) {
    if (liste.length === 1) return liste[0];
    let i = Math.floor(alea() * liste.length) % liste.length;
    if (derniers.get(cle) === i) i = (i + 1) % liste.length;
    derniers.set(cle, i);
    return liste[i];
  }

  // La pièce que le client vient de citer (« mon salon ») : Luckas la reprend dans sa réponse.
  let brutsCourants = [];
  function pieceClient() {
    const presents = new Set(brutsCourants.flatMap(m => [m, racine(m)]));
    const cle = Object.keys(base.pieces ?? {}).find(k => presents.has(k));
    return cle ? base.pieces[cle] : 'pièce';
  }

  function valeurs(p) {
    const v = { nom: p.nom, designation: p.designation, pieceClient: pieceClient() };
    for (const [cle, val] of Object.entries(p.champs ?? {})) {
      if (val == null) continue;
      v[cle] = Array.isArray(val) ? choisir(val, `${p.handle}.${cle}`) : val;
    }
    if (produitPage?.handle === p.handle && produitPage.prix) v.prix = produitPage.prix;
    return v;
  }

  const sortie = (type, texte, intention, produit, salue) => ({
    type,
    texte: salue ? `${choisir(base.textes.bonjour, '_bonjour')} ${texte}` : texte,
    intention,
    produit
  });

  function repli(salue) {
    attente = null;
    return sortie('repli', choisir(base.textes.repli, '_repli'), null, null, salue);
  }

  // Filet de sécurité : la question est mal comprise, mais elle parle d'un sujet connu (retour, livraison,
  // garantie…) ; Luckas répond sur ce sujet plutôt que de renvoyer au mail (Raji, 2026-10-11).
  function secours(termes, produit, salue) {
    const carte = base.sujetsParDefaut ?? {};
    // … seulement si Luckas comprend presque tous les mots : « abonnement Netflix » ne déclenche pas le prix.
    if (index.couverture(termes) < (base.seuils.secours ?? 0)) return repli(salue);
    for (const t of termes) {
      const id = carte[t];
      if (id && parId.has(id)) return repondreA(parId.get(id), produit, salue);
    }
    return repli(salue);
  }

  function repondreA(intention, produit, salue) {
    if (intention.type === 'produit') {
      const p = produit ?? dernierProduit ?? (produitPage ? produits.get(produitPage.handle) : null) ?? null;
      // Sur la fiche d'un produit que la base ne connaît pas encore, demander « quel modèle ? » serait absurde.
      if (!p && produitPage && !produits.has(produitPage.handle)) return repli(salue);
      if (!p) {
        attente = { type: 'modele', intention: intention.id };
        return sortie('modele', choisir(base.textes.modele, '_modele'), intention.id, null, salue);
      }
      dernierProduit = p;
      attente = null;
      const v = valeurs(p);
      const manque = intention.champ && v[intention.champ] == null;
      const liste = manque ? intention.sinon : intention.reponses;
      return sortie('reponse', remplir(choisir(liste, intention.id + (manque ? '?' : '')), v), intention.id, p.handle, salue);
    }
    attente = null;
    if (produit) dernierProduit = produit;
    const texte = remplir(choisir(intention.reponses, intention.id), {});
    return sortie('reponse', texte, intention.id, null, salue && intention.type !== 'conversation');
  }

  function decider(texte) {
    const bruts = jetons(texte);
    brutsCourants = bruts;
    const trouve = detecter(bruts);
    const produit = trouve ? produits.get(trouve.handle) : null;
    const salue = bruts.some(estSalut);
    let reste = bruts.filter((_, i) => !trouve?.indices.has(i));
    const sansSalut = reste.filter(m => !estSalut(m));
    if (sansSalut.length) reste = sansSalut;
    const salueContenu = salue && sansSalut.length > 0;
    const termes = reste.map(voc.canon).filter(Boolean);

    if (attente?.type === 'modele' && produit) {
      const s = termes.length ? index.noter(termes)[0] : null;
      const cible = s && s.score >= base.seuils.reponse ? parId.get(s.id) : parId.get(attente.intention);
      return repondreA(cible, produit, salueContenu);
    }

    if (!termes.length) {
      if (produit) {
        dernierProduit = produit;
        attente = null;
        return sortie('produit-seul', remplir(choisir(base.textes.produitSeul, '_ps'), valeurs(produit)), null, produit.handle, false);
      }
      return repli(false);
    }

    const scores = index.noter(termes);

    // Après une réponse double, la mémoire des deux sujets ne sert qu'à une relance courte (« et les frais ? »).
    // Une vraie nouvelle question, comprise pour elle-même, garde sa propre réponse (Raji, 2026-10-11).
    if (attente?.type === 'precision') {
      const [g] = scores;
      const nouvelle = g && g.score >= base.seuils.reponse && !attente.candidats.includes(g.id);
      const parmi = scores.filter(s => attente.candidats.includes(s.id));
      const [x, y] = parmi;
      if (!nouvelle && x && x.score >= base.seuils.precision && (!y || x.score - y.score >= base.seuils.ecart)) {
        return repondreA(parId.get(x.id), produit, salueContenu);
      }
      attente = null;
    }

    const [a, b] = scores;
    // La couverture ne filtre que les scores moyens : un score fort dit déjà que la question est comprise.
    const comprise = a && (a.score >= (base.seuils.fort ?? Infinity) || a.couverture >= (base.seuils.couverture ?? 0));
    // Une réplique de conversation (« merci », « je m'appelle Luckas ») ne part que sur un score élevé :
    // un mot isolé (« facture au nom de ma société ») ne doit pas la déclencher.
    const minimum = parId.get(a?.id)?.type === 'conversation' ? (base.seuils.conversation ?? base.seuils.reponse) : base.seuils.reponse;
    if (!a || a.score < minimum || !comprise) return secours(termes, produit, salueContenu);
    const net = a.score >= (base.seuils.certitude ?? Infinity);
    const egalite = !net && b && b.score >= base.seuils.reponse && a.score - b.score < base.seuils.ecart;
    // Un mot seul (« temps », « quand ») ne répond que s'il colle à une formulation ; sinon, une question de
    // précision s'il hésite entre deux sujets, ou le repli.
    if (new Set(termes).size === 1 && a.score < (base.seuils.motSeul ?? 0) && !egalite) return secours(termes, produit, salueContenu);
    if (egalite) {
      const ia = parId.get(a.id);
      const ib = parId.get(b.id);
      if (ia.sujet && ib.sujet) {
        // Deux sujets à égalité : un vendeur donne les deux réponses plutôt que de redemander (Raji, 2026-10-11).
        // La conversation garde les deux candidats : « et les frais ? » tranche ensuite.
        const ra = repondreA(ia, produit, salueContenu);
        const rb = repondreA(ib, produit, false);
        attente = { type: 'precision', candidats: [a.id, b.id] };
        if (ra.type !== 'reponse' || rb.type !== 'reponse') return ra.type === 'reponse' ? ra : rb;
        return { type: 'double', texte: `${ra.texte} ${rb.texte}`, intention: a.id, intentions: [a.id, b.id], produit: ra.produit ?? rb.produit };
      }
    }
    return repondreA(parId.get(a.id), produit, salueContenu);
  }

  return {
    repondre(texte) {
      try {
        return decider(texte);
      } catch {
        return repli(false);
      }
    },
    // Préambule : un message qui n'appelle pas de vraie réponse s'il est suivi d'une question
    // (« bonjour », « j'ai une question »). Calcul pur : l'état de la conversation n'est pas touché.
    estPreambule(texte) {
      const bruts = jetons(texte);
      if (!bruts.length) return false;
      const termes = bruts.filter(m => !estSalut(m)).map(voc.canon).filter(Boolean);
      if (!termes.length) return true;
      const [a] = index.noter(termes);
      return !!a && (base.preambules ?? []).includes(a.id) && a.score >= (base.seuils.conversation ?? base.seuils.reponse);
    },
    accueil() {
      const p = produitPage ? produits.get(produitPage.handle) : null;
      const avecProduit = base.textes.accueil.filter(t => t.includes('{'));
      const liste = p && avecProduit.length ? avecProduit : base.textes.accueil.filter(t => !t.includes('{'));
      return remplir(choisir(liste.length ? liste : ['Bonjour.'], '_accueil'), p ? valeurs(p) : {});
    }
  };
}
