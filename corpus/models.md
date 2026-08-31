# The model shelf

Every pre-trained model this course touches, with exact Hugging Face IDs
(verified against the HF API, July 2026), what it eats, and where it appears.
Model cards are required reading before use — a model card is a **data-shape
contract**: what the model was trained on, what input it expects, what it
refuses to do.

## Dicta — Hebrew & Rabbinic models (`dicta-il/…`)

[Dicta](https://dicta.org.il/) (the Israel Center for Text Analysis) publishes
the best open models for Hebrew, including — critically for us — models
trained on the *rabbinic* register of our running corpus.

| Model | What it is | Course use |
|---|---|---|
| `dicta-il/dictabert` / `dictabert-large` | Modern Hebrew BERT (fill-mask) | Ch 13 tour; baseline for register comparison with BEREL |
| `dicta-il/dictabert-seg` | Prefix segmentation (splits בבית → ב+ה+בית) | **Ch 2** — the black box that solves the Hebrew tokenization problem we feel by hand |
| `dicta-il/dictabert-morph` | Morphological tagging (POS + full analysis) | **Ch 3, Ch 6** — Hebrew sequence labeling |
| `dicta-il/dictabert-joint` | Joint seg + morph + syntax + NER | Ch 13 — the one-stop Hebrew pipeline |
| `dicta-il/dictabert-ner` / `dictabert-large-ner` | Hebrew NER | **Ch 6** — find rabbis and places in the Bavli |
| `dicta-il/dictabert-sentiment` | Hebrew sentiment classifier | Ch 13 tour |
| `dicta-il/dictabert-large-parse` | Hebrew dependency parsing | **Ch 3** — syntax as a feature source |
| `dicta-il/dictabert-large-char-menaked` | Nikud (vocalization) restoration | **Ch 3, Ch 13** — restore vowels to unvocalized text |
| `dicta-il/BEREL` / `BEREL_3.0` | **Rabbinic** Hebrew BERT — trained on the register of the Talmud itself | **Ch 13** — fill-mask on real Gemara; fine-tune for halakhah/aggadah |
| `dicta-il/MsBERT` | Manuscript BERT — restores lacunae (damaged/missing text) in Hebrew manuscripts | **Ch 13** — the most striking demo in the course |
| `dicta-il/neodictabert-bilingual-embed` | Hebrew/English sentence embeddings (0.4B) | **Ch 8, Ch 14** — cross-lingual geometry; the "Ask the Bavli" RAG index |
| `dicta-il/DictaLM-3.0-1.7B-Instruct` | Small Hebrew instruct LM — runs on a free Colab GPU | **Ch 13** — LoRA fine-tuning lab |
| `dicta-il/DictaLM-3.0-Nemotron-12B-Instruct` | Larger Hebrew instruct LM (quantized variants exist) | Ch 13–14, for those with compute; also `dictalm2.0-instruct` |
| `dicta-il/alephbertgimmel-base` | Predecessor Hebrew BERT | Ch 13 — model-generations comparison |

Papers: BEREL (Shmidman et al.), DictaBERT, DictaLM — linked from each model
card. Mini-project 3 lives on this shelf.

## General / English models

| Model / tool | Course use |
|---|---|
| `tiktoken` (OpenAI BPE) | Ch 2 — subword tokenization on English and Hebrew |
| GloVe vectors (via gensim downloader) | Ch 8 — neighbors, analogies, bias probes |
| `word2vec` via gensim (train-your-own) | Ch 8 — Bavli English embeddings |
| `sentence-transformers/all-MiniLM-L6-v2` | Ch 14 — English-only embedding baseline |
| `distilbert-base-uncased` (+ HF `pipeline()`) | Ch 13 — first `pipeline()` contact, fine-tuning example |
| `gpt2` | Ch 12–13 — sampling knobs on a real pre-trained LM |
| spaCy `en_core_web_sm` | Ch 3, 6 — English tagging/parsing/NER black box |
| NLTK taggers (n-gram, **Brill**), NLTK Kneser-Ney | Ch 6, 7 |
| scikit-learn (`MultinomialNB`, `GaussianNB`, `LogisticRegression`, `DecisionTreeClassifier`, `RandomForestClassifier`) | Ch 4–5 — the classic zoo |
| PyTorch | Ch 9–12 — the neural ladder (AI-built, student-verified) |
| Hugging Face `transformers`, `datasets`, `peft` (LoRA) | Ch 13 |

## Visualization tools

| Tool | Course use |
|---|---|
| matplotlib (+ sklearn `plot_tree`, `ConfusionMatrixDisplay`) | Every chapter — the canonical figures (AUTHORING.md §6c) are runnable cells |
| [TensorFlow Playground](https://playground.tensorflow.org) | Week 9 in-class — feel depth/width/activation on toy data |
| [Embedding Projector](https://projector.tensorflow.org) | Week 8 — fly through word-vector space |
| [BertViz](https://github.com/jessevig/bertviz) (`pip install bertviz`) | Weeks 11, 13 — attention-head visualization on real models |

## Sefaria access

- **Python (verified helper):** `corpus.talmud` — see `corpus/README.md`.
- **MCP server (give the AI the tool):** `https://mcp.sefaria.org/sse` —
  used from Week 1; students build their own MCP server in Week 14.

## License notes

Talmud text/translation: William Davidson Edition via Sefaria, CC-BY-NC 4.0
— cite in anything published. Dicta models: see individual model cards
(most are CC-BY 4.0; DictaLM weights have their own license). GloVe: PDDL.
Check the card; that's the habit the course teaches.
