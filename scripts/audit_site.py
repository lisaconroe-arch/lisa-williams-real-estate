"""Read-only static SEO audit; Python standard library only."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import json, xml.etree.ElementTree as ET
import sys
ROOT=Path(__file__).resolve().parents[1]
BASE="https://texasprobatedivorce.com"
class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.canon=[]; self.titles=0; self.h1=0; self.desc=[]; self.links=[]; self.schemas=[]; self.capture=False; self.buf=""; self.robots=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=="title": self.titles+=1
        if tag=="h1": self.h1+=1
        if tag=="link" and a.get("rel")=="canonical": self.canon.append(a.get("href"))
        if tag=="meta" and a.get("name","").lower()=="description": self.desc.append(a.get("content"))
        if tag=="meta" and a.get("name","").lower()=="robots": self.robots.append(a.get("content",""))
        if tag=="a" and a.get("href"): self.links.append(a["href"])
        if tag=="script" and a.get("type")=="application/ld+json": self.capture=True; self.buf=""
    def handle_data(self,data):
        if self.capture: self.buf+=data
    def handle_endtag(self,tag):
        if tag=="script" and self.capture: self.schemas.append(self.buf); self.capture=False
def main():
    urls=[x.text for x in ET.parse(ROOT/"sitemap.xml").getroot().iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
    errors=[]; warnings=[]; rows=[]
    if len(set(urls))!=len(urls): errors.append("Duplicate sitemap URLs")
    for url in urls:
        u=urlsplit(url)
        if u.scheme!="https" or u.netloc!="texasprobatedivorce.com" or u.query or u.fragment: errors.append("Invalid sitemap URL: "+url); continue
        path=ROOT/(unquote(u.path).lstrip("/") or "index.html")
        if not path.is_file(): errors.append("Missing sitemap page: "+url); continue
        p=Page(); p.feed(path.read_text(encoding="utf-8"))
        if p.canon!=[url]: errors.append(f"{path.name}: canonical {p.canon}")
        if p.titles!=1: errors.append(f"{path.name}: title count {p.titles}")
        if any("noindex" in x.lower() for x in p.robots): errors.append(f"{path.name}: noindex")
        if p.h1!=1: warnings.append(f"{path.name}: H1 count {p.h1}")
        if len(p.desc)!=1 or not all(p.desc): warnings.append(f"{path.name}: missing or duplicate description")
        for s in p.schemas:
            try: json.loads(s)
            except ValueError as e: errors.append(f"{path.name}: invalid JSON-LD: {e}")
        for link in p.links:
            v=urlsplit(link)
            if v.scheme not in ("","http","https") or (v.netloc and v.netloc!="texasprobatedivorce.com") or not v.path: continue
            target=(ROOT/unquote(v.path).lstrip("/")) if v.path.startswith("/") or v.netloc else path.parent/unquote(v.path)
            if target.is_dir(): target=target/"index.html"
            if not target.is_file(): warnings.append(f"{path.name}: unresolved internal link {link}")
        rows.append({"url":url,"h1":p.h1,"schema_blocks":len(p.schemas)})
    report={"pages":rows,"errors":sorted(set(errors)),"warnings":sorted(set(warnings))}
    print(json.dumps(report,indent=2))
    return int(bool(errors))
if __name__=="__main__": sys.exit(main())
