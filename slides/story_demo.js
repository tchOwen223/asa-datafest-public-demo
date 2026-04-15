"use strict";

const fs = require("fs");
const path = require("path");
const {
  COLORS,
  createDeck,
  applyBase,
  addChip,
  addCallout,
  addBullets,
  addImageCard,
  finalizeSlide,
} = require("./presentation_theme");

const deck = createDeck({
  title: "2025 DataFest Public Demo",
  subject: "Judge-facing rehearsal deck built from the 2025 public bundle",
  company: "ASA DataFest Public Demo",
});

const OUT = path.join(__dirname, "story_demo.pptx");
const heroPath = path.join(__dirname, "asset_lab", "market_sorting_hero.png");
const charts = {
  contrast: path.join(__dirname, "..", "retrospective_2025", "charts", "manhattan_vs_san_francisco.png"),
  heatmap: path.join(__dirname, "..", "retrospective_2025", "charts", "sector_recovery_heatmap.png"),
  quality: path.join(__dirname, "..", "retrospective_2025", "charts", "class_a_shift_finance_legal.png"),
  submarkets: path.join(__dirname, "..", "retrospective_2025", "charts", "top_recovery_submarkets.png"),
  hero: fs.existsSync(heroPath)
    ? heroPath
    : path.join(__dirname, "..", "retrospective_2025", "charts", "sector_recovery_heatmap.png"),
};

{
  const slide = deck.addSlide();
  slide.background = { color: COLORS.sand };
  slide.addShape("rect", {
    x: 7.8,
    y: 0,
    w: 5.533,
    h: 7.5,
    line: { color: COLORS.sky, transparency: 100 },
    fill: { color: COLORS.sky },
  });
  slide.addText("Occupancy is not destiny.", {
    x: 0.74,
    y: 1.0,
    w: 5.8,
    h: 0.9,
    fontFace: "Aptos Display",
    fontSize: 28,
    bold: true,
    color: COLORS.ink,
    margin: 0,
  });
  slide.addText(
    "Sector mix and premium-space preference explained leasing outcomes better than swipe occupancy alone.",
    {
      x: 0.74,
      y: 2.1,
      w: 6.0,
      h: 1.0,
      fontFace: "Aptos",
      fontSize: 16,
      color: COLORS.slate,
      margin: 0,
    }
  );
  addChip(slide, "Public 2025 bundle", 0.8, 3.35, 1.85, COLORS.mint);
  addChip(slide, "3-slide cut path", 2.85, 3.35, 1.85, COLORS.gold);
  addChip(slide, "5-slide full demo", 4.9, 3.35, 1.85, COLORS.rose);
  addCallout(
    slide,
    8.18,
    1.0,
    4.25,
    1.5,
    "What this deck proves",
    "Weak broad occupancy did not prevent selective leasing recovery in premium sectors and neighborhoods.",
    COLORS.white
  );
  addCallout(
    slide,
    8.18,
    2.9,
    4.25,
    1.65,
    "How to use it",
    "Treat this as a rehearsal story and a template for turning a messy bundle into a recommendation.",
    COLORS.white
  );
  addCallout(
    slide,
    8.18,
    4.95,
    4.25,
    1.45,
    "One-line advice",
    "Do not give one generic office-market recommendation when the real signal is sorting by sector and location.",
    COLORS.mint
  );
  slide.addText("01", {
    x: 12.1,
    y: 7.03,
    w: 0.5,
    h: 0.15,
    fontFace: "Aptos",
    fontSize: 10,
    color: COLORS.slate,
    align: "right",
    margin: 0,
  });
  finalizeSlide(slide, deck);
}

{
  const slide = deck.addSlide();
  applyBase(slide, "Two weak-occupancy markets produced very different leasing outcomes", "CORE CONTRAST", 2);
  addBullets(
    slide,
    [
      "Manhattan finance recovered to 1.40x pre-COVID large-lease square footage, and legal to 1.43x.",
      "San Francisco tech recovered to only 0.83x while availability expanded by 25.9 percentage points.",
      "That is why occupancy works as context, not as the whole recommendation engine.",
    ],
    0.75,
    1.55,
    4.65,
    2.4,
    12
  );
  addCallout(
    slide,
    0.76,
    4.28,
    4.6,
    1.65,
    "Why this slide matters",
    "It breaks the intuitive but incomplete story that weak office usage must imply uniformly weak leasing demand.",
    COLORS.white
  );
  addImageCard(slide, charts.contrast, 5.7, 1.42, 6.68, 5.45, "Manhattan vs San Francisco");
  finalizeSlide(slide, deck);
}

{
  const slide = deck.addSlide();
  applyBase(slide, "The real mechanism was market sorting, not one rebound curve", "SECTOR SORTING", 3, COLORS.cobalt);
  addImageCard(slide, charts.hero, 0.74, 1.42, 7.18, 5.1, "Recovery pattern across sectors and markets");
  addCallout(
    slide,
    8.2,
    1.45,
    4.18,
    1.45,
    "What changed",
    "Finance and legal often rebounded more strongly than tech, and not in the same cities.",
    COLORS.white
  );
  addCallout(
    slide,
    8.2,
    3.15,
    4.18,
    1.55,
    "What to say",
    "The defensible claim is selective recommitment into premium pockets, not a universal return-to-office story.",
    COLORS.white
  );
  addCallout(
    slide,
    8.2,
    5.05,
    4.18,
    1.2,
    "Bridge to recommendation",
    "Once you see the sorting pattern, the client playbook becomes a market-by-sector decision.",
    COLORS.mint
  );
  finalizeSlide(slide, deck);
}

{
  const slide = deck.addSlide();
  applyBase(slide, "The opportunity becomes more actionable when you localize it", "QUALITY + LOCATION", 4);
  addImageCard(slide, charts.quality, 0.74, 1.45, 6.1, 5.35, "Premium-space shift");
  addImageCard(slide, charts.submarkets, 6.95, 1.45, 5.65, 5.35, "Submarket clusters");
  addCallout(
    slide,
    0.8,
    6.95,
    5.7,
    0.52,
    "Takeaway",
    "A weak citywide market can still contain strong trophy-asset demand.",
    COLORS.white
  );
  addCallout(
    slide,
    6.98,
    6.95,
    5.1,
    0.52,
    "Takeaway",
    "Advisory value lives in target neighborhoods, not just in city averages.",
    COLORS.white
  );
  finalizeSlide(slide, deck);
}

{
  const slide = deck.addSlide();
  applyBase(slide, "Recommendation: match the playbook to the market-sector pattern", "CLIENT PLAYBOOK", 5, COLORS.navy);
  addCallout(
    slide,
    0.76,
    1.55,
    3.92,
    4.9,
    "Recommit to premium Class A supply",
    "Use when sector recovery is strong and premium demand is visible. Best fit for prestige-sensitive finance and legal tenants in resilient gateway pockets.",
    COLORS.mint
  );
  addCallout(
    slide,
    4.72,
    1.55,
    3.92,
    4.9,
    "Selective expansion and negotiate hard",
    "Use when demand exists but looks uneven. Stay targeted, favor flexible terms, and hold a high proof bar for large commitments.",
    COLORS.gold
  );
  addCallout(
    slide,
    8.68,
    1.55,
    3.92,
    4.9,
    "Treat as a tenant-leverage market",
    "Use when weak recovery meets rising availability. Lean into bargaining power, shorter commitments, and selective timing.",
    COLORS.rose
  );
  finalizeSlide(slide, deck);
}

deck.writeFile({ fileName: OUT }).then(() => {
  console.log(`Wrote ${OUT}`);
});
