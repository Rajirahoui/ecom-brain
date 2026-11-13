async (page) => {
  // AIDES TRENDTRACK (API, pas de clics). A charger apres chaque redemarrage du navigateur :
  //   browser_run_code_unsafe avec filename = ce fichier. Idempotent.
  // Ensuite, depuis n'importe quel onglet (l'onglet TT est retrouve par son URL) :
  //   async (page) => JSON.stringify(await page.context().__tt({filtres}, {field:'activeAds',direction:'desc'}, nbPages))
  //   async (page) => JSON.stringify(await page.context().__ttProd({filtres produits}, {key:'active-ads',direction:'desc'}, nbPages))
  //   page.context().__ttN -> niches d'objets (ids v3) ; __ttNiche(nom) -> filtre de niche ('Baby & Parenting' = nicheSubs)
  // Reference des filtres : TT-v3-filtres-reference.md. Ne JAMAIS afficher les en-tetes des requetes (cookie de session).
  const ctx = page.context();
  const N = {"Arts & Hobbies": ["25", "742", "27", "28", "29", "30", "36", "37", "38", "39", "40", "41", "42", "43", "44", "46", "47", "48", "75", "76", "77", "78", "79", "80", "81", "82", "83", "84", "85", "86", "87", "88", "90", "91", "92", "93", "94", "95", "96", "97", "98", "99", "100", "107", "108", "109", "110", "111", "112", "113", "122", "123", "124", "125", "127", "128", "129", "130", "743", "745", "746", "747", "748", "749", "751", "759", "760"], "Automotive": ["132", "133", "134", "135", "136", "137", "138", "139", "140", "141", "142", "144", "145", "146", "147", "148", "149", "151", "152", "153", "154", "155", "156", "157", "158", "159", "160", "161", "162", "163", "164", "165", "166", "167", "168", "169", "170", "171", "172", "173", "174", "175", "176", "177", "178", "179", "180", "181", "182", "183", "185", "186", "187", "188", "189", "190", "191", "192", "193", "194", "195", "196", "197", "198", "199", "200", "201", "202", "203", "204", "205", "206", "207", "208", "209", "210", "211", "212", "213", "215", "216", "217", "218", "219", "221", "222", "223", "225", "226", "227", "229", "230", "231", "232", "233", "235", "236", "237", "238"], "Electronics & Tech": ["397", "398", "399", "400", "401", "402", "403", "404", "405", "406", "408", "409", "410", "411", "413", "414", "415", "416", "417", "418", "419", "420", "421", "422", "423", "425", "426", "427", "428", "429", "430", "431", "432", "434", "435", "436", "437", "438", "439", "441", "442", "443", "444", "445", "447", "449", "450", "451", "452", "454", "455", "456", "457", "458", "459", "460", "461", "462", "463", "464", "465", "466", "468"], "Toys & Games": ["587", "1226", "588", "589", "590", "591", "593", "594", "596", "597", "598", "599", "600", "601", "602", "603", "604", "605", "606", "607", "609", "610", "611", "612", "613", "614", "615", "616", "617", "618", "619", "620", "621", "622", "624", "625", "627", "629", "630", "631", "632", "633", "635", "636", "637", "1227", "1228", "1229", "1230", "1231", "1233", "1234", "1235", "1236"], "Gifts & Events": ["638", "639", "640", "641", "642", "644", "763", "764", "765", "767"], "Sports & Outdoors": ["753", "754", "755", "756", "758", "1158", "1159", "1160", "1161", "1162", "1164", "1165", "1166", "1167", "762", "1152", "1153", "1154", "1156", "769", "770", "771", "773", "1216", "1218", "1219", "1141", "1142", "1143", "1145", "1146", "1147", "1148", "1149", "1151", "1168", "1169", "1171", "1172", "1173", "1177", "1178", "1179", "1180", "1181", "1182", "1183", "1184", "1185", "1186", "1187", "1188", "1189", "1191", "1192", "1193", "1194", "1195", "1196", "1197", "1198", "1199", "1200", "1201", "1202", "1203", "1204", "1205", "1206", "1207", "1208", "1209", "1210", "1211", "1213", "1214", "1215", "1220", "1221", "1223"], "Home & Garden": ["774", "775", "776", "777", "779", "780", "782", "783", "784", "785", "786", "787", "789", "790", "792", "793", "794", "795", "796", "797", "798", "799", "800", "802", "803", "804", "805", "806", "807", "808", "809", "811", "812", "813", "814", "816", "817", "819", "820", "821", "822", "824", "825", "826", "828", "829", "831", "833", "834", "835", "836", "837", "839", "840", "842"], "Pet Supplies": ["1031", "1032", "1033", "1035", "1036", "1038", "1039", "1040", "1041", "1042", "1043", "1044", "1046", "1047"], "Travel & Luggage": ["1237", "1238", "1240", "1241", "1242", "1245", "1246", "1247", "1248", "1249", "1250", "1251", "1252", "1253", "1254", "1256", "1257", "1258", "1259", "1260", "1262", "1263", "1264", "1265", "1266", "1267", "1268", "1269", "1270", "1271", "1272", "1274", "1275", "1277", "1278", "1279", "1280", "1281", "1282", "1284", "1285", "1286"]};
  ctx.__ttN = N;
  ctx.__ttNiche = (nom) => nom === 'Baby & Parenting' ? { nicheSubs: ['baby-parenting'] } : (nom ? { niches: N[nom] } : {});
  const ttPage = async () => {
    let p = ctx.pages().find(x => x.url().includes('app.trendtrack.io'));
    if (!p) { p = await ctx.newPage(); await p.goto('https://app.trendtrack.io/fr/w-hamais-workspace-q1g5X66/explorer?tab=shops', { waitUntil: 'domcontentloaded', timeout: 60000 }); await p.waitForTimeout(4000); }
    return p;
  };
  const post = async (path, body) => (await ttPage()).evaluate(async ({ path, body }) => {
    const ac = new AbortController(); setTimeout(() => ac.abort(), 25000);
    const r = await fetch(path, { method: 'POST', signal: ac.signal, headers: { 'content-type': 'application/json', 'x-trendtrack-workspace-slug': 'w-hamais-workspace-q1g5X66' }, body: JSON.stringify(body) });
    return r.json();
  }, { path, body });
  const ligne = (x) => {
    const s = x.metaAdsSeries || []; const w = s.find(k => (k.value || 0) >= 3);
    const b = (x.bestSellingProducts || [])[0] || {};
    return { d: x.domain, a: x.activeAds, tot: x.totalAds, p: x.productsCount, cr: (x.createdAt || '').slice(0, 10), w1: w ? w.date : null,
      v: x.monthlyVisits, cur: x.defaultCurrency, cc: x.countryCode, lg: x.language, adv: x.advertisersCount, courbe: x.activeAdsCurve,
      t: b.title || '', pr: b.price != null ? b.price : (b.priceUsd != null ? b.priceUsd : null), u: b.url || b.productUrl || null };
  };
  ctx.__tt = async (filters, sort, nbPages) => {
    let cursor = null, rows = [], total = null;
    for (let i = 0; i < (nbPages || 5); i++) {
      const body = { workspaceId: '2e2c00c6-4ff6-4c01-8e59-5c2a0b6c495c', filters, sort: sort || { field: 'activeAds', direction: 'desc' }, limit: 48 };
      if (cursor) body.cursor = cursor;
      const r = await post('/api/v1/explorer/websites/search', body);
      if (!r || !r.items) { rows.push({ err: JSON.stringify(r).slice(0, 200) }); break; }
      total = r.total && r.total.value; rows.push(...r.items.map(ligne));
      cursor = r.pagination && r.pagination.nextCursor;
      if (!cursor || r.items.length < 48) break;
      await new Promise(z => setTimeout(z, 60000 + Math.random() * 15000));
    }
    return { total, n: rows.length, rows };
  };
  ctx.__ttProd = async (filters, sort, nbPages) => {
    let cursor = null, rows = [], total = null;
    for (let i = 0; i < (nbPages || 5); i++) {
      const body = { workspaceId: '2e2c00c6-4ff6-4c01-8e59-5c2a0b6c495c', filters, sort: sort || { key: 'active-ads', direction: 'desc' }, limit: 48 };
      if (cursor) body.cursor = cursor;
      const r = await post('/api/v1/explorer/products/search', body);
      if (!r || !r.items) { rows.push({ err: JSON.stringify(r).slice(0, 200) }); break; }
      total = r.total && r.total.value;
      for (const x of r.items) { const s = x.shop || {}; const w = (x.weeks || []).find(k => (k.activeAds || 0) >= 3);
        rows.push({ d: s.domain, t: (x.title || '').slice(0, 90), pr: x.priceUsd, pub: (x.publishedAt || '').slice(0, 10), w1: w ? w.from : null, a: x.activeAds, tot: x.totalAds, pc: s.productsCount, cr: s.createdAt, u: x.url }); }
      cursor = r.pagination && r.pagination.nextCursor;
      if (!cursor || !r.pagination.hasMore) break;
      await new Promise(z => setTimeout(z, 60000 + Math.random() * 15000));
    }
    return { total, n: rows.length, rows };
  };
  const p = await ttPage();
  return 'aides TT pretes (' + Object.keys(N).length + ' niches d objets + bebe) ; onglet TT : ' + p.url().slice(0, 60);
}