# The Bavli, via Sefaria

The running corpus for the course and book is the **Babylonian Talmud (Bavli)**, fetched from [Sefaria's public API](https://www.sefaria.org/api/), in both:

- **Hebrew/Aramaic** — *William Davidson Edition, Vocalized Aramaic*
- **English** — *William Davidson Edition, English translation*

Both are released under **CC-BY-NC 4.0**. Educational use is fine; cite Sefaria and the William Davidson Edition in any published work.

## What you get

Each *daf* (page) comes back as a list of segment-aligned strings in each language: the same number of segments in each, so they correspond 1-to-1. Markup is light HTML (e.g. `<big><strong>...</strong></big>` around the catchword of a Mishna, `<i>...</i>` around transliterated Hebrew terms in the English). The Hebrew is vocalized (includes *nikud*).

## Structure

```
Order (Seder)
  └─ Tractate (Masekhet)        e.g. Berakhot, Shabbat, Sanhedrin
       └─ Daf (page)             e.g. "2a"
            └─ Amud (side)       a/b — the API returns per-daf which contains the amud's segments
                 └─ Segment      a Mishna or Gemara unit
```

The 37 tractates of the Bavli are listed in `talmud.TRACTATES`. (Note: *Shekalim* in the Bavli printings is actually from the Yerushalmi; we follow the standard Bavli tractate list.)

## Usage

```python
from corpus.talmud import load_daf, iter_daf_range, TRACTATES

daf = load_daf("Berakhot 2a")
print(daf.ref)                  # "Berakhot 2a"
print(len(daf))                 # 14
print(daf.english[0][:120])     # first English segment
print(daf.hebrew[0][:60])       # first Hebrew segment (vocalized)

# Iterate the opening of a tractate
for d in iter_daf_range("Berakhot 2a", "Berakhot 5b"):
    print(d.ref, "segments:", len(d))
```

## Caching

`load_daf` caches each daf to `~/.cache/nlp_vibe/talmud/` as JSON. The first run touches the network; subsequent runs are local. Delete the directory to refetch. We add a 0.5s sleep between live fetches to be polite to Sefaria.

## Two ways to access the corpus

This course teaches both, and uses them deliberately for different purposes:

### 1. `corpus.talmud` Python module — *for writing code*

The verified loader documented above. Use when you're building something programmatic: training a classifier, computing statistics, iterating over many dapim. This is the primary tool for labs.

### 2. Sefaria's MCP server — *for asking an AI assistant*

Sefaria runs an official **Model Context Protocol** server that lets any MCP-compatible AI assistant (Claude Code, Cursor, Claude.ai, ChatGPT, Copilot in VS Code) query the Sefaria library directly during a coding or chat session — no Python required.

- **Texts MCP:** `https://mcp.sefaria.org/sse` — 15 tools including `get_text`, `text_search`, `english_semantic_search`, `get_links_between_texts`, `search_in_book`, dictionaries, manuscripts.
- **Developers MCP:** `https://developers.sefaria.org/mcp` — for API-shaped queries and code generation.
- **Source:** [Sefaria/sefaria-mcp on GitHub](https://github.com/Sefaria/sefaria-mcp) — open source; you can run it locally with `pip install -e .` (great learning exercise).

Use the MCP when you want the *AI* to do a one-off retrieval ("pull every Mishna in the first chapter of Berakhot and summarize the topics") rather than writing code yourself. The course explicitly trains the judgment for *which* of these two paths a given problem deserves.

Setup instructions for each client live in [`docs/mcp-setup.md`](../docs/mcp-setup.md) (TODO).

## Citation

> Talmud text and translation: William Davidson Edition, courtesy of [Sefaria](https://www.sefaria.org/) under CC-BY-NC 4.0.

## A note on register

This is a religious text, central to Jewish tradition, treated by many of our students (and many of their classmates) as sacred. We approach it as a corpus — its NLP properties are what we study here — but we do so with respect. We engage with what the text *says* as well as how it *behaves statistically*; an NLP lab is also a small encounter with the material itself.
