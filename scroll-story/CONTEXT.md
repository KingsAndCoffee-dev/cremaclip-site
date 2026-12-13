# Stages

| Stage | In | Do | Out | Check |
| --- | --- | --- | --- | --- |
| `01_storyboard` | `_shared/plan.md` | sketch every scene as still frames | `output/storyboard.html` | Stephen writes `output/approved.md` starting `Status: pass` |
| `02_ui-layers` | approved storyboard | export real app UI as SVG/PNG layers | `output/layers/` | every layer under budget |
| `03_static` | layers | build the page with zero motion | `index.html` on this branch | shared check script passes |
| `04_reveals` | 03 | add reveals (own ~25-line script, no GSAP) | same | check passes, reduced motion shows everything |
| `05_pinned` | 04 | add the one pinned stage | same | check passes; Safari, Chrome, Firefox, phone by eye |
| `06_review` | 05 | Stephen reviews locally | `output/approved.md` | `Status: pass`; Stephen publishes |
