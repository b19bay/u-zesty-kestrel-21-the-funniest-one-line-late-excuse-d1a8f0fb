import os

line = "My building's lift stopped between floors at 8:12; the concierge logged me as 'resident in transit' and now charges my employer one apology per floor."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
