"""
corpus.talmud — Bavli loader from Sefaria.

Loads daf text in Hebrew/Aramaic (William Davidson Edition - Vocalized Aramaic)
and English (William Davidson Edition - English). Both CC-BY-NC 4.0. Cite
Sefaria and the William Davidson Edition in any published work.

API: https://www.sefaria.org/api/v3/texts/{ref}?version=hebrew&version=english

Refs use spaces in display form ("Berakhot 2a") and dots in URL form
("Berakhot.2a"); this module accepts either and normalizes.

Fetched daf are cached locally to ~/.cache/nlp_vibe/talmud/ as JSON.
"""

from __future__ import annotations

import json
import re
import time
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Iterator, Optional

DEFAULT_CACHE = Path.home() / ".cache" / "nlp_vibe" / "talmud"
SEFARIA_BASE = "https://www.sefaria.org/api/v3/texts"
POLITE_SLEEP_SECONDS = 0.5

_HTML_TAG = re.compile(r"<[^>]+>")
_NIKUD = re.compile(r"[֑-ׇ]")  # Hebrew accents and vowel points

# The 37 tractates of the Babylonian Talmud, in standard print order.
# (Shekalim in printed Bavli editions is actually from the Yerushalmi;
# we follow the conventional Bavli list.)
TRACTATES = [
    "Berakhot",
    "Shabbat", "Eruvin", "Pesachim", "Yoma", "Sukkah", "Beitzah",
    "Rosh Hashanah", "Taanit", "Megillah", "Moed Katan", "Chagigah",
    "Yevamot", "Ketubot", "Nedarim", "Nazir", "Sotah", "Gittin", "Kiddushin",
    "Bava Kamma", "Bava Metzia", "Bava Batra",
    "Sanhedrin", "Makkot", "Shevuot", "Avodah Zarah", "Horayot",
    "Zevachim", "Menachot", "Chullin", "Bekhorot", "Arakhin",
    "Temurah", "Keritot", "Meilah", "Tamid", "Niddah",
]


@dataclass
class Daf:
    """One daf of Talmud, in both languages, segment-aligned.

    Hebrew and English lists have the same length; segment i in one
    corresponds to segment i in the other.
    """
    ref: str                            # e.g. "Berakhot 2a"
    hebrew: list[str]                   # segment-aligned Hebrew/Aramaic
    english: list[str]                  # segment-aligned English translation
    next_ref: Optional[str] = None      # e.g. "Berakhot 2b"
    prev_ref: Optional[str] = None      # None for the first daf of a tractate

    def __len__(self) -> int:
        return len(self.hebrew)

    def hebrew_text(self, sep: str = " ") -> str:
        return sep.join(self.hebrew)

    def english_text(self, sep: str = " ") -> str:
        return sep.join(self.english)

    def hebrew_clean(self, strip_nikud: bool = False) -> list[str]:
        """Hebrew segments with HTML tags removed; optionally strip vowel points."""
        out = [_HTML_TAG.sub("", s) for s in self.hebrew]
        if strip_nikud:
            out = [_NIKUD.sub("", s) for s in out]
        return out

    def english_clean(self) -> list[str]:
        """English segments with HTML tags removed."""
        return [_HTML_TAG.sub("", s) for s in self.english]


def _normalize_ref(ref: str) -> str:
    """'Berakhot 2a' or 'Berakhot.2a' -> 'Berakhot 2a' (display form)."""
    return ref.replace(".", " ").strip()


def _ref_to_url(ref: str) -> str:
    """'Berakhot 2a' -> 'Berakhot.2a'; 'Bava Metzia 21a' -> 'Bava_Metzia.21a'.

    Sefaria's URL form joins title words with underscores and separates
    the daf with a dot; turning *every* space into a dot 404s on
    two-word tractates (Bava Metzia, Rosh Hashanah, ...).
    """
    norm = _normalize_ref(ref)
    title, _, daf = norm.rpartition(" ")
    if not title:
        return urllib.parse.quote(norm)
    return urllib.parse.quote(f"{title.replace(' ', '_')}.{daf}")


def _ref_to_filename(ref: str) -> str:
    """'Berakhot 2a' -> 'Berakhot_2a.json' (filesystem-friendly)."""
    return _normalize_ref(ref).replace(" ", "_") + ".json"


def load_daf(
    ref: str,
    cache_dir: Path = DEFAULT_CACHE,
    refresh: bool = False,
) -> Daf:
    """Load a daf from Sefaria, with on-disk caching.

    Args:
        ref: e.g. "Berakhot 2a", "Sanhedrin 11a", "Bava Metzia 30b".
        cache_dir: where to cache. Default ~/.cache/nlp_vibe/talmud/.
        refresh: bypass cache and refetch.

    Returns:
        Daf with `hebrew`, `english` (segment-aligned), `next_ref`, `prev_ref`.
    """
    cache_dir.mkdir(parents=True, exist_ok=True)
    cache_path = cache_dir / _ref_to_filename(ref)

    if cache_path.exists() and not refresh:
        with cache_path.open("r", encoding="utf-8") as f:
            data = json.load(f)
    else:
        url = (
            f"{SEFARIA_BASE}/{_ref_to_url(ref)}"
            "?version=hebrew&version=english"
        )
        with urllib.request.urlopen(url) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        with cache_path.open("w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False)
        time.sleep(POLITE_SLEEP_SECONDS)

    versions = {v["language"]: v for v in data["versions"]}
    if "he" not in versions or "en" not in versions:
        raise ValueError(
            f"{ref!r}: Sefaria did not return both Hebrew and English. "
            f"Languages returned: {list(versions)}"
        )

    return Daf(
        ref=data["ref"],
        hebrew=versions["he"]["text"],
        english=versions["en"]["text"],
        next_ref=data.get("next"),
        prev_ref=data.get("prev"),
    )


def iter_daf_range(
    start_ref: str,
    end_ref: str,
    cache_dir: Path = DEFAULT_CACHE,
) -> Iterator[Daf]:
    """Iterate dapim from start_ref through end_ref (inclusive), in order.

    Walks via Sefaria's `next` pointer, so this works across amud boundaries
    and within a tractate without you having to enumerate refs by hand.
    """
    cur: Optional[str] = _normalize_ref(start_ref)
    end = _normalize_ref(end_ref)
    while cur is not None:
        d = load_daf(cur, cache_dir=cache_dir)
        yield d
        if d.ref == end:
            return
        cur = d.next_ref


def load_tractate_opening(tractate: str, n_dapim: int = 5) -> list[Daf]:
    """Convenience: load the first n_dapim worth of amudim of a tractate.

    Tractates of the Bavli conventionally begin at "2a" (daf 1 is the
    inside-cover convention). So we start at "{tractate} 2a".
    """
    start = f"{tractate} 2a"
    out = []
    for d in iter_daf_range(start, "DOES_NOT_EXIST"):
        out.append(d)
        # Each daf has two amudim (a, b), so n_dapim dapim = 2*n_dapim amudim.
        if len(out) >= 2 * n_dapim:
            break
    return out
