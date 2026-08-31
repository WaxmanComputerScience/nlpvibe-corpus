"""Babylonian Talmud corpus helper for *NLP with Vibe Coding*.

Thin, dependency-free client over Sefaria's William Davidson edition, plus a
small shipped fixture of real segments. Installable as `nlpvibe-corpus` so the
book's chapters can `pip install` it instead of relying on a cloned repo path.

    from corpus.talmud import load_daf, iter_daf_range, Daf, TRACTATES
    from corpus.samples import register_examples
"""
from .talmud import Daf, load_daf, iter_daf_range, TRACTATES

__all__ = ["Daf", "load_daf", "iter_daf_range", "TRACTATES"]
__version__ = "0.1.0"
