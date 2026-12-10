# Implementation details

The paper describes ViewSmith at the level of its components (Fig. 1). This page gives the parameters of every
component, the serving configuration of the models and the changes made to ArchView for the baseline on SLMs. The
code is the authority: each component's module is listed in [`viewsmith/README.md`](../viewsmith/README.md).

Every parameter was taken from the literature or a tool convention, or set by hand. Only the expected size range of a
view is derived from data: the interquartile range of the number of components in reference views that are not
part of the evaluation sample.

## Parameters per component

| Component | Parameters |
|---|---|
| **File Selector** | Budget of 400 files. Tier 1 (infrastructure, deployment and CI files, manifests, documentation, entry points) takes up to 60% of the budget; tier 2 is project code, breadth-first, ranked by in-repository references; tier 3 is tests. Vendored files are recognised by GitHub Linguist's vendor rules and by a nested licence plus package manifest. JSON and YAML files over 50 KB are treated as data and skipped. |
| **Fact Extractor** | One call per file or per 16,000-character chunk; at most 1,600 output tokens; at most 40 entities and 40 relations per answer; 13 entity kinds and 8 relation kinds. On a cut-off or unparsable answer, the input is halved recursively, down to ten lines. |
| **Fact Inventory** | Normalised names plus a fixed alias table. Deterministic parsers for Terraform, CloudFormation, SAM, Serverless, ARM/Bicep, Docker Compose, Kubernetes, Azure Functions, App Engine, Cloud Foundry, Procfiles and dependency manifests. A fact is kept only if its name occurs as a whole word in a cited file or the README. |
| **Documentation Reader** | First 1,200 words of the root README; the titles (path and first heading) of the 14 longest other documents; image references removed. |
| **Folder Scanner** | Up to 60 folders at depths 1–3, with their file counts; role labels for layered, clean, onion, hexagonal and MVC-family styles. |
| **Fact Filter** | Up to 40 configuration facts and 50 verified code facts. Code facts are ranked by a weighted sum of six signals, counts taken as log(1+n): named in the README (1.0), number of documents naming it (0.5), relation degree (0.5), number of citing files (0.3), kind requested by the specification (0.5), from configuration (0.5). |
| **Rule Composer** | Concern sentences from Views and Beyond, C4 and ISO/IEC/IEEE 42010; 17 style cards; size range of 5–12 (high), 8–16 (medium) and 6–12 (low granularity) components. |
| **Type Mapper** | Actor and external system always allowed, plus the types of the specification's components nature, concern and styles; used as the enumeration of the Component Proposer's schema. |
| **Component Proposer** | Reasoning of at most 250 words (1,500 tokens), then JSON (4,000 tokens); 1–24 components, each with a name (≤ 50 characters), a type, a responsibility (≤ 140 characters) and up to six evidence identifiers; three samples with seeds s, s+1, s+2. |
| **Component Voter** | Components match on equal names, shared distinctive words, or at least two shared specific evidence items (Jaccard ≥ 0.5); clusters proposed by at least two of the three samples are kept; topped up to the median size of the three proposals. |
| **Component Filter** | Ownership by cited files and folders and by folders sharing a distinctive word; remaining files go to the owner of their deepest owned folder. |
| **Duplicate Merger** | Same name after removing vendor words, or same type and at least two shared specific evidence items; the higher-voted name is kept. |
| **Folder Recoverer** | Only for medium and low granularity and when layers, packages or subsystems are allowed: a top-level code folder holding at least max(5, 15%) of the code files; up to the upper end of the size range. |
| **Code Link Analyser** | Imports for Python, JavaScript/TypeScript, Go, Java/Kotlin/Scala, C/C++ and PHP; *uses* of an infrastructure component named in a file; Terraform references, Compose dependencies, serverless and Azure Functions triggers. |
| **Connection Proposer** | The 40 most frequent code links and the first 600 words of the README; reasoning of at most 200 words (1,200 tokens), then JSON (2,000 tokens); up to 30 connections with labels of at most 40 characters, and up to eight groups. |
| **View Assembler** | Types mapped to drawable kinds; groups named like a component become its container; opposite connections merged when the direction is bidirectional. |
| **View Checker** | Dangling, self and duplicate arrows removed; isolated code-less components dropped above the lower end of the size range; least-connected components dropped above the upper end; unlabelled arrows labelled with their kind when explicit connectors are requested; containment relations turned into nesting; passive labels reversed; dependencies point inward (clean, onion, hexagonal) or downward (layered); at most ⌈1.5 n⌉ arrows for n components. |
| **Diagram Renderer** | PlantUML 1.2026.9 for UML views (sequence, class or component diagram); the `diagrams` library over Graphviz for other notations, with icons from a closed index of 1,998 installed icon classes; product icons only if at least half of the components get one. |
| **Layout Linter** | Up to 14 variants (direction, spline or polyline edges, two spacings, edge concentration, orthogonal edges when no arrow is labelled); penalty weights: crossings 1, edges through nodes 2, detached labels 2, labels on nodes 1, node overlaps 3, edges through clusters 0.5, aspect ratio 1; a leader line for labels more than 12 pt from their edge. |

