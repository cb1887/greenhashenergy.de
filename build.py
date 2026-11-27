"""Baut index.html aus index.src.html und der Tageskurve (assets/kurve.svg)."""
from pathlib import Path
src = Path("index.src.html").read_text("utf-8")
svg = Path("assets/kurve.svg").read_text("utf-8")
Path("index.html").write_text(src.replace("{{KURVE}}", svg), "utf-8")
print("index.html gebaut")
