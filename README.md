# plugins.trusterity.app

Landing pages for the free Scam-Free Claude plugins by Trusterity.

- `site/` is served as-is at https://plugins.trusterity.app by the Cloudflare Worker `plugins-landing` (reads this repo's `main` branch, cached ~2 min).
- `build.py` regenerates `site/` (run `python3 build.py`).
- `/go/finance/` and `/go/family/` count a click in Cloudflare Web Analytics, then open the plugin in the Claude directory.
