// Panneau latéral : récupère la piste anglaise de l'épisode, suit la vidéo, affiche tout de suite la
// traduction instantanée de Chrome, puis les explications que l'hôte natif (Claude) pousse au fil de l'eau.
(function () {
  'use strict';
  const { pistesAnglaises, meilleurePiste } = VocabPlayback;
  const { parseSousTitres } = VocabSousTitres;
  const { cleMot, segments, lignesAMontrer, motsATraduire, choisirContenu } = VocabAffichage;
  const { choisirVoixBritannique, texteAPrononcer } = VocabVoix;
  const HOTE = 'com.raji.vocab_series';
  const RE_EPISODE = /crunchyroll\.com\/(?:[a-z]{2}(?:-[a-z]{2})?\/)?watch\//i;

  const $ = (id) => document.getElementById(id);
  const etat = {
    generation: 0, tabId: null, episode: null, guid: null, piste: '', titre: '', lignes: [], resultats: {},
    erreurs: new Set(), connus: new Set(), t: 0, jusqua: 0, fini: false, cleAffichee: '',
    positionEnvoyee: -1, positionEnvoyeeA: 0,
  };
  let port = null;
  const rapide = { traducteur: null, lignes: new Map(), mots: new Map(), file: [], actif: false };

  function el(balise, classe, texte) {
    const n = document.createElement(balise);
    if (classe) n.className = classe;
    if (texte !== undefined) n.textContent = texte;
    return n;
  }

  function statut(texte) { $('statut').textContent = texte; }

  function bandeau(texte) {
    $('bandeau').textContent = texte || '';
    $('bandeau').hidden = !texte;
  }

  function majStatut() {
    const n = Object.keys(etat.resultats).length;
    statut('Piste ' + etat.piste + ' · traduit : ' + n + ' / ' + etat.lignes.length + ' lignes'
      + (etat.fini || n >= etat.lignes.length ? '' : '…'));
  }

  // --- hôte natif -------------------------------------------------------------

  function connecter() {
    try {
      port = chrome.runtime.connectNative(HOTE);
    } catch (e) {
      bandeau('Traduction éteinte : ' + e.message);
      return false;
    }
    port.onMessage.addListener(recevoir);
    port.onDisconnect.addListener(() => {
      const raison = chrome.runtime.lastError ? chrome.runtime.lastError.message : 'hôte arrêté';
      port = null;
      bandeau('Traduction éteinte (' + raison + '). Les lignes anglaises restent affichées.');
      rafraichir(true);
    });
    return true;
  }

  function messageGlossaire() {
    etat.positionEnvoyee = position();
    etat.positionEnvoyeeA = Date.now();
    return { type: 'glossaire', episode: etat.guid, titre: etat.titre, lignes: etat.lignes, position: etat.positionEnvoyee };
  }

  // L'hôte traduit d'abord là où Raji regarde : il suit la lecture (toutes les 3 s au plus)
  // et chaque saut dans la vidéo (tout de suite).
  function signalerPosition(courantes) {
    if (!port || !etat.guid || !courantes.length) return;
    const pos = Math.min(...courantes);
    if (pos === etat.positionEnvoyee) return;
    const saut = Math.abs(pos - etat.positionEnvoyee) > 3;
    if (!saut && Date.now() - etat.positionEnvoyeeA < 3000) return;
    etat.positionEnvoyee = pos;
    etat.positionEnvoyeeA = Date.now();
    try {
      port.postMessage({ type: 'position', episode: etat.guid, position: pos });
    } catch (e) {
      // port fermé : onDisconnect s'en occupe
    }
  }

  function envoyerHote(msg) {
    const nouveau = !port;
    if (nouveau && !connecter()) return;
    try {
      // Un hôte relancé ne connaît pas l'épisode : on le lui redonne d'abord.
      if (nouveau && etat.guid && msg.type !== 'glossaire') port.postMessage(messageGlossaire());
      port.postMessage(msg);
    } catch (e) {
      port = null;
      bandeau('Traduction éteinte : ' + e.message);
    }
  }

  function recevoir(m) {
    if (m.type === 'connus') {
      etat.connus = new Set(m.mots.map(cleMot));
      rafraichir(true);
      return;
    }
    if (m.episode && m.episode !== etat.guid) return;
    if (m.type === 'paquet') {
      Object.assign(etat.resultats, m.resultats);
      Object.keys(m.resultats).forEach((k) => etat.erreurs.delete(Number(k)));
      majStatut();
      rafraichir(true);
    } else if (m.type === 'erreur-paquet') {
      m.indices.forEach((i) => etat.erreurs.add(i));
      bandeau('Traduction ratée pour ' + m.indices.length + ' lignes : ' + m.message);
      rafraichir(true);
    } else if (m.type === 'fini') {
      etat.fini = true;
      majStatut();
    } else if (m.type === 'exporte') {
      $('export').textContent = 'Vocabulaire prêt. Dis « range mon vocab » à Claude : il le range dans 06_ETUDES/anglais/series.';
    } else if (m.type === 'erreur') {
      bandeau(m.message);
    }
  }

  // --- voix britannique -------------------------------------------------------
  // Crunchyroll n'a pas de doublage britannique : le bouton 🔊 lit la ligne ou le mot avec la voix
  // britannique du Mac (Daniel), sans Internet.

  let voixGB = null;

  function chargerVoix() {
    voixGB = choisirVoixBritannique(speechSynthesis.getVoices());
  }

  function prononcer(texte) {
    const dit = texteAPrononcer(texte);
    if (!dit || !voixGB) return;
    speechSynthesis.cancel();
    const u = new SpeechSynthesisUtterance(dit);
    u.voice = voixGB;
    u.lang = voixGB.lang;
    u.rate = 0.9;
    speechSynthesis.speak(u);
  }

  function boutonVoix(texte) {
    const b = el('button', 'voix', '🔊');
    b.type = 'button';
    b.title = 'Écouter en anglais britannique';
    b.setAttribute('aria-label', 'Écouter « ' + texte + ' » en anglais britannique');
    b.addEventListener('click', () => prononcer(texte));
    return b;
  }

  // --- traduction instantanée ------------------------------------------------
  // Le traducteur intégré de Chrome tourne sur le Mac : une ligne en une fraction de seconde. Il couvre
  // l'écran le temps que Claude, en avance sur la vidéo, livre ses explications en contexte.

  async function preparerRapide(depuisClic) {
    if (rapide.traducteur || !('Translator' in self)) return;
    try {
      const dispo = await Translator.availability({ sourceLanguage: 'en', targetLanguage: 'fr' });
      if (dispo === 'unavailable') return;
      if (dispo !== 'available' && !depuisClic) {
        $('activer').hidden = false;
        return;
      }
      rapide.traducteur = await Translator.create({
        sourceLanguage: 'en',
        targetLanguage: 'fr',
        monitor(m) {
          m.addEventListener('downloadprogress', (e) => {
            $('activer').textContent = 'Téléchargement du traducteur… ' + Math.round(e.loaded * 100) + ' %';
          });
        },
      });
      $('activer').hidden = true;
      rafraichir(true);
    } catch (e) {
      // La première fois, Chrome exige un clic de Raji pour télécharger le traducteur.
      $('activer').hidden = false;
    }
  }

  function demanderRapide(indices) {
    rapide.file = indices.filter((i) => !etat.resultats[String(i)] && !rapide.lignes.has(i));
    pomper();
  }

  async function pomper() {
    if (!rapide.traducteur || rapide.actif) return;
    rapide.actif = true;
    const gen = etat.generation;
    try {
      while (rapide.file.length && gen === etat.generation) {
        const i = rapide.file.shift();
        if (etat.resultats[String(i)] || rapide.lignes.has(i)) continue;
        const texte = etat.lignes[i].texte;
        const ligne = { traduction: await rapide.traducteur.translate(texte), mots: [] };
        if (gen !== etat.generation) break;
        rapide.lignes.set(i, ligne);
        rafraichir(true);
        for (const mot of motsATraduire(texte, etat.connus)) {
          const cle = cleMot(mot);
          if (!rapide.mots.has(cle)) rapide.mots.set(cle, await rapide.traducteur.translate(mot));
          ligne.mots.push({ en: mot, fr: rapide.mots.get(cle) });
        }
        if (gen !== etat.generation) break;
        rafraichir(true);
      }
    } catch (e) {
      // traducteur en panne : Claude suffira
    } finally {
      rapide.actif = false;
    }
  }

  // --- épisode ----------------------------------------------------------------

  function nettoyerTitre(titre) {
    return titre.replace(/^(Watch|Regarder)\s+/i, '').replace(/\s*[-|–]\s*Crunchyroll\s*$/i, '').trim() || 'episode';
  }

  function position() {
    const i = etat.lignes.findIndex((l) => l.fin > etat.t);
    return i === -1 ? 0 : i;
  }

  function attendre(ms) {
    return new Promise((ok) => setTimeout(ok, ms));
  }

  async function attendrePistes(tabId, gen) {
    for (let essai = 0; essai < 15 && gen === etat.generation; essai++) {
      const r = await chrome.tabs.sendMessage(tabId, { type: 'donne-pistes' }).catch(() => null);
      if (r && r.pistes) return r;
      await attendre(1000);
    }
    return null;
  }

  async function demarrer() {
    const gen = ++etat.generation;
    Object.assign(etat, {
      tabId: null, episode: null, guid: null, piste: '', titre: '', lignes: [], resultats: {}, erreurs: new Set(),
      t: 0, jusqua: 0, fini: false, cleAffichee: '', positionEnvoyee: -1, positionEnvoyeeA: 0,
    });
    $('exporter').disabled = true;
    $('export').textContent = '';
    $('courantes').replaceChildren();
    $('avant').replaceChildren();
    $('titre-avant').hidden = true;
    bandeau('');
    rapide.lignes.clear();
    rapide.file = [];

    const [onglet] = await chrome.tabs.query({ active: true, currentWindow: true });
    if (gen !== etat.generation) return;
    if (!onglet || !RE_EPISODE.test(onglet.url || '')) {
      statut('Ouvre un épisode sur Crunchyroll.');
      return;
    }
    etat.tabId = onglet.id;
    etat.titre = nettoyerTitre(onglet.title || '');
    statut('Recherche des sous-titres…');

    const donnees = await attendrePistes(onglet.id, gen);
    if (gen !== etat.generation) return;
    if (!donnees) {
      statut('Sous-titres introuvables.');
      bandeau("Recharge la page (F5) et relance l'épisode : le panneau se remettra à jour tout seul.");
      return;
    }
    const candidates = pistesAnglaises(donnees.pistes);
    if (!candidates.length) {
      statut('Pas de sous-titres anglais pour cet épisode.');
      return;
    }

    // Toutes les pistes anglaises : sur un épisode doublé, l'une n'a que les panneaux, l'autre (CC) le dialogue.
    const echecs = [];
    const telechargees = await Promise.all(candidates.map(async (piste) => {
      try {
        const r = await fetch(piste.url);
        if (!r.ok) throw new Error('HTTP ' + r.status);
        return { piste, lignes: parseSousTitres(await r.text(), piste.format) };
      } catch (e) {
        echecs.push(new URL(piste.url).host + ' : ' + e.message);
        return { piste, lignes: [] };
      }
    }));
    if (gen !== etat.generation) return;

    const choix = meilleurePiste(telechargees);
    if (!choix) {
      statut('Sous-titres non téléchargés ou illisibles.');
      if (echecs.length) bandeau('Téléchargement impossible (' + echecs.join(' ; ') + ')');
      return;
    }
    etat.episode = donnees.guid;
    etat.lignes = choix.lignes;
    etat.piste = choix.piste.langue + (choix.piste.source === 'captions' ? ' CC' : '');
    // La piste fait partie de la clé : le cache ne mélange jamais deux pistes du même épisode.
    etat.guid = donnees.guid + (choix.piste.source === 'captions' ? '-cc' : '-st');
    const t = await chrome.tabs.sendMessage(onglet.id, { type: 'donne-temps' }).catch(() => null);
    if (gen !== etat.generation) return;
    if (typeof t === 'number') etat.t = t;
    $('exporter').disabled = false;
    majStatut();
    envoyerHote({ type: 'connus' });
    envoyerHote(messageGlossaire());
    rafraichir(true);
  }

  // --- affichage --------------------------------------------------------------

  function carte(i) {
    const ligne = etat.lignes[i];
    const contenu = choisirContenu(etat.resultats[String(i)], rapide.lignes.get(i));
    const div = el('div', 'ligne');
    const mots = contenu ? contenu.mots.filter((m) => !etat.connus.has(cleMot(m.en))) : [];

    const en = el('p', 'en');
    for (const s of segments(ligne.texte, mots.map((m) => m.en))) {
      en.append(s.mot ? el('mark', null, s.texte) : document.createTextNode(s.texte));
    }
    if (voixGB && texteAPrononcer(ligne.texte)) en.append(' ', boutonVoix(ligne.texte));
    div.append(en);

    if (!contenu) {
      const attente = etat.erreurs.has(i) ? 'traduction indisponible' : port || rapide.traducteur ? 'traduction en cours…' : '';
      if (attente) div.append(el('p', 'attente', attente));
      return div;
    }
    if (contenu.traduction) div.append(el('p', 'fr', contenu.traduction));
    if (mots.length) {
      const ul = el('ul', 'mots');
      for (const m of mots) {
        const li = el('li');
        const bouton = el('button', 'connu', 'je connais');
        bouton.type = 'button';
        bouton.title = 'Ne plus me montrer « ' + m.en + ' »';
        bouton.addEventListener('click', () => {
          etat.connus.add(cleMot(m.en));
          envoyerHote({ type: 'connu', mot: m.en });
          rafraichir(true);
        });
        const sens = el('span', null, m.fr);
        if (m.uk) sens.append(' ', el('em', 'uk', 'UK : ' + m.uk));
        li.append(el('b', null, m.en));
        if (voixGB) li.append(boutonVoix(m.uk || m.en));
        li.append(sens, bouton);
        ul.append(li);
      }
      div.append(ul);
    }
    if (contenu.rapide) div.append(el('p', 'attente', '⚡ traduction rapide · les explications de Claude arrivent'));
    return div;
  }

  function rafraichir(force) {
    if (!etat.lignes.length) return;
    const { courantes, avant } = lignesAMontrer(etat.lignes, etat.t);
    signalerPosition(courantes);
    const cle = courantes.join(',') + '|' + avant.length + '|' + (avant.length ? avant[0] : '');
    if (!force && cle === etat.cleAffichee) return;
    etat.cleAffichee = cle;
    // Instantané : les lignes à l'écran d'abord, puis les 10 suivantes pour qu'elles soient prêtes.
    const apres = courantes.length ? Math.max(...courantes) + 1 : 0;
    demanderRapide([...courantes, ...Array.from({ length: 10 }, (_, k) => apres + k).filter((i) => i < etat.lignes.length)]);
    $('courantes').replaceChildren(...courantes.map(carte));
    $('avant').replaceChildren(...avant.map(carte));
    $('titre-avant').hidden = !avant.length;
  }

  // --- événements -------------------------------------------------------------

  chrome.runtime.onMessage.addListener((msg, expediteur) => {
    if (!msg || !expediteur.tab) return;
    if (msg.type === 'pistes-changees') {
      if (expediteur.tab.active && msg.guid !== etat.episode) demarrer();
    } else if (msg.type === 'temps' && expediteur.tab.id === etat.tabId) {
      etat.t = msg.t;
      etat.jusqua = Math.max(etat.jusqua, msg.t);
      rafraichir(false);
    }
  });

  chrome.tabs.onActivated.addListener(() => demarrer());

  $('activer').addEventListener('click', () => preparerRapide(true));

  $('exporter').addEventListener('click', () => {
    if (!etat.guid) return;
    $('export').textContent = 'Export en cours…';
    envoyerHote({ type: 'export', episode: etat.guid, titre: etat.titre, jusqua: etat.jusqua });
  });

  speechSynthesis.addEventListener('voiceschanged', () => {
    chargerVoix();
    rafraichir(true);
  });
  chargerVoix();
  preparerRapide(false);
  demarrer();
})();
