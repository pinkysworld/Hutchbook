"""Generate the static, bilingual public site. Python 3 standard library only."""
from html import escape as e
from pathlib import Path
from product_copy import COPY

ROOT = Path(__file__).resolve().parents[1] / "docs"
BASE = "https://minh.systems/Hutchbook/"
LEGAL = "https://minh.systems/MinhNguyenStudios/impressum.html"
EMAIL = "support@minh.systems"
HOST = "https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement"

def link(url, label, cls="", extra=""):
    return f'<a href="{e(url)}" class="{e(cls)}"{extra}>{e(label)}</a>'

def page(lang, slug, title, lead, body):
    t = COPY[lang]
    prefix = "../" if lang == "de" else "./"
    other = "../" if lang == "de" else "de/"
    local = "./" if slug == "index" else f"{slug}.html"
    route = "" if slug == "index" else local
    p_de = "de/" + route
    canonical = BASE + (p_de if lang == "de" else route)
    other_lang = "en" if lang == "de" else "de"
    nav = ("./#features", "tutorial.html", "support.html")
    menu = "".join(link(url, label, extra=' aria-current="page"' if url == local else "") for url, label in zip(nav, t["nav"]))
    foot = "".join(link(url, text, extra=' aria-current="page"' if url == local else "") for url, text in
        (("support.html", t["nav"][2]), ("privacy.html", t["privacy"]), (LEGAL, t["legal"])))
    return f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{e(lead)}">
  <meta name="theme-color" content="#f6f3eb">
  <title>{e(title)}</title>
  <link rel="canonical" href="{canonical}">
  <link rel="alternate" hreflang="en" href="{BASE + route}">
  <link rel="alternate" hreflang="de" href="{BASE + p_de}">
  <link rel="alternate" hreflang="x-default" href="{BASE + route}">
  <link rel="icon" href="{prefix}assets/mark.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{prefix}assets/site.css">
</head>
<body>
  {link("#main", t["skip"], "skip")}
  <header class="top wrap">
    <a class="wordmark" href="./"><img src="{prefix}assets/mark.svg" width="48" height="42" alt="">Hutchbook</a>
    <nav aria-label="{'Hauptnavigation' if lang == 'de' else 'Main navigation'}">{menu}</nav>
    {link(other + route, t["alt_lang"], "locale", f' hreflang="{other_lang}" lang="{other_lang}"')}
  </header>
  <main id="main" tabindex="-1">{body}</main>
  <footer class="wrap footer">
    <div><p class="footer-name">Hutchbook</p><p>© Minh Nguyen Studios</p></div>
    <nav aria-label="{'Recht und Hilfe' if lang == 'de' else 'Legal and support'}">{foot}</nav>
  </footer>
