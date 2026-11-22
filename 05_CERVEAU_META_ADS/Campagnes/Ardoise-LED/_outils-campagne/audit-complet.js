// Audit COMPLET, LECTURE SEULE, de la campagne dans l'éditeur du Gestionnaire de publicités.
// Lance un balayage en tâche de fond dans la page (résultats dans window.__audit), puis rend la main.
// Relève chaque ensemble (objectif, pixel, événement, attribution, date, heure, limites, contrôles,
// langue, annonceur, placements) et chaque pub (nom, vidéo réellement posée, URL, titre, description,
// bouton, empreinte du texte, Instagram, réglages par défaut). Rien n'est modifié : le seul dialogue
// ouvert (« Modifier la vidéo ») est refermé par « Annuler ».
async (page) => {
  return await page.evaluate(() => {
    const ENS = ['B001 – Vidéo – Bye bye la tablette', 'B002 – Vidéo – Calme', 'B003 – Vidéo – Maman conquise', 'B004 – Vidéo – Lâcher l’écran', 'B005 – Vidéo – Calme au resto', 'B006 – Vidéo – Remplacer les écrans', 'B007 – Vidéo – Petits artistes', 'B008 – Vidéo – Oublier l’iPad'];
    const H = { 1: [2, 3], 2: [2, 3], 3: [1, 2], 4: [2, 3], 5: [1, 3], 6: [2, 3], 7: [1, 3], 8: [1, 2] };
    const PUBS = [];
    for (let n = 1; n <= 8; n++) {
      PUBS.push([`${n}.1 – Complète`, `B00${n}-1-complete.mp4`, ENS[n - 1]]);
      PUBS.push([`${n}.2 – Hook ${H[n][0]}`, `B00${n}-2-hook${H[n][0]}.mp4`, ENS[n - 1]]);
      PUBS.push([`${n}.3 – Hook ${H[n][1]}`, `B00${n}-3-hook${H[n][1]}.mp4`, ENS[n - 1]]);
    }
    const sleep = ms => new Promise(r => setTimeout(r, ms));
    const txt = e => (e?.innerText || '').replace(/​/g, '');
    const clic = el => ['pointerdown', 'mousedown', 'pointerup', 'mouseup', 'click'].forEach(t => el.dispatchEvent(new MouseEvent(t, { bubbles: true })));
    const scrollable = el => { let s = el; while (s && !(s.scrollHeight > s.clientHeight + 50 && /auto|scroll/.test(getComputedStyle(s).overflowY))) s = s.parentElement; return s; };
    const gauche = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.left > 90 && r.left < 460; };
    const feuilles = () => [...document.querySelectorAll('span,div')].filter(e => e.children.length === 0 && gauche(e));
    const feuille = name => feuilles().find(e => e.textContent.trim() === name);
    async function trouver(name) {
      let f = feuille(name); if (f) return f;
      const any = feuilles().find(e => /^(B00\d – |\d\.\d – )/.test(e.textContent.trim()));
      const box = any && scrollable(any);
      if (!box) return null;
      for (let y = 0; y <= box.scrollHeight + 200; y += 200) { box.scrollTop = y; await sleep(400); f = feuille(name); if (f) return f; }
      return null;
    }
    async function attendre(fn, ms = 15000) { const t0 = Date.now(); while (Date.now() - t0 < ms) { const v = fn(); if (v) return v; await sleep(300); } return null; }
    const val = sel => [...document.querySelectorAll(sel)].map(e => e.value);
    const formulaire = label => { const el = [...document.querySelectorAll('span,div,h3')].find(e => e.children.length === 0 && e.textContent.trim() === label); return el && scrollable(el); };
    const empreinte = s => { let h = 0; for (const c of s) h = (h * 31 + c.codePointAt(0)) >>> 0; return h.toString(16) + '/' + s.length; };

    const SEULES = window.__auditSeules || null; // liste de noms de pubs à relire, sinon toutes
    const SANS_ENS = !!window.__auditSansEnsembles;
    window.__audit = { etat: 'en cours', ensembles: [], pubs: [], erreurs: [] };
    (async () => {
      for (const nom of (SANS_ENS ? [] : ENS)) {
        try {
          const f = await trouver(nom); if (!f) { window.__audit.erreurs.push('ensemble introuvable ' + nom); continue; }
          f.scrollIntoView({ block: 'center' }); clic(f);
          if (!await attendre(() => val('input[placeholder="Entrez le nom de votre ensemble de publicités ici..."]')[0] === nom)) { window.__audit.erreurs.push('ensemble non ouvert ' + nom); continue; }
          await sleep(1500);
          const box = formulaire('Lieu de conversion');
          let t = '';
          for (const pos of [0, 0.2, 0.4, 0.6, 0.8, 1]) { box.scrollTop = box.scrollHeight * pos; await sleep(900); t += '\n' + txt(box); }
          box.scrollTop = 0;
          t = t.replace(/\n{2,}/g, '\n');
          const m = re => (t.match(re) || [])[1] || '?';
          const hh = [...document.querySelectorAll('[role="spinbutton"]')].map(e => e.getAttribute('aria-valuenow') || e.getAttribute('aria-valuetext'));
          const ctrl = (t.match(/Contrôles\n[^\n]*\n([\s\S]*?)Voir plus de contrôles/) || [])[1] || '?';
          window.__audit.ensembles.push({
            nom, statut: (() => { const sw = [...document.querySelectorAll('[role="switch"],input[type="checkbox"]')].find(e => { const r = e.getBoundingClientRect(); return r.top < 60 && r.left > 1300; }); const lib = [...document.querySelectorAll('span,div')].filter(e => e.children.length === 0 && /^(Brouillon|Statuts mélangés|Actif|Désactivé|En pause|Publié)$/.test(e.textContent.trim()) && e.getBoundingClientRect().top < 60 && e.getBoundingClientRect().left > 1200).map(e => e.textContent.trim()); return (lib[0] || '?') + '/' + (sw ? (sw.getAttribute('aria-checked') ?? sw.checked) : '?'); })(),
            objectif: m(/(Maximiser le nombre de conversions|Maximiser la valeur des conversions)/),
            pixel: m(/Pixel\n([^\n]+)/),
            evenement: m(/conversion\nÉvènement\n([^\n]+)/),
            attribution: m(/Modèle d’attribution\n(?:Modèle d’attribution\n)?([^\n]+)/),
            date: val('input[placeholder="jj/mm/aaaa"]')[0], heure: hh.slice(0, 2).join(':'),
            limites: m(/Limites de dépenses pour l’ensemble de publicités\n([^\n]+)/),
            controles: [...new Set(ctrl.split('\n').filter(x => x && x !== 'Fermer'))].join(' | ').slice(0, 140),
            langue: /\nLangues?\n/.test(t) ? m(/\nLangues?\n([^\n]+)/) : 'aucune',
            annonceur: m(/\* Annonceur\n([^\n]+)/),
            placements: m(/Placements\n([^\n]+)/),
          });
        } catch (e) { window.__audit.erreurs.push(nom + ': ' + e.message); }
      }
      for (const [nom, video, ens] of PUBS.filter(p => !SEULES || SEULES.includes(p[0]))) {
        try {
          const f = await trouver(nom); if (!f) { window.__audit.erreurs.push('pub introuvable ' + nom); continue; }
          f.scrollIntoView({ block: 'center' }); clic(f);
          const enTete = () => [...document.querySelectorAll('span,div')].some(e => e.children.length === 0 && e.textContent.trim() === nom && (() => { const r = e.getBoundingClientRect(); return r.width > 0 && r.top < 45 && r.left > 460; })());
          if (!await attendre(enTete)) { window.__audit.erreurs.push('pub non ouverte ' + nom); continue; }
          { const b0 = [...document.querySelectorAll('div')].find(e => e.scrollHeight > e.clientHeight + 50 && /auto|scroll/.test(getComputedStyle(e).overflowY) && e.getBoundingClientRect().left > 460 && e.getBoundingClientRect().left < 520); if (b0) b0.scrollTop = 0; }
          await attendre(() => val('input[placeholder*="nom de votre publicité"]').some(v => v === nom), 8000);
          await sleep(1500);
          const box = formulaire('Nom de la publicité');
          let bouton = null; window.__tmpMulti = '?'; window.__tmpDest = '?';
          for (const pos of [0, 0.3, 0.45, 0.6, 0.75, 0.9]) {
            const mc = [...document.querySelectorAll('input[type="checkbox"]')].find(e => { let s = e, l = ''; for (let k = 0; k < 8 && s && l.length < 5; k++) { s = s.parentElement; l = (s?.innerText || '').trim(); } return l.startsWith('Publicités multi-annonceurs'); });
            if (mc) window.__tmpMulti = String(mc.checked);
            const dz = [...document.querySelectorAll('span,div,h4')].find(e => e.children.length === 0 && e.textContent.trim() === 'Destinations personnalisées');
            if (dz) { let s2 = dz; for (let i = 0; i < 3 && s2; i++) s2 = s2.parentElement; window.__tmpDest = (s2.innerText.split(String.fromCharCode(10)).filter(x => /^(Désactivé|Activé)/.test(x))).join(' ; '); }
            bouton = [...document.querySelectorAll('[role="button"]')].find(b => b.innerText.trim() === 'Modifier le contenu multimédia');
            if (bouton) break; if (box) box.scrollTop = box.scrollHeight * pos; await sleep(1200);
          }
          const tp = document.querySelector('[role="combobox"][aria-label="Décrivez l’objet de votre publicité"]');
          const r = {
            statut: (() => { const sw = [...document.querySelectorAll('[role="switch"],input[type="checkbox"]')].find(e => { const r = e.getBoundingClientRect(); return r.top < 60 && r.left > 1300; }); const lib = [...document.querySelectorAll('span,div')].filter(e => e.children.length === 0 && /^(Brouillon|Statuts mélangés|Actif|Désactivé|En pause|Publié)$/.test(e.textContent.trim()) && e.getBoundingClientRect().top < 60 && e.getBoundingClientRect().left > 1200).map(e => e.textContent.trim()); return (lib[0] || '?') + '/' + (sw ? (sw.getAttribute('aria-checked') ?? sw.checked) : '?'); })(),
            nom, ensemble: ens, adset: new URL(location.href).searchParams.get('selected_adset_ids'),
            url: val('input[placeholder^="Entrez l’URL"]')[0],
            titre: val('input[placeholder="Écrivez un court titre"]')[0],
            desc: [...document.querySelectorAll('textarea')].map(e => e.value).find(Boolean),
            cta: [...document.querySelectorAll('[role="combobox"]')].map(e => e.getAttribute('aria-label') || '').find(a => a.startsWith('Sélectionnez un article')),
            texte: tp ? empreinte(tp.innerText) : null,
            instagram: [...document.querySelectorAll('[role="combobox"],[role="button"]')].some(e => e.innerText.trim() === 'Utiliser la Page Facebook'),
            page: /\nTildane\n/.test(txt(box)),
            defauts: ([...document.querySelectorAll('[role="button"],button')].map(b => b.innerText.replace(/\s+/g, ' ').trim()).find(x => /^Examiner les paramètres par défaut/.test(x)) || '?'),
            video: '?', attendu: video, multi: window.__tmpMulti, destinations: window.__tmpDest,
          };
          if (bouton) {
            bouton.scrollIntoView({ block: 'center' }); clic(bouton);
            const mi = await attendre(() => [...document.querySelectorAll('[role="menuitem"]')].find(x => x.innerText.trim() === 'Modifier la vidéo'), 6000);
            if (mi) {
              clic(mi);
              const d = await attendre(() => [...document.querySelectorAll('[role="dialog"]')].find(x => /B00\d-\d-[a-z0-9]+\.mp4/.test(x.innerText)), 10000);
              if (d) {
                r.video = d.innerText.match(/B00\d-\d-[a-z0-9]+\.mp4/)[0];
                const ann = [...d.querySelectorAll('[role="button"],button')].filter(b => b.innerText.trim() === 'Annuler').pop();
                if (ann) clic(ann);
                await attendre(() => ![...document.querySelectorAll('[role="dialog"]')].some(x => /B00\d-\d-[a-z0-9]+\.mp4/.test(x.innerText)), 6000);
              }
            }
          }
          window.__audit.pubs.push(r);
        } catch (e) { window.__audit.erreurs.push(nom + ': ' + e.message); }
      }
      window.__audit.etat = 'fini';
    })();
    return 'lancé';
  });
}
