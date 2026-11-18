# Cortex, connexions côté serveur et Shopify : design court

Date : 2026-11-17. Demande de Raji, avant de partir et en me laissant la main :
- « toutes les données affichées récupérées par les API et les MCP de tout ce qu'on connecte dans Réglages, ou par l'assistant ; aucune donnée froide ou brute dans le code » ;
- clés côté serveur, chiffrées, dans Supabase et Netlify (« je n'ai pas de serveur… Supabase et Netlify, OK ») ;
- publication autorisée quand tout est vert.

## Approches
1. **Retenue : coffre Supabase (Vault) et connecteurs serveur.**
   - Les secrets sont chiffrés au repos dans `vault.secrets`. On ne les lit que par des fonctions SQL réservées à `service_role`.
   - Les connecteurs tournent dans les routes et les composants serveur. Ils servent aussi d'outils à l'Assistant.
2. Écartée : les clés restent sur le PC et le PC pousse les résultats (plan initial de la session Réglages). Les données disparaissent quand le Mac est éteint, et l'Assistant en ligne ne peut rien interroger.
3. Écartée : des variables d'environnement Netlify par service. Raji devrait les poser à la main à chaque connexion, et aucune interface n'est possible.

## Le design
- **Stockage**
  - Table `cortex_connexions` : `id`, `service` (shopify, gsc, ads, meta…), `compte` (domaine ou libellé), `statut` (`ok`, `erreur`, `non_verifie`), `verifie_le`, `detail` (code d'erreur, jamais de secret), `secret_id` (référence au coffre), `cree_le`. RLS active, accès `service_role` seul.
  - Fonctions SQL `security definer`, avec EXECUTE retiré à anon et authenticated : `cortex_secret_poser(nom, valeur)`, `cortex_secret_lire(id)`, `cortex_secret_retirer(id)`.
  - Extension `supabase_vault`.
- **API serveur** `src/lib/integrations/`
  - `connexions.ts` : lister avec l'état réel, enregistrer une clé, tester, retirer.
  - `shopify.ts` : jeton par identifiants client (client_credentials, 24 h, mis en cache jusqu'à expiration), GraphQL Admin.
  - Lecture seule pour l'instant : boutique (nom, forfait, création), produits et compteurs, commandes sur une période (CA, nombre, panier moyen, par jour), meilleures ventes, articles de blog (parus et programmés avec leur date).
  - Erreurs dites telles quelles. Délais bornés. Cache serveur court (quelques minutes), étiqueté et invalidé par « Rafraîchir ».
- **Abonnement Shopify** : l'API ne donne pas la fin de l'offre à 1 €. On affiche la date estimée (`createdAt` + 3 jours d'essai + 3 mois) avec le mot « estimée », et le forfait réel (`plan.displayName`).
- **Correspondance niche et boutique** : par le domaine de la boutique dans la niche (`storeUrl`) ou par le domaine `myshopify`.
- **Assistant** : outils en lecture seule `shopify_boutique`, `shopify_ventes(periode)`, `shopify_produits`, `shopify_articles`. Ils sont branchés sur les mêmes fonctions que les écrans, une seule source.
- **Amorçage** : un script local `scripts/connexion-shopify.mjs <niche>`. Il lit `~/.shopify-<niche>.env` sur le Mac de Raji et dépose identifiant et secret client dans le coffre. Il n'affiche rien et ne laisse aucun fichier. Il est lancé une fois par le contrôleur pour Chateliers (`ecombrain`) et Calinuage.
- **Réglages** reste à l'autre session (prévenue du changement). Ce lot fournit l'API qu'elle branchera. Si elle ne la branche pas, le contrôleur le fera.
- **Écrans** : branchés dans un lot suivant, après la suppression des faux contenus. Sans connexion, la carte « À brancher » reste ; avec connexion, ce sont les vraies données.
