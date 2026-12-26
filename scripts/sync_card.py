"""Copies the traffic card from a repo-pulse checkout: sync_card.py REPO_PULSE_DIR

Images and links are taken from the same commit, so a row never points to the
wrong repository.
"""
import re
import shutil
import sys
from pathlib import Path

source = Path(sys.argv[1]) / "cards"
root = Path(__file__).resolve().parent.parent
markup = (source / "card.html").read_text().strip()
missing = [f for f in re.findall(r'cards/([^"]+)', markup) if not (source / f).is_file()]
if not markup or missing:
    sys.exit(f"error: incomplete card, missing {missing}")

shutil.rmtree(root / "cards", ignore_errors=True)
shutil.copytree(source, root / "cards", ignore=shutil.ignore_patterns("card.html"))
readme = root / "README.md"
text, count = re.subn(r"(<!-- PULSE:START -->\n).*?(<!-- PULSE:END -->)",
                      lambda m: f"{m[1]}{markup}\n{m[2]}", readme.read_text(), flags=re.S)
if count != 1:
    sys.exit("error: PULSE markers not found in README.md")
readme.write_text(text)
