#!/usr/bin/env python3
"""Compatibility entry point for the complete KDP production build."""
import argparse,shutil,subprocess,sys
from pathlib import Path

HERE=Path(__file__).resolve().parent;REPO=HERE.parents[1]

def build(source,output):
    if source.resolve()!=(HERE/'manuscript.md').resolve():
        raise ValueError('Edit the canonical manuscript.md before using the production pipeline.')
    subprocess.run([sys.executable,str(REPO/'book-production/kdp/run.py'),'--book','Engineering'],check=True)
    output.mkdir(parents=True,exist_ok=True)
    source_dir=REPO/'build/kdp/Engineering'
    shutil.copyfile(source_dir/'Print/interior.pdf',output/'engineering-the-impossible-paperback.pdf')
    shutil.copyfile(source_dir/'Kindle/book.epub',output/'engineering-the-impossible-kindle.epub')
    print('Complete paperback, hardcover and Kindle ZIP:',REPO/'build/kdp/Engineering-the-Impossible-KDP-Production.zip')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source',type=Path,default=HERE/'manuscript.md')
    parser.add_argument('--output',type=Path,default=HERE/'editions')
    args=parser.parse_args();build(args.source,args.output)
