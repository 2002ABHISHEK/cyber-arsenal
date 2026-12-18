#!/usr/bin/env python3
"""Unified Linux launcher; delegates to the original Python programs."""
import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
TOOLS = {
    "scorpion": ("Scorpion-X • HTML inventory", "scorpion_report.py"),
    "xssleuth": ("XSSleuth++ • offline review", "XSSleuth.py"),
    "reconspectre": ("ReconSpectre • report review", "recon_report.py"),
    "imageencodex": ("ImageEncodeX / PixelCipher-X", "pixelcipher.py"),
}
BANNER = r"""
╔══════════════════════════════════════════════════════════════════════╗
║                C Y B E R  / /  A R S E N A L                       ║
║                           ABHISHEK JYANT                            ║
║                 LINUX  •  PYTHON  •  AUTHORIZED LAB                 ║
╚══════════════════════════════════════════════════════════════════════╝
"""
def launch(key, args=()):
    return subprocess.call([sys.executable, str(ROOT / TOOLS[key][1]), *args], cwd=ROOT)
def main():
    p=argparse.ArgumentParser(description="Cyber-Arsenal: unified Linux terminal launcher")
    p.add_argument("tool", nargs="?", choices=list(TOOLS), help="select a tool directly")
    p.add_argument("args", nargs=argparse.REMAINDER, help="arguments passed to the selected tool")
    args=p.parse_args()
    if args.tool:
        return launch(args.tool,args.args)
    while True:
        print(BANNER)
        for i,(key,(name,_)) in enumerate(TOOLS.items(),1):
            print(f"  [{i}] {name:<31} {key}")
        print("  [5] Command reference\n  [0] Exit\n")
        try: choice=input("arsenal@linux:~$ ").strip()
        except (KeyboardInterrupt, EOFError): return 0
        if choice=="0":return 0
        if choice=="5":
            print("bash run.sh scorpion --help\nbash run.sh xssleuth --help\nbash run.sh reconspectre\nbash run.sh imageencodex")
        elif choice in {"1","2","3","4"}:
            key=list(TOOLS)[int(choice)-1]
            if key == "scorpion":
                path=input("Saved HTML file [sample.html]: ").strip() or "sample.html"
                launch(key,[path])
            elif key == "xssleuth":
                path=input("Saved HTML file [sample.html]: ").strip() or "sample.html"
                launch(key,[path])
            elif key == "reconspectre":
                path=input("Saved JSON file [sample-report.json]: ").strip() or "sample-report.json"
                launch(key,[path])
            else:
                launch(key)
        else:print("[!] Select 0–5.")
if __name__=="__main__":
    raise SystemExit(main())