An SLM answer that is cut off at its token limit is requested once more with an instruction to answer more briefly; no
other call is repeated. The implementation reads the 17 attributes of a view specification; four further fields of
the dataset (Technologies, Design Overlays, Notes, Image URL) describe the reference image itself and are never given
to ViewSmith (`viewsmith/indexing/run.py`, `WITHHELD`).

## Serving and sampling

| Setting | Value |
|---|---|
| Machine | NVIDIA DGX Spark: GB10 Grace Blackwell (sm_121), 20 Arm cores, 128 GB unified memory |
| Engine | vLLM 0.33 in the NGC container `nvcr.io/nvidia/vllm:26.11-py3`, CUDA 13; one model at a time |
| Precision | BF16 weights and KV cache |
| Context length | 65,536 tokens |
| GPU memory share | 0.75 of the unified pool |
| Batched tokens | 16,384 per step; prefix caching on |
| Max. sequences | 128 (Qwen3.5 4B), 192 (the others) |
| Structured output | XGrammar, a JSON schema per call |
| Speculative decoding | off |
| Thinking | off (K2 Horizon has no switch: its answer starts with an empty, closed thinking block) |
| Model-specific flags | Qwen3.5: language model only; Ling: `--mamba-cache-mode align`; K2 and Ling: `--trust-remote-code` |
| Sampler | top-k 40, top-p 0.95, min-p 0.05; every sampling parameter is sent with each request |
| Temperatures | Fact Extractor 0; Component Proposer 0.7 (reasoning) / 0 (answer); Connection Proposer 0.3 / 0 |
| Seed | 20261108 (+ the sample index for the three proposals) |
| Renderers | Graphviz 2.43, PlantUML 1.2026.9, `diagrams` 0.24.4 |

Every request is seeded. Because vLLM's output can depend on how requests are batched, a rerun is reproducible in
distribution rather than bit for bit. The serving scripts are in [`serving/`](../serving).

## ArchView on SLMs (the baseline for RQ1)

`baselines/archview_step0.py` re-implements ArchView's two stages, repository summarisation and generation of drawing
code, line for line from ArchView's replication package, and keeps its prompts, file filters, chunking rule,
temperatures, token limits, retry rule (three attempts) and success rule. It changes only what running on a local SLM
forces. The docstring of `baselines/archview_step0.py` lists all nine changes with their reasons; in short:

1. A local model server (vLLM or llama.cpp) instead of the Gemini and OpenAI APIs, with a fixed seed.
2. A chunk that does not fit the model's context is halved until it fits, and merges that do not fit run in rounds
   with the same merge prompt; chunks that fit are the original ones.
3. Sampling parameters that the APIs left at their defaults are set to those defaults explicitly.
4. The `tree -L 3` listing is produced in Python.
5. Generated drawing code runs with a timeout.
6. One sentence is added to the view prompt on how an import-list entry becomes a Python import (small models copied
   the dotted entries as invalid imports).
7. The input is the same cleaned repository copy that ViewSmith reads (no `.git`, diagram sources and images removed).
8. A failed model call fails that repository and is redone on resume.
9. The token limit of the drawing code is 4,096 instead of 1,024: with 1,024, Qwen3.5 4B drew none of the sampled
   repositories, because most of its attempts were cut off mid-file.
