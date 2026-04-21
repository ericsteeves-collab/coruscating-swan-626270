"""Shared partials for Palliser Grid pages."""

LOGO_SVG = '''<svg class="logo-mark" width="182" height="32" viewBox="0 0 410 72" fill="none" aria-label="Palliser Grid">
  <text x="8" y="58" font-family="'Inter Tight', sans-serif" font-weight="800" font-size="58" fill="currentColor" letter-spacing="-1">Pa</text>
  <text x="87" y="58" font-family="'Inter Tight', sans-serif" font-weight="800" font-size="58" fill="#FEB101" letter-spacing="-1" transform="skewX(-12)">lli</text>
  <text x="119" y="58" font-family="'Inter Tight', sans-serif" font-weight="800" font-size="58" fill="currentColor" letter-spacing="-1">ser Grid</text>
</svg>'''

FAVICON_SVG = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">
  <rect width="32" height="32" rx="3" fill="#1A1A1C"/>
  <path d="M7 7 V25" stroke="#FEB101" stroke-width="2.6" stroke-linecap="square"/>
  <path d="M7 7 H13 C15.6 7 17 8.6 17 11 C17 13.4 15.6 15 13 15 H7" stroke="#FEB101" stroke-width="2.6"/>
  <line x1="17" y1="16" x2="26" y2="16" stroke="#FEB101" stroke-width="1" stroke-dasharray="1 1.4"/>
  <path d="M25 11 C25 9 23.5 8.5 21.5 8.5 C18.5 8.5 18 11 18 16 C18 21 18.5 23.5 21.5 23.5 C23.5 23.5 25 22 25 20 V17 H21" stroke="#F5F5F7" stroke-width="2.2"/>
</svg>'''


def nav_html(active: str) -> str:
    links = [
        ("opportunity", "Opportunity", "opportunity.html"),
        ("site", "Site", "site.html"),
        ("phases", "Phases", "phases.html"),
        ("technology", "Technology", "technology.html"),
        ("community", "Community", "community.html"),
        ("founder", "Founder", "founder.html"),
        ("invest", "Invest", "invest.html"),
    ]
    link_html = "\n".join(
        f'        <li><a href="{href}"{" class=\"active\"" if key == active else ""}>{label}</a></li>'
        for key, label, href in links
    )
    drawer_links = "\n".join(
        f'      <li><a href="{href}"{" class=\"active\"" if key == active else ""}>{label}</a></li>'
        for key, label, href in links + [("contact", "Contact", "contact.html")]
    )
    return f'''<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header" role="banner">
  <nav class="nav" aria-label="Primary">
    <a href="index.html" class="nav-brand" aria-label="Palliser Grid home">
      {LOGO_SVG}
    </a>
    <ul class="nav-links" role="list">
{link_html}
    </ul>
    <a href="contact.html" class="btn btn-primary btn-sm nav-cta">Contact<span aria-hidden="true">→</span></a>
    <button class="nav-hamburger" aria-label="Open menu" aria-expanded="false" aria-controls="nav-drawer"><span></span></button>
  </nav>
</header>
<aside class="nav-drawer" id="nav-drawer">
  <ul role="list">
{drawer_links}
  </ul>
  <a href="contact.html" class="btn btn-primary">Contact <span aria-hidden="true">→</span></a>
</aside>'''


FOOTER_HTML = '''<footer class="site-footer footer" role="contentinfo">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-brand">
        <svg width="240" height="42" viewBox="0 0 410 72" fill="none" aria-hidden="true">
  <text x="8" y="58" font-family="'Inter Tight', sans-serif" font-weight="800" font-size="58" fill="#F5F4F0" letter-spacing="-1">Pa</text>
  <text x="87" y="58" font-family="'Inter Tight', sans-serif" font-weight="800" font-size="58" fill="#FEB101" letter-spacing="-1" transform="skewX(-12)">lli</text>
  <text x="119" y="58" font-family="'Inter Tight', sans-serif" font-weight="800" font-size="58" fill="#F5F4F0" letter-spacing="-1">ser Grid</text>
</svg>
        <span class="wordmark">Palliser Grid</span>
        <p>Carbon-free AI compute, owned by Alberta farmers. Vulcan County, Alberta, Canada.</p>
      </div>
      <div>
        <h4>Project</h4>
        <ul>
          <li><a href="opportunity.html">Opportunity</a></li>
          <li><a href="site.html">Site &amp; Infrastructure</a></li>
          <li><a href="phases.html">Phased Build</a></li>
          <li><a href="technology.html">Technology</a></li>
        </ul>
      </div>
      <div>
        <h4>Company</h4>
        <ul>
          <li><a href="founder.html">Founder</a></li>
          <li><a href="community.html">Community</a></li>
        </ul>
      </div>
      <div>
        <h4>Investors</h4>
        <ul>
          <li><a href="invest.html">Round 1 Seed</a></li>
          <li><a href="contact.html">Contact IR</a></li>
        </ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li><span>hello@pallisergrid.com</span></li>
          <li><span>Vulcan County, AB</span></li>
          <li><span>~2h south of Calgary</span></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span id="year">2026</span> Palliser Grid Inc. · Vulcan County, Alberta, Canada</span>
      <span>Built on prairie. Powered by farmers.</span>
    </div>
    <p class="footer-fineprint">This website is for informational purposes only and does not constitute an offer to sell or a solicitation of an offer to buy any securities. Forward-looking statements reflect current expectations and are subject to change. Palliser Grid Inc., Vulcan County, Alberta.</p>
  </div>
</footer>
<script src="assets/js/main.js" defer></script>
</body>
</html>'''


def head(title: str, description: str = "Palliser Grid — Carbon-free AI compute powered by Alberta farmers.") -> str:
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Palliser Grid</title>
<meta name="description" content="{description}">
<meta property="og:title" content="{title} · Palliser Grid">
<meta property="og:description" content="{description}">
<meta property="og:type" content="website">
<link rel="icon" type="image/svg+xml" href="assets/img/favicon.svg">
<link rel="preconnect" href="https://rsms.me/">
<link rel="preconnect" href="https://fonts.googleapis.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Inter+Tight:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="assets/css/styles.css">
</head>
<body>'''
