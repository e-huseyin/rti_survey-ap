#!/usr/bin/env bash
# Walk through the checklist for cutting a release: semantic version tag, changelog
# reminder, and the manual Zenodo archival steps.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

VERSION="${1:-}"
if [ -z "$VERSION" ]; then
    echo "Usage: $0 vMAJOR.MINOR.PATCH" >&2
    echo "Example: $0 v1.0.0" >&2
    exit 1
fi

if ! [[ "$VERSION" =~ ^v[0-9]+\.[0-9]+\.[0-9]+(-[A-Za-z0-9.]+)?$ ]]; then
    echo "Error: '$VERSION' is not a valid Semantic Versioning tag (expected vMAJOR.MINOR.PATCH)." >&2
    exit 1
fi

echo "== Pre-release checklist =="
"$ROOT/scripts/validate.sh" || {
    echo "validate.sh reported mandatory failures — fix them before releasing." >&2
    exit 1
}

if ! grep -q "$VERSION" CHANGELOG.md 2>/dev/null; then
    echo
    echo "WARNING: $VERSION not found in CHANGELOG.md."
    echo "Add a '## [$VERSION] - $(date +%Y-%m-%d)' entry before tagging."
    read -r -p "Continue anyway? [y/N] " cont
    [ "${cont:-N}" = "y" ] || exit 1
fi

echo
echo "Tagging release $VERSION..."
git tag -a "$VERSION" -m "Release $VERSION"
echo "Tag created locally. Push it with:"
echo "  git push origin $VERSION"

cat <<EOF

== After pushing the tag ==
1. Create a release in Codeberg from the '$VERSION' tag.
2. Download the release archive (.zip / .tar.gz).
3. Upload it as a new (or new version of an existing) software record on Zenodo,
   and complete the Zenodo metadata fields.
4. Copy the minted DOI into:
     - component.md   (doi, release-link)
     - README.md      (citation/badge section)
     - CITATION.cff   (doi, version, date-released)
     - codemeta.json   (identifier, version, datePublished)
5. Update the INFINITY Ecosystem website by pushing the updated component.md
   (if this component is part of that ecosystem).
6. Submit the updated Digital Heritage Ethics Declaration to the Technical Board
   (docs/ethics/digital-heritage-ethics-declaration.md).
EOF
