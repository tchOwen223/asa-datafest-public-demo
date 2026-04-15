# 2025 Story Demo Deck

This folder contains an editable PowerPoint rehearsal deck built from the 2025 public bundle.

## Build

```bash
cd slides
npm install
npm run build
```

Optional PDF export on macOS with PowerPoint:

```bash
osascript slides/scripts/export_pdf.applescript /absolute/path/to/story_demo.pptx /absolute/path/to/story_demo.pdf
```

## Outputs

- `story_demo.pptx`
- `story_appendix.pptx`

If your machine can export PowerPoint to PDF, you can create PDF versions after the PPTX build.

## Files

- `story_demo.js`: 5-slide judge-facing version
- `story_appendix.js`: appendix and backup evidence
- `presentation_theme.js`: shared theme and layout helpers
- `asset_lab/market_sorting_hero.html`: optional modern chart prototype
- `asset_lab/market_sorting_hero.png`: static export of the hero visual
- `scripts/export_pdf.applescript`: optional macOS PowerPoint PDF export helper

## Story Spine

1. Break the occupancy-only intuition.
2. Show the Manhattan vs San Francisco contrast.
3. Show the sector-sorting mechanism.
4. Localize the opportunity through quality and submarket evidence.
5. End with a recommendation playbook.
