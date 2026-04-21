"""Replace slash-polygon wordmark with italic amber 'lli' wordmark across all pages.

V3: The 'lli' in Palliser is now rendered as actual italic letters (skewX -12)
    in amber. This reads clearly as 'Palliser Grid' while preserving the
    dynamic amber emphasis. No more abstract slashes.
"""
import re
from pathlib import Path

ROOT = Path("/home/user/workspace/palliser-grid")

# ─── Nav wordmark (178×32) ─────────────────────────────────────────────────
NAV_LOGO = '''<svg class="logo-mark" width="182" height="32" viewBox="0 0 410 72" fill="none" aria-label="Palliser Grid">
  <text x="8" y="58" font-family="'Inter Tight', sans-serif" font-weight="800" font-size="58" fill="currentColor" letter-spacing="-1">Pa</text>
  <text x="87" y="58" font-family="'Inter Tight', sans-serif" font-weight="800" font-size="58" fill="#FEB101" letter-spacing="-1" transform="skewX(-12)">lli</text>
  <text x="119" y="58" font-family="'Inter Tight', sans-serif" font-weight="800" font-size="58" fill="currentColor" letter-spacing="-1">ser Grid</text>
</svg>'''

# ─── Footer wordmark (234×42) ──────────────────────────────────────────────
FOOTER_LOGO = '''<svg width="240" height="42" viewBox="0 0 410 72" fill="none" aria-hidden="true">
  <text x="8" y="58" font-family="'Inter Tight', sans-serif" font-weight="800" font-size="58" fill="#F5F4F0" letter-spacing="-1">Pa</text>
  <text x="87" y="58" font-family="'Inter Tight', sans-serif" font-weight="800" font-size="58" fill="#FEB101" letter-spacing="-1" transform="skewX(-12)">lli</text>
  <text x="119" y="58" font-family="'Inter Tight', sans-serif" font-weight="800" font-size="58" fill="#F5F4F0" letter-spacing="-1">ser Grid</text>
</svg>'''

# ─── Patterns ──────────────────────────────────────────────────────────────
# Nav: match any nav logo-mark SVG regardless of exact width/viewBox
NAV_PATTERN = re.compile(
    r'<svg class="logo-mark"[^>]*>.*?</svg>',
    re.DOTALL,
)

# Footer: match the prior footer SVG (234 or 240 wide)
FOOTER_PATTERN = re.compile(
    r'<svg width="(?:234|240)" height="42" viewBox="0 0 (?:400|410) 72"[^>]*>.*?</svg>',
    re.DOTALL,
)

html_files = sorted(ROOT.glob("*.html"))
nav_count = 0
footer_count = 0

for f in html_files:
    if f.name.startswith("_"):
        continue
    src = f.read_text()
    new, n1 = NAV_PATTERN.subn(NAV_LOGO, src, count=1)
    new, n2 = FOOTER_PATTERN.subn(FOOTER_LOGO, new, count=1)

    if n1 or n2:
        f.write_text(new)
        print(f"  {f.name}: nav={n1} footer={n2}")
        nav_count += n1
        footer_count += n2

print(f"\nTotal: {nav_count} nav + {footer_count} footer replaced")

# Update build partial
partial = ROOT / "_build" / "partials.py"
if partial.exists():
    src = partial.read_text()
    new = NAV_PATTERN.sub(NAV_LOGO, src, count=1)
    new = FOOTER_PATTERN.sub(FOOTER_LOGO, new, count=1)
    partial.write_text(new)
    print("  partials.py updated")
