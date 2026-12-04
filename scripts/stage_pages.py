#!/usr/bin/env python3
"""Build a website-only Pages artifact; never serve manuscripts or repository internals."""
import argparse
from pathlib import Path
import shutil
ROOT=Path(__file__).resolve().parents[1]
PUBLIC_FILES=(".nojekyll","index.html","robots.txt","sitemap.xml","search-index.json")
PUBLIC_DIRS=("assets","stories","guides","reviews","search","books","series")
def stage(destination):
    from editorial_visibility import verify_public_tree
    verify_public_tree(ROOT, ROOT)
    destination=destination.resolve()
    if destination.parent!=ROOT or destination.name!=".pages-site":
        raise ValueError("Use the dedicated .pages-site staging directory.")
    if destination.exists():
        shutil.rmtree(destination)
    destination.mkdir()
    for name in PUBLIC_FILES:
        shutil.copy2(ROOT/name,destination/name)
    for name in PUBLIC_DIRS:
        source=ROOT/name
        if not source.exists():
            continue
        for path in source.rglob("*"):
            if path.is_symlink():
                raise ValueError("Symlink in public tree: "+str(path))
        shutil.copytree(source,destination/name)
    assert not any((destination/x).exists() for x in (".github","content","scripts","book-production"))
    assert not any(p.suffix.lower() in {".epub",".docx",".pdf",".mobi",".azw3"} for p in destination.rglob("*") if p.is_file()), "Unexpected book file in site artifact"
    verify_public_tree(destination, ROOT)
    print("Staged website only:",destination)
if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,default=ROOT/".pages-site")
    stage(parser.parse_args().output)
