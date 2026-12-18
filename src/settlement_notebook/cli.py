"""CLI: demo | scenario <file.json> | grafico <out.svg> | serve | --version"""
import json,sys
from .core import scenario,demo,grafico_svg
from .server import serve
VERSION="ara2062 1.0.0"
def main(argv=None):
    args=list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] in ("-h","--help"):
        print(__doc__.strip()); return 0
    cmd=args[0]
    if cmd=="--version": print(VERSION); return 0
    if cmd=="demo":
        r=demo()
        print("ARA 2062 — Space Settlement Futures Notebook (demo, 2026-12-18)")
        print(json.dumps(r,indent=2,ensure_ascii=False)); return 0
    if cmd=="scenario":
        if len(args)<2: print("usage: ara2062 scenario <file.json>",file=sys.stderr); return 2
        with open(args[1],encoding="utf-8") as f: data=json.load(f)
        print(json.dumps(scenario(data),indent=2,ensure_ascii=False)); return 0
    if cmd=="grafico":
        out=args[1] if len(args)>1 else "assets/grafico.svg"
        with open(out,"w",encoding="utf-8",newline="\n") as f: f.write(grafico_svg())
        print(out); return 0
    if cmd=="serve": serve(); return 0
    print(f"unknown command: {cmd}",file=sys.stderr); return 2
