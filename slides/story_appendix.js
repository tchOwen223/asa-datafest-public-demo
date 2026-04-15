"use strict";

const path = require("path");
const {
  COLORS,
  createDeck,
  applyBase,
  addCallout,
  addBullets,
  addImageCard,
  finalizeSlide,
} = require("./presentation_theme");

const deck = createDeck({
  title: "2025 DataFest Public Demo Appendix",
  subject: "Appendix evidence for the public 2025 retrospective deck",
  company: "ASA DataFest Public Demo",
});

const OUT = path.join(__dirname, "story_appendix.pptx");
const charts = {
  heatmap: path.join(__dirname, "..", "retrospective_2025", "charts", "sector_recovery_heatmap.png"),
  quality: path.join(__dirname, "..", "retrospective_2025", "charts", "class_a_shift_finance_legal.png"),
  submarkets: path.join(__dirname, "..", "retrospective_2025", "charts", "top_recovery_submarkets.png"),
};

{
  const slide = deck.addSlide();
  applyBase(slide, "Appendix: full sector-by-market recovery map", "BACKUP EVIDENCE", 1);
  addImageCard(slide, charts.heatmap, 0.72, 1.42, 8.28, 5.55, "Recovery index by sector and market");
  addCallout(
    slide,
    9.2,
    1.58,
    3.1,
    1.55,
    "Use in Q&A",
    "Show this if a judge asks whether the pattern is broader than the Manhattan and San Francisco contrast.",
    COLORS.white
  );
  addCallout(
    slide,
    9.2,
    3.58,
    3.1,
    1.55,
    "What it supports",
    "The sorting pattern appears across more than one market and across more than one premium sector.",
    COLORS.white
  );
  finalizeSlide(slide, deck);
}

{
  const slide = deck.addSlide();
  applyBase(slide, "Appendix: premium-space shift", "BACKUP EVIDENCE", 2, COLORS.cobalt);
  addImageCard(slide, charts.quality, 0.72, 1.42, 8.25, 5.55, "Class A shift in finance and legal");
  addBullets(
    slide,
    [
      "This is the clearest support for the flight-to-quality claim.",
      "A weak broad market can still contain strong premium-building demand.",
    ],
    9.18,
    1.9,
    3.0,
    1.8,
    12
  );
  addCallout(
    slide,
    9.18,
    4.2,
    3.0,
    1.4,
    "Use in Q&A",
    "Bring this up when judges ask whether recovery was about quality, not just sector.",
    COLORS.white
  );
  finalizeSlide(slide, deck);
}

{
  const slide = deck.addSlide();
  applyBase(slide, "Appendix: submarket clustering", "BACKUP EVIDENCE", 3);
  addImageCard(slide, charts.submarkets, 0.72, 1.42, 8.25, 5.55, "Top submarket clusters");
  addCallout(
    slide,
    9.18,
    1.62,
    3.0,
    1.55,
    "Why it matters",
    "Citywide averages hide where the real leasing strength was concentrated.",
    COLORS.white
  );
  addCallout(
    slide,
    9.18,
    3.62,
    3.0,
    1.55,
    "Use in Q&A",
    "This is the backup answer for why the recommendation should get more local than one city KPI.",
    COLORS.white
  );
  finalizeSlide(slide, deck);
}

{
  const slide = deck.addSlide();
  applyBase(slide, "Appendix: where outside public data can strengthen the story", "NEXT STEP", 4, COLORS.navy);
  addBullets(
    slide,
    [
      "BLS for local labor-market explanation",
      "ACS or Census for commute and talent-pool context",
      "BEA or FRED for macro and regional conditions",
      "Local open data for neighborhood-specific context",
    ],
    0.8,
    1.8,
    5.1,
    2.6,
    13
  );
  addCallout(
    slide,
    0.8,
    4.95,
    5.1,
    1.25,
    "Guardrail",
    "Outside data should sharpen one existing claim, not create a second unrelated story.",
    COLORS.mint
  );
  addCallout(
    slide,
    6.3,
    1.82,
    5.45,
    1.45,
    "Best use",
    "Pair one market-specific recovery pattern with one clean context signal and show why the recommendation changes.",
    COLORS.white
  );
  addCallout(
    slide,
    6.3,
    3.7,
    5.45,
    1.45,
    "What not to do",
    "Do not widen scope just because the public data exists. The outside-data layer should stay subordinate to the main story.",
    COLORS.white
  );
  finalizeSlide(slide, deck);
}

deck.writeFile({ fileName: OUT }).then(() => {
  console.log(`Wrote ${OUT}`);
});