</body>
</html>
'''

def home(lang):
    t = COPY[lang]
    prefix = "../" if lang == "de" else "./"
    sheet = prefix + f"assets/pedigree-{lang}.png"
    title = "Ahnentafel" if lang == "de" else "Pedigree"
    dims = 'width="1311" height="720"' if lang == "de" else 'width="1228" height="750"'
    rows = "".join(f'<li><h3>{e(name)}</h3><p>{e(text)}</p></li>' for name,text in t["features"])
    return page(lang, "index", t["home_title"], t["desc"], f'''
    <section class="wrap hero" aria-labelledby="headline">
      <div>
        <h1 id="headline">{e(t["headline"])}</h1>
        <p class="lead">{e(t["intro"])}</p>
        <div class="actions">{link("tutorial.html",t["cta"],"button")} {link("#features",t["link"],"under")}</div>
        <p class="availability">{e(t["availability"])}</p>
      </div>
      <figure>
        <div class="paper">
          <span class="sheet-tag">{e(t["fig_tag"])}</span>
          <div class="sheet"><p class="sheet-title">{title}</p>
          <a href="{sheet}"><img src="{sheet}" {dims} alt="{e(t["fig_alt"])}" fetchpriority="high"></a></div>
        </div>
        <figcaption>{e(t["fig"])}</figcaption>
      </figure>
    </section>
    <section class="wrap features" id="features" aria-labelledby="features-title">
       <h2 id="features-title">{e(t["features_title"])}</h2><ul>{rows}</ul>
    </section>
    <section class="band" aria-labelledby="privacy-title"><div class="wrap band-inner">
      <h2 id="privacy-title">{e(t["privacy_title"])}</h2>
      <div><p>{e(t["privacy_text"])}</p>{link("privacy.html",t["privacy"],"under")}</div>
    </div></section>
    <section class="wrap after"><p>{e(t["trial"])}</p><p>{e(t["brand_note"])}</p></section>
    ''')

def tutorial(lang):
    t = COPY[lang]
    steps = "".join(f'<section id="step-{i}" class="step"><h2><span class="step-num" aria-hidden="true">{i:02}.</span> {e(h)}</h2><p>{e(p)}</p></section>'
                    for i,(h,p) in enumerate(t["steps"],1))
    toc = "".join(f'<li>{link(f"#step-{i}", h)}</li>' for i,(h,_) in enumerate(t["steps"],1))
    toc_label = "In dieser Anleitung" if lang == "de" else "In this guide"
    prefix = "../" if lang == "de" else "./"
    alt = "Tierübersicht und Gewichtskurve von Clover II in Hutchbook." if lang=="de" else "Clover II’s animal record and weight chart in Hutchbook."
    caption = "Hutchbook unter Windows mit einem Demo-Zuchtbuch." if lang=="de" else "Hutchbook on Windows with a sample herd book (German interface shown)."
    shot = f'<figure class="walkthrough-shot"><a href="{prefix}assets/hutchbook-windows-de.jpg"><img src="{prefix}assets/hutchbook-windows-de.jpg" width="1600" height="1042" alt="{alt}"></a><figcaption>{caption}</figcaption></figure>'
    return page(lang,"tutorial",t["tutorial_title"]+" | Hutchbook",t["tutorial_intro"],f'''
      <article class="wrap doc tutorial">
        <header class="doc-heading"><h1>{e(t["tutorial_title"])}</h1><p class="lead">{e(t["tutorial_intro"])}</p></header>
        <div class="guide">
          <nav aria-label="{toc_label}" class="toc"><p>{toc_label}</p><ol>{toc}</ol></nav>
          <div class="guide-copy">{shot}{steps}<aside class="callout"><h2>{e(t["note_title"])}</h2><p>{e(t["note"])}</p></aside></div>
        </div>
      </article>
    ''')

def support(lang):
    t = COPY[lang]
    faq = "".join(f'<details><summary>{e(h)}</summary><p>{e(p)}</p></details>' for h,p in t["faq"])
    return page(lang,"support",t["support_title"]+" | Hutchbook",t["support_intro"],f'''
      <article class="wrap doc narrow">
        <h1>{e(t["support_title"])}</h1><p class="lead">{e(t["support_intro"])}</p>
        {link("tutorial.html", t["cta"], "button")}
        <div class="faq">{faq}</div>
        <section class="callout"><h2>{e(t["email_title"])}</h2><p>{e(t["email_text"])}</p>
          {link("mailto:"+EMAIL, EMAIL, "under")}
        </section>
      </article>
    ''')

def privacy(lang):
    t=COPY[lang]
    clauses = []
    for i,(h,p) in enumerate(t["policy"]):
        href = {2: link(HOST,t["host_link"],"under"), 3: link("mailto:"+EMAIL,t["contact_link"],"under"),
                4: link(LEGAL,t["legal"],"under")}.get(i, "")
        clauses.append(f'<section class="step"><h2>{e(h)}</h2><p>{e(p)}</p>{href}</section>')
    return page(lang,"privacy",t["policy_title"]+" | Hutchbook",t["policy"][0][1],f'''
      <article class="wrap doc narrow"><h1>{e(t["policy_title"])}</h1>{''.join(clauses)}</article>
    ''')

if __name__ == "__main__":
    for lang in COPY:
        dest=ROOT/("de" if lang=="de" else "")
        dest.mkdir(parents=True,exist_ok=True)
        for slug,renderer in [("index",home),("tutorial",tutorial),("support",support),("privacy",privacy)]:
            (dest/f"{slug}.html").write_text(renderer(lang), encoding="utf-8")
    (ROOT/".nojekyll").touch()
