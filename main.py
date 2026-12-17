import os

LINE = "Honey, I wrote 'do not resuscitate' on my recipe box — some of those casseroles deserve to stay dead."

assert 1 <= len(LINE) <= 120 and "\n" not in LINE
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
os.chmod(path, 0o644)
