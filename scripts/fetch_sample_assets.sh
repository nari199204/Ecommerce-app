#!/usr/bin/env bash
set -euo pipefail
ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
ASSET_DIR="$ROOT_DIR/web-frontend/public/images"
mkdir -p "$ASSET_DIR"

declare -A images=(
  [espresso-maker]="https://images.unsplash.com/photo-1509475826633-fed577a2c71b?auto=format&fit=crop&w=900&q=80"
  [pour-over-kit]="https://images.unsplash.com/photo-1469474968028-56623f02e42e?auto=format&fit=crop&w=900&q=80"
  [artisan-mug]="https://images.unsplash.com/photo-1447933601403-0c6688de566e?auto=format&fit=crop&w=900&q=80"
)

for name in "${!images[@]}"; do
  url="${images[$name]}"
  out="$ASSET_DIR/${name}.jpg"
  echo "Downloading $name"
  curl -L "$url" -o "$out"
  mogrify -strip "$out" 2>/dev/null || true
  echo "Saved $out"
done

echo "Assets ready under $ASSET_DIR"
