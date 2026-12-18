"""Check local Markdown link targets and report external link failures."""
import re
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urlsplit
from urllib.request import Request, urlopen

root = Path(__file__).resolve().parents[1]
errors = []
external = set()
for path in root.rglob("*.md"):
    for target in re.findall(r"\]\(([^\s)]+)\)", path.read_text(encoding="utf-8")):
        url = urlsplit(target)
        if url.scheme in ("http", "https"):
            external.add(target)
        elif not url.scheme and url.path:
            if not (path.parent / unquote(url.path)).exists():
                errors.append(f"{path.relative_to(root)}: missing {target}")

# External services may block automated requests or be temporarily unavailable.
# Report these separately so they do not mask deterministic local failures.
for target in sorted(external):
    try:
        with urlopen(Request(target, headers={"User-Agent": "PortfolioLinkCheck/1.0"}), timeout=15):
            pass
    except (HTTPError, URLError, TimeoutError) as exc:
        print(f"External link warning: {target}: {exc}")

for error in errors:
    print(error, file=sys.stderr)
sys.exit(bool(errors))
