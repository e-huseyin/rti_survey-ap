#!/usr/bin/env bash
# Fill in any remaining {{PLACEHOLDER}} tokens scattered across this repository with
# project-specific values. Most fields were already filled in when this repository was
# brought in line with infinity-template; re-run this if you need to change them (e.g.
# when a work package/pilot is assigned, or a deputy Champion is named).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

ask() {
    local prompt="$1" default="${2:-}" var
    if [ -n "$default" ]; then
        read -r -p "$prompt [$default]: " var
        echo "${var:-$default}"
    else
        read -r -p "$prompt: " var
        echo "$var"
    fi
}

echo "== rupe-magna-rti-ontology bootstrap =="
echo "Leave a field blank and edit the file later if you're not ready to answer."
echo

WORK_PACKAGE=$(ask "Work package (e.g. WP4)")
PILOT=$(ask "Pilot name")
DEPUTY_NAME=$(ask "Deputy Champion full name (optional)")
DEPUTY_ORG=$(ask "Deputy Champion organisation (optional)")
DEPUTY_EMAIL=$(ask "Deputy Champion email (optional)")

echo
echo "Applying values..."

replace() {
    local key="$1" value="$2"
    [ -z "$value" ] && return 0
    local escaped
    escaped=$(printf '%s' "$value" | sed -e 's/[\/&]/\\&/g')
    # scripts/ is excluded: validate.sh and this script reference {{KEY}}
    # tokens literally in their own logic/messages, not as unfilled fields.
    grep -rlZ --exclude-dir=.git --exclude-dir=scripts "{{${key}}}" . 2>/dev/null | while IFS= read -r -d '' f; do
        sed -i "s/{{${key}}}/${escaped}/g" "$f"
    done
}

replace "WORK_PACKAGE" "$WORK_PACKAGE"
replace "PILOT" "$PILOT"
replace "DEPUTY_NAME" "$DEPUTY_NAME"
replace "DEPUTY_ORG" "$DEPUTY_ORG"
replace "DEPUTY_EMAIL" "$DEPUTY_EMAIL"

echo
echo "Done. Remaining placeholders (fill in manually, or leave until they apply):"
grep -rlo --exclude-dir=.git --exclude-dir=scripts '{{[A-Z_]*}}' . 2>/dev/null | sort -u || echo "  (none left)"
echo
echo "Next steps:"
echo "  1. Review README.md, MAINTAINERS.md, component.md, codemeta.json, CITATION.cff, AI_USAGE.md/ai.txt"
echo "  2. Fill in docs/ethics/digital-heritage-ethics-declaration.md before the first release"
echo "  3. Run ./scripts/validate.sh"
