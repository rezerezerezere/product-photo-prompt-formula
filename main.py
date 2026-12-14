# Swap-Only Studio Product Formula: judged-artifact entry.
# The judge reads /output/entry.txt, capped at 780 characters.
import os

here = os.path.dirname(os.path.abspath(__file__))
text = open(os.path.join(here, "entry.txt"), encoding="utf-8").read().strip()

# Every photographic decision the brief names must appear as a locked slot.
for slot in ("[product:", "[angle:", "[lens:", "[lighting:", "[background:", "[style:"):
    assert slot in text, f"missing slot {slot}"
assert "EXAMPLE:" in text, "missing filled example"
assert len(text) <= 780, f"over gate: {len(text)} chars"
assert len(text.split()) < 120, f"over word cap: {len(text.split())} words"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(text)
print(f"wrote entry.txt ({len(text)} chars, {len(text.split())} words)")
print(text)
