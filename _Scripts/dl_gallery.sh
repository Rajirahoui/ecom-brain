#!/bin/bash
# dl_gallery.sh — télécharge la galerie d'une page produit dans un dossier.
# Usage: dl_gallery.sh <url_produit> <dossier_sortie>
#
# Stratégie :
#   1. Store Shopify : GET <url_sans_query>.json -> product.images[].src (galerie propre).
#   2. Sinon : parse le HTML (og:image + <img src/srcset>), filtre les images produit.
# Si les deux échouent (site JS-only, anti-bot) : récupérer à la main via Playwright,
# cf recette "Recette carrousel produit (img2img ChatGPT)" (cerveau 03).
set -euo pipefail

URL="${1:?usage: dl_gallery.sh <url_produit> <dossier_sortie>}"
OUT="${2:?usage: dl_gallery.sh <url_produit> <dossier_sortie>}"
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

mkdir -p "$OUT"
BASE="${URL%%\?*}"; BASE="${BASE%/}"

fetch_urls() {
  # Tente Shopify .json, sinon parse HTML. Émet une URL d'image par ligne.
  local json html
  json="$(curl -sfL -A "$UA" -m 30 "${BASE}.json" 2>/dev/null || true)"
  python3 - "$json" "$URL" "$UA" <<'PY'
import json, re, sys, urllib.request, html as h
from urllib.parse import urljoin

raw, page_url, ua = sys.argv[1], sys.argv[2], sys.argv[3]
urls = []

# 1) Shopify product JSON
if raw.strip():
    try:
        p = json.loads(raw).get("product", {})
        urls = [img["src"] for img in p.get("images", []) if img.get("src")]
    except Exception:
        pass

# 2) fallback : parse HTML
if not urls:
    req = urllib.request.Request(page_url, headers={"User-Agent": ua})
    doc = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")
    found = re.findall(r'property="og:image(?::secure_url)?"\s+content="([^"]+)"', doc)
    found += re.findall(r'content="([^"]+)"\s+property="og:image(?::secure_url)?"', doc)
    for m in re.findall(r'<img[^>]+(?:src|data-src)="([^"]+)"', doc):
        found.append(m)
    for srcset in re.findall(r'srcset="([^"]+)"', doc):
        cands = [c.strip().split(" ")[0] for c in srcset.split(",") if c.strip()]
        if cands:
            found.append(cands[-1])  # plus grande variante
    for u in found:
        u = h.unescape(u)
        if u.startswith("//"):
            u = "https:" + u
        elif not u.startswith("http"):
            u = urljoin(page_url, u)
        if re.search(r'\.(jpe?g|png|webp)(\?|$)', u, re.I):
            urls.append(u)

seen, out = set(), []
for u in urls:
    key = re.sub(r'(\?|&)(v|width|height|crop)=[^&]*', '', u)
    if key not in seen:
        seen.add(key)
        out.append(u)
print("\n".join(out))
PY
}

i=0
fetch_urls | while IFS= read -r img; do
  [ -n "$img" ] || continue
  i=$((i+1))
  ext="${img##*.}"; ext="${ext%%\?*}"
  case "$ext" in jpg|jpeg|png|webp) ;; *) ext="jpg" ;; esac
  f="$(printf '%s/%02d.%s' "$OUT" "$i" "$ext")"
  curl -sfL -A "$UA" -m 60 "$img" -o "$f" && echo "✅ $f" || echo "⚠️  échec: $img"
done

n=$(find "$OUT" -type f \( -name '*.jpg' -o -name '*.jpeg' -o -name '*.png' -o -name '*.webp' \) | wc -l | tr -d ' ')
echo "— $n image(s) dans $OUT"
[ "$n" -gt 0 ] || { echo "FAIL: rien téléchargé — passer par Playwright (cf recette carrousel)"; exit 1; }
