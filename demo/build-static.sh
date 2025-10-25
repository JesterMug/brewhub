#!/usr/bin/env bash
# Render the running BrewHub app into a static site for GitHub Pages.
# Usage: DEMO_PASS=... demo/build-static.sh http://localhost:8765 _site
# Logs in as the demo superuser so admin pages are captured without a login wall.
set -euo pipefail

BASE="${1:?base url}"
OUT="${2:?output dir}"
JAR="$(mktemp)"
HERE="$(cd "$(dirname "$0")" && pwd)"

# --- log in (CSRF cookie + token, then form post)
TOKEN="$(curl -fsS -c "$JAR" "$BASE/auth/login" | grep -o 'name="_csrfToken"[^>]*value="[^"]*"' | head -1 | sed 's/.*value="//;s/"$//')"
CODE="$(curl -sS -b "$JAR" -c "$JAR" -o /dev/null -w '%{http_code} %{redirect_url}' \
  --data-urlencode "_csrfToken=$TOKEN" \
  --data-urlencode "email=owner@brewhub.example" \
  --data-urlencode "password=$DEMO_PASS" \
  "$BASE/auth/login")"
echo "login: $CODE"
case "$CODE" in *dashboard*) ;; *) echo "login failed" >&2; exit 1 ;; esac
# curl marks HttpOnly cookies with a prefix that wget would read as a comment
sed -i.bak 's/^#HttpOnly_//' "$JAR"

# --- crawl
rm -rf "$OUT"
set +e
wget --recursive --level=inf --page-requisites --adjust-extension --convert-links \
  --restrict-file-names=windows --no-host-directories -e robots=off --no-verbose \
  --load-cookies "$JAR" --directory-prefix "$OUT" \
  --reject-regex '(logout|/delete|/feature/|/mark/|add-to-cart|remove-from-cart|update-cart-quantity|checkout|/success|/cancel|sort=|direction=|/report|/stripe|/webhooks|debug-kit|/orders/edit|/addresses/edit)' \
  "$BASE/" \
  "$BASE/shop" "$BASE/shop?type=coffee" "$BASE/shop?type=merch" "$BASE/shop/cart" \
  "$BASE/dashboard" "$BASE/products" "$BASE/orders" "$BASE/orders/admin-preorders" \
  "$BASE/users" "$BASE/forms" "$BASE/forms/add" "$BASE/inventory-transactions" \
  "$BASE/content-blocks/content-blocks" "$BASE/profile"
STATUS=$?
set -e
# wget exits 8 when some links 404; that is fine for a snapshot
if [ "$STATUS" -ne 0 ] && [ "$STATUS" -ne 8 ]; then echo "wget failed ($STATUS)" >&2; exit "$STATUS"; fi

python3 "$HERE/postprocess.py" "$OUT" "$BASE"
touch "$OUT/.nojekyll"
echo "pages: $(find "$OUT" -name '*.html' | wc -l)"
