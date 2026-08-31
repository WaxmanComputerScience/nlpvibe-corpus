"""Small, shipped fixtures of real corpus text — no network required.

The classification chapters (4, 5, 9) run their in-page demos on a synthetic,
deterministic stand-in set so the notebook renders identically on a laptop, in
Colab, and in the headless grader (AUTHORING.md: heavy cells must not depend on
network). But a book about the Talmud whose pages never show the Talmud is a
book that quietly failed its own premise. These fixtures split the difference:
a handful of REAL William Davidson segments, committed to the repo, that a
chapter can print beside the stand-ins without reaching for Sefaria.

Regenerate with corpus/samples/build_register_examples.py.
"""
from __future__ import annotations

import json
import os
from typing import List, Dict

_HERE = os.path.dirname(os.path.abspath(__file__))


def register_examples(register: str | None = None) -> List[Dict]:
    """Real Talmud segments labeled 'halakhah' or 'aggadah'.

    Each item: {ref, segment, register, hebrew, english}. Pass a register to
    filter. Offline — reads the shipped JSON, never the network.
    """
    with open(os.path.join(_HERE, "register_examples.json"), encoding="utf-8") as fh:
        segs = json.load(fh)["segments"]
    if register is not None:
        segs = [s for s in segs if s["register"] == register]
    return segs
