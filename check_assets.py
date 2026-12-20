"""Asks the NVIDIA asset server whether each file in assets.tsv still exists (HTTP HEAD, nothing is downloaded).
python check_assets.py [--root URL]     Prints OK or the status code per line and exits 1 if any is missing."""
import argparse, sys, urllib.request
p = argparse.ArgumentParser()
p.add_argument("--root", default="https://omniverse-content-production.s3-us-west-2.amazonaws.com/Assets/Isaac/4.5/Isaac/")
a = p.parse_args(); bad = 0
for line in open("assets.tsv").read().splitlines()[1:]:
    kind, name, path = line.split("\t")
    try:
        code = urllib.request.urlopen(urllib.request.Request(a.root + path, method="HEAD"), timeout=30).status
    except Exception as e:
        code = getattr(e, "code", str(e))
    print(("OK  " if code == 200 else f"{code} "), kind, name); bad += code != 200
sys.exit(1 if bad else 0)
