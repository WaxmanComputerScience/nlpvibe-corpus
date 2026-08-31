#!/usr/bin/env python3
"""Regenerate corpus/samples/register_examples.json from Sefaria.

The fixture is committed so chapters 4/5/9 render offline; this script is how
you refresh or extend it, and it records exactly which (ref, segment) pairs were
chosen so the selection is auditable rather than a mystery blob.

    python corpus/samples/build_register_examples.py

Requires network (it pulls the William Davidson text via corpus.talmud.load_daf,
which caches to ~/.cache/nlp_vibe/talmud/).
"""
from __future__ import annotations

import json
import os
import sys

# corpus/samples/ -> repo root on sys.path so `import corpus.talmud` resolves.
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)

from corpus.talmud import load_daf

# Curated for a clean legal-vs-narrative contrast, all from dapim the book
# already teaches with. (ref, segment_index, register).
PICKS = [
    ("Berakhot 2a", 1, "halakhah"),      # the evening-Shema ruling, chapter 1's anchor
    ("Bava Metzia 21a", 6, "halakhah"),  # Elu Metziot: the lost-property Mishnah
    ("Bava Metzia 21a", 9, "halakhah"),  # anpurya vessels — no identifying mark
    ("Gittin 56a", 4, "aggadah"),        # R. Yoḥanan on the Temple's destruction
    ("Gittin 56a", 11, "aggadah"),       # the starving-woman narrative
]

ABOUT = (
    "A handful of REAL Babylonian Talmud segments (William Davidson Edition, "
    "Sefaria, CC-BY-NC), curated for a legal-vs-narrative register contrast. "
    "Shipped so chapters 4/5/9 can show real corpus text on the page without a "
    "network call, alongside the synthetic stand-ins used for the deterministic "
    "classification demos. Regenerate with corpus/samples/build_register_examples.py."
)
ATTRIBUTION = (
    "Text: William Davidson Edition of the Koren Noe Talmud, via Sefaria "
    "(sefaria.org), licensed CC-BY-NC 4.0. Hebrew/Aramaic vocalized; HTML markup "
    "stripped via Daf.*_clean()."
)


def main():
    cache = {}
    out = []
    for ref, i, reg in PICKS:
        if ref not in cache:
            cache[ref] = load_daf(ref)
        d = cache[ref]
        out.append({
            "ref": ref,
            "segment": i,
            "register": reg,
            "hebrew": d.hebrew_clean()[i],
            "english": d.english_clean()[i],
        })
    dst = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "register_examples.json")
    with open(dst, "w", encoding="utf-8") as fh:
        json.dump({"_about": ABOUT, "_attribution": ATTRIBUTION, "segments": out},
                  fh, ensure_ascii=False, indent=1)
    print(f"wrote {dst}: {len(out)} segments")


if __name__ == "__main__":
    main()
