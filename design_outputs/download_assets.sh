#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
zip -r zainexo-design-assets.zip design_outputs/*.svg design_outputs/PREVIEW.md design_outputs/README.md
printf 'Created: %s\n' "$(pwd)/zainexo-design-assets.zip"
