# Research Memory

An external memory for an independent researcher: it indexes a whole personal archive, classifies it, finds duplicates, and searches it with sources.

## Why

Institutional intelligence is the claim that the next leap in AI will not come from a bigger model, but from organization around modest models: external memory, accumulation, division of labor, and verification, the way human institutions produce results no single genius could. This tool is the external-memory part, built for a researcher who collects everything because he forgets quickly.

## What it does

- Indexes local documents with SHA-256 fingerprints, so duplicates are found exactly.
- Stores full text in SQLite FTS5 and searches it with BM25 ranking.
- Classifies documents by field with simple, inspectable rules.
- Reports what the archive actually contains, honestly: in its first run it indexed 282 documents (243 AI conversations, 35 papers or drafts, and a few project files) and found one exact duplicate pair.

## Run it

```bash
python3 build.py    # index the archive
python3 search.py "prime gaps"   # search with sources
```

No dependencies beyond Python's standard library. Cost: zero.

## Status

Version 0.1, working and tested on a real archive. Planned: PDF text extraction, claim tracking with verification status (idea, numerical experiment, or proof), and expansion to cloud drives and code repositories.

Part of [Insticognia](https://github.com/Insticognia), an open organization for institutional intelligence.
