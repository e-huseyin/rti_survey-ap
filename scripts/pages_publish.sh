#!/usr/bin/env bash
# Publish the XDC-AP viewer on Codeberg Pages, next to the docs site that already lives on the
# `pages` branch of the origin remote (https://<user>.codeberg.page/<repo>/).
#
#   python scripts/xdc_ap_viewer.py    # refresh ap-viewer/data.js first
#   bash scripts/pages_publish.sh
#
# Adds one commit to `pages` that replaces its ap-viewer/ folder with this repository's ap-viewer/
# and its index.html with docs/index.html (the landing page that links to the viewer). Everything
# else on the branch (ontology docs, dashboard, wiki) is left as published. Unlike the
# X-DigCheck_template version of this script, nothing is force-pushed: that one rebuilds `pages`
# from ap-viewer/ alone, which here would delete the docs site. The working tree and the index of
# this repository are not touched.
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
remote="$(git -C "$root" remote get-url origin)"
[ -f "$root/ap-viewer/index.html" ] && [ -f "$root/ap-viewer/data.js" ] || { echo "ap-viewer/ is incomplete: run python scripts/xdc_ap_viewer.py" >&2; exit 1; }

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
git clone -q --depth 1 --branch pages "$remote" "$tmp"
rm -rf "$tmp/ap-viewer"
mkdir "$tmp/ap-viewer"
cp -r "$root/ap-viewer/." "$tmp/ap-viewer/"
cp "$root/docs/index.html" "$tmp/index.html"
git -C "$tmp" add -A ap-viewer index.html
if git -C "$tmp" diff --cached --quiet; then
    echo "pages is already up to date"
else
    git -C "$tmp" -c user.name="$(git -C "$root" config user.name)" -c user.email="$(git -C "$root" config user.email)" \
        commit -q -m "XDC-AP viewer, from $(git -C "$root" rev-parse --short HEAD)"
    git -C "$tmp" push -q "$remote" pages
fi
echo "published: $(echo "$remote" | sed -E 's#https://codeberg.org/([^/]+)/([^/.]+)(\.git)?/?$#https://\1.codeberg.page/\2/ap-viewer/#')"
