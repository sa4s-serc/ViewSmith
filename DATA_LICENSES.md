# Licences of the data

| Material | Source | Licence | In this package |
|---|---|---|---|
| View annotations (the 17 attributes of `data/specs/`, the stratification labels, the reference image URLs) | Migliorini et al., *Architectural Views: The State of Practice in Open-Source Software Projects*, ECSA 2024, replication package | MIT (Copyright (c) 2024 sofiamigliorini) | copied as JSON and CSV |
| The 100 repositories and their reference views | the GitHub repositories listed in `data/sample.csv` | each repository's own licence | not shipped: URL and pinned commit only |
| Reference graphs (`data/structural_key/graphs/reference__*.json`) | read by us from the reference views | ours (see README, Licence) | shipped: component names and connections only, no images |
| ArchView's views (`data/views/archview_*`) | ArchView (Sathvika et al., ICSA 2026), replication package | see ArchView's replication package <!-- TODO: link and licence --> | copied for the 100 sampled repositories |
| ViewSmith's views, the judges' ratings and justifications, the alignments, telemetry | this work | ours (see README, Licence) | shipped |
| R2ABench's evaluation scripts | R2ABench (arXiv 2604.06683), shared by its authors | not redistributed | not shipped; only needed to re-parse PlantUML drawings from scratch (two tests skip without it) |
| Model weights (K2 Horizon 7B, Ling 3.0 Tiny, Qwen3.5 9B and 4B) | Hugging Face | each model's licence | not shipped; `serving/download_models.py` fetches them |

Generated views can contain names taken from the repositories (component, file and technology names); they keep the
attribution of those repositories.
