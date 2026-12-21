"""Static check for both language trees: files, links, fragments and metadata."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

root=Path(__file__).resolve().parents[1]/"docs"
documents=list(root.glob("*.html"))+list((root/"de").glob("*.html"))
assert len(documents)==8, documents

class Page(HTMLParser):
    def __init__(self,file):
        super().__init__()
        self.file=file
        self.ids=Counter()
        self.routes=[]
        self.h1=0
        self.lang=None
        self.alt=set()
        self.cta_primary=0
        self.feed(file.read_text())
    def handle_starttag(self,tag,raw):
        assert tag not in ("script","iframe","form"), self.file
        a=dict(raw)
        if "id" in a: self.ids[a["id"]]+=1
        if tag=="h1": self.h1+=1
        if tag=="html": self.lang=a.get("lang")
        if tag=="img": assert "alt" in a, (self.file,a)
        if tag=="link" and a.get("rel")=="alternate": self.alt.add(a.get("hreflang"))
        if tag=="a" and "button" in a.get("class","").split(): self.cta_primary+=1
        for key in ("href","src"):
            if key in a: self.routes.append(a[key])

pages={p:Page(p) for p in documents}
checks=0
for file,p in pages.items():
    expected="de" if file.parent.name=="de" else "en"
    assert p.h1==1 and p.lang==expected and p.alt=={"de","en","x-default"}, file
    assert all(v==1 for v in p.ids.values()), (file,p.ids)
    assert p.cta_primary <= 1, file
    for route in p.routes:
        u=urlsplit(route)
        if u.scheme or u.netloc: continue
        target=(file.parent/unquote(u.path)).resolve() if u.path else file
        if target.is_dir(): target=target/"index.html"
        assert target.is_relative_to(root) and target.is_file(), (file,route,target)
        if u.fragment: assert target in pages and unquote(u.fragment) in pages[target].ids, (file,route)
        checks+=1
print(f"{len(pages)} pages, {checks} relative URLs and anchors verified")
