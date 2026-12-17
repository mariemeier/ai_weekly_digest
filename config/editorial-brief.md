# Editorial brief (defaults)

## Publication

- **Language:** English
- **Cadence:** Weekly (ISO week `YYYY-Www`)
- **Target publish:** Monday 08:00 (Europe/Paris)
- **Volume:** 8–15 substantial stories per edition (see `editorial-rubric.md`)

## Workflow

1. Research and write `editions/YYYY-Www/data/edition.json`
2. `python build/validate_edition.py YYYY-Www`
3. `python build/build_edition.py YYYY-Www`

## General AI — priority sources

- The Batch (DeepLearning.AI)
- Import AI
- The Decoder
- MIT Technology Review
- IEEE Spectrum
- VentureBeat AI
- TechCrunch AI
- Ars Technica
- Hugging Face Blog
- OpenAI Blog / API changelog / safety reports
- Anthropic News & changelog
- Google DeepMind / Gemini
- Meta AI research blog
- Reuters Technology · CNBC Tech · SemiAnalysis / launch roundups
- EU AI Act · NIST · UK AISI (policy)

## Health & research — priority sources

- Nature · Nature Medicine
- npj Digital Medicine
- The Lancet Digital Health
- Radiology: Artificial Intelligence (RSNA)
- IEEE Transactions on Medical Imaging
- MICCAI proceedings (recent)
- arXiv: cs.CV, cs.LG, eess.IV, q-bio
- Google Research · Microsoft Research Health
- FDA / EMA AI-enabled devices (when newsworthy)
- Consensus · arXiv · DBLP MCP tools

## Health keywords

medical imaging, radiology ML, pathology AI, clinical LLM, EHR, ambient documentation, drug discovery ML, biomedical foundation models, VLM clinical, SaMD, hallucination in medicine

## Attribution

Every article: ≥1 `sources` entry with working URL. Images credited. No full republication of paywalled text.