#!/bin/bash
python3 tools/checknames.py src || exit 1
# Builds index.html (the playable game) from src/. Assets in faces/ and fonts/ are loaded relative to it.
cd "$(dirname "$0")"
{ cat src/head.html; echo '<script>'; echo '(()=>{'; grep -v "^if(typeof module" src/game.js; cat src/ui.js; echo '})();'; echo '</script>'; echo '</body></html>'; } > index.html
echo "built index.html ($(wc -c < index.html) bytes)"
