# Maillage du blog vers l'accueil et les collections — plan

> Exécuté dans la session même (GO de Raji le 2026-11-02).

**But :** que les liens du blog soutiennent la page qui doit se classer sur chaque mot-clé.

**Architecture :** un script `maillage_blog.py` (fonctions pures sur le HTML de l'article, plus une commande `--dry-run` / `--appliquer`), testé par `test_maillage.py`. Lecture et écriture des articles par l'Admin API (`admin.py`, mutation `articleUpdate`).

## Contraintes

- Seul le lien (`href`) change. Le texte, le `title`, le style et le reste de l'article restent identiques.
- Maximum 3 liens cliquables par article (recette du blog, §3).
- Jamais de lien dans un titre (`h1`-`h3`), dans un lien existant ou dans un `<script>`.
- Date de publication inchangée.
- Sauvegarde de tous les corps d'article avant écriture : `sauvegardes-2026-11-02/articles-avant.json`.

## Tâche 1 : repointer le mot-clé principal

`repointer(body: str) -> tuple[str, int, int]` renvoie (nouveau corps, liens envoyés vers l'accueil, liens corrigés).
- Un lien vers `/collections/tous-nos-sacs` ou `/collections/sac-de-transport-pour-chat` dont le texte est exactement « sac de transport pour chat » (casse ignorée) → `href="/"`.
- Les autres liens vers `/collections/sac-de-transport-pour-chat` (adresse redirigée) → `/collections/tous-nos-sacs`.
- Tests : ancre exacte → `/` ; « tous nos sacs de transport pour chat » → ne bouge pas ; ancienne adresse avec un autre texte → `tous-nos-sacs` ; URL absolue `https://le-sac-chat.com/...` traitée comme la relative.

## Tâche 2 : lien vers la collection de la grappe

`grappe(handle: str, title: str) -> str | None` : 2 chats > chaton > 10 kg > 7 kg > XXL (grand chat, maine coon, xxl) > avion (avion, cabine, aérien, compagnie).
`ajouter_lien(body: str, collection: str, expressions: list[str]) -> tuple[str, str]` renvoie (nouveau corps, action) :
- déjà un lien vers cette collection → `deja` ;
- 3 liens ou plus : retirer d'abord un lien vers `tous-nos-sacs` dont le texte n'est pas le mot principal (le texte reste, sans lien) ; s'il n'y en a pas → `plein` ;
- envelopper la première expression trouvée dans un `<p>` ou un `<li>`, hors lien existant → `ajoute` ; aucune expression → `introuvable`.
- Style du lien : le même que les liens existants de l'article (couleur `#F7888A`, gras, souligné).
- Tests : ajout simple ; `deja` ; 3 liens avec un lien `tous-nos-sacs` générique → retiré puis ajout ; 3 liens sans lien retirable → `plein` ; expression seulement dans un `h2` → `introuvable`.

## Tâche 3 : passage à blanc, puis écriture

- `--dry-run` : rapport par article (avant et après, action), totaux.
- `--appliquer` : sauvegarde, puis `articleUpdate` article par article.
- Vérification : relire les corps par l'API et recompter les liens (attendu : 0 lien avec le texte exact « sac de transport pour chat » vers `tous-nos-sacs`, 0 lien vers l'adresse redirigée) ; ouvrir 2 articles en ligne.

## Points de vigilance

1. Les ancres avec des balises internes (`<strong>`) : comparer le texte sans balises.
2. Les liens à guillemets simples ou avec des attributs dans un autre ordre.
3. Une expression coupée par une balise (`<strong>sac</strong> de transport`) : ne pas la prendre.
4. Un article sans aucun `<p>` (liste seulement) : chercher aussi dans les `<li>`.
5. Les articles non publiés (fusionnés) ne sont pas touchés.
