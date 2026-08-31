# nlpvibe-corpus

The Babylonian Talmud corpus helper for **NLP with Vibe Coding** — a thin,
dependency-free Python client over Sefaria's William Davidson edition, plus a
small shipped fixture of real segments.

```bash
pip install "git+https://github.com/WaxmanComputerScience/nlpvibe-corpus.git"
```

```python
from corpus.talmud import load_daf, iter_daf_range, Daf, TRACTATES
daf = load_daf("Berakhot 2a")
print(daf.english_clean()[1])   # "The Rabbis say: The time for the recitation..."
```

- **Pure standard library** — no third-party dependencies; installs in seconds.
- `load_daf` fetches a daf bilingually (Hebrew/Aramaic + English), segment-aligned,
  and caches it under `~/.cache/nlp_vibe/talmud/`.
- Text: William Davidson Edition of the Koren Noé Talmud, via
  [Sefaria](https://www.sefaria.org), **CC-BY-NC 4.0**.

This package exists so the course's chapter notebooks can `pip install` the corpus
on Colab instead of cloning the (private) course repo.
