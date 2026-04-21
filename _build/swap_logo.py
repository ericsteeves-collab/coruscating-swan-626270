"""Replace township-grid logo with sunrise mark across all 11 pages + footer partial."""
import re
from pathlib import Path

ROOT = Path("/home/user/workspace/palliser-grid")

# ─── Nav logo (30×30, uses currentColor for stroke) ─────────────────────────
NAV_NEW = '''<svg class="logo-mark" width="30" height="30" viewBox="0 0 40 40" fill="none" aria-label="Palliser Grid">
  <!-- Sunrise mark: horizon splits the disc; lower half is amber sun, upper half is open ring -->
  <circle cx="20" cy="20" r="14.5" stroke="currentColor" stroke-width="2" fill="none"/>
  <path d="M 6 20 A 14.5 14.5 0 0 0 34 20 Z" fill="#FEB101"/>
</svg>'''

# ─── Footer logo (40×40, uses #F5F4F0 explicit stroke) ──────────────────────
FOOTER_NEW = '''<svg width="40" height="40" viewBox="0 0 40 40" fill="none" aria-hidden="true">
  <circle cx="20" cy="20" r="14.5" stroke="#F5F4F0" stroke-width="2" fill="none"/>
  <path d="M 6 20 A 14.5 14.5 0 0 0 34 20 Z" fill="#FEB101"/>
</svg>'''

# Regex: match the entire current nav SVG (including inner lines/rects)
NAV_PATTERN = re.compile(
    r'<svg class="logo-mark"[^>]*>.*?</svg>',
    re.DOTALL,
)

# Regex: match the current footer SVG (40x40 with F5F4F0 stroke)
FOOTER_PATTERN = re.compile(
    r'<svg width="40" height="40" viewBox="0 0 40 40" fill="none" aria-hidden="true">.*?</svg>',
    re.DOTALL,
)

html_files = sorted(ROOT.glob("*.html"))
nav_count = 0
footer_count = 0

for f in html_files:
    if f.name.startswith("_"):  # skip _studies.html
        continue
    src = f.read_text()
    new, n1 = NAV_PATTERN.subn(NAV_NEW, src, count=1)
    new, n2 = FOOTER_PATTERN.subn(FOOTER_NEW, new, count=1)
    if n1 or n2:
        f.write_text(new)
        print(f"  {f.name}: nav={n1} footer={n2}")
        nav_count += n1
        footer_count += n2

print(f"\nTotal: {nav_count} nav logos + {footer_count} footer logos replaced across {len(html_files)} files")

# ─── Also update build partial ───────────────────────────────────────────────
partial = ROOT / "_build" / "partials.py"
if partial.exists():
    src = partial.read_text()
    # Update nav SVG in partials
    new = re.sub(
        r'<svg class="logo-mark"[^>]*>.*?</svg>',
        NAV_NEW.replace('\n', '\n  '),  # indent for python string
        src,
        count=1,
        flags=re.DOTALL,
    )
    new = re.sub(
        r'<svg width="40" height="40" viewBox="0 0 40 40" fill="none" aria-hidden="true">.*?</svg>',
        FOOTER_NEW.replace('\n', '\n  '),
        new,
        count=1,
        flags=re.DOTALL,
    )
    partial.write_text(new)
    print("  partials.py updated")
