"use strict";

const PptxGenJS = require("pptxgenjs");
const {
  warnIfSlideHasOverlaps,
  warnIfSlideElementsOutOfBounds,
} = require("./pptxgenjs_helpers/layout");

const COLORS = {
  ink: "11263F",
  navy: "173B6C",
  cobalt: "2F6FED",
  cyan: "C6EAFF",
  sky: "EEF8FF",
  sand: "F4EFE6",
  panel: "FFFDF8",
  mint: "D9F5E8",
  gold: "F5C96A",
  rose: "F6D7D7",
  slate: "5A6B85",
  line: "D5DFEA",
  white: "FFFFFF",
};

function createDeck(meta) {
  const pptx = new PptxGenJS();
  pptx.layout = "LAYOUT_WIDE";
  pptx.author = meta.author || "Codex";
  pptx.company = meta.company || "ASA DataFest Team OS";
  pptx.subject = meta.subject || "DataFest presentation";
  pptx.title = meta.title;
  pptx.lang = "en-US";
  pptx.theme = {
    headFontFace: "Aptos Display",
    bodyFontFace: "Aptos",
    lang: "en-US",
  };
  return pptx;
}

function applyBase(slide, title, kicker, page, sectionColor = COLORS.navy) {
  slide.background = { color: COLORS.sand };
  slide.addShape("rect", {
    x: 0,
    y: 0,
    w: 13.333,
    h: 0.54,
    line: { color: sectionColor, transparency: 100 },
    fill: { color: sectionColor },
  });
  slide.addText(kicker, {
    x: 0.55,
    y: 0.16,
    w: 3.0,
    h: 0.15,
    fontFace: "Aptos",
    fontSize: 10,
    bold: true,
    color: COLORS.cyan,
    margin: 0,
  });
  slide.addText(title, {
    x: 0.55,
    y: 0.8,
    w: 10.0,
    h: 0.5,
    fontFace: "Aptos Display",
    fontSize: 24,
    bold: true,
    color: COLORS.ink,
    margin: 0,
  });
  slide.addText(String(page).padStart(2, "0"), {
    x: 12.15,
    y: 7.03,
    w: 0.5,
    h: 0.15,
    fontFace: "Aptos",
    fontSize: 10,
    color: COLORS.slate,
    align: "right",
    margin: 0,
  });
}

function addChip(slide, text, x, y, w, fill, color = COLORS.ink) {
  slide.addShape("roundRect", {
    x,
    y,
    w,
    h: 0.34,
    rectRadius: 0.05,
    line: { color: fill, transparency: 100 },
    fill: { color: fill },
  });
  slide.addText(text, {
    x: x + 0.1,
    y: y + 0.08,
    w: w - 0.2,
    h: 0.14,
    fontFace: "Aptos",
    fontSize: 9,
    bold: true,
    color,
    align: "center",
    margin: 0,
  });
}

function addCallout(slide, x, y, w, h, title, body, fill = COLORS.panel) {
  slide.addShape("roundRect", {
    x,
    y,
    w,
    h,
    rectRadius: 0.05,
    line: { color: fill, transparency: 100 },
    fill: { color: fill },
  });
  slide.addText(title, {
    x: x + 0.2,
    y: y + 0.16,
    w: w - 0.4,
    h: 0.2,
    fontFace: "Aptos Display",
    fontSize: 14,
    bold: true,
    color: COLORS.ink,
    margin: 0,
  });
  slide.addText(body, {
    x: x + 0.2,
    y: y + 0.44,
    w: w - 0.4,
    h: h - 0.6,
    fontFace: "Aptos",
    fontSize: 11,
    color: COLORS.ink,
    margin: 0,
    valign: "top",
  });
}

function addBullets(slide, lines, x, y, w, h, fontSize = 13, color = COLORS.ink) {
  slide.addText(
    lines.map((line) => ({
      text: line,
      options: { bullet: { indent: 14 } },
    })),
    {
      x,
      y,
      w,
      h,
      fontFace: "Aptos",
      fontSize,
      color,
      margin: 0.06,
      breakLine: true,
      paraSpaceAfterPt: 9,
      valign: "top",
    }
  );
}

function addImageCard(slide, path, x, y, w, h, title = null) {
  slide.addShape("roundRect", {
    x,
    y,
    w,
    h,
    rectRadius: 0.04,
    line: { color: COLORS.line, width: 1 },
    fill: { color: COLORS.white },
  });
  if (title) {
    slide.addText(title, {
      x: x + 0.18,
      y: y + 0.14,
      w: w - 0.36,
      h: 0.16,
      fontFace: "Aptos",
      fontSize: 10,
      bold: true,
      color: COLORS.slate,
      margin: 0,
    });
  }
  slide.addImage({
    path,
    x: x + 0.16,
    y: title ? y + 0.4 : y + 0.16,
    w: w - 0.32,
    h: title ? h - 0.56 : h - 0.32,
  });
}

function addDivider(slide, x, y, w, color = COLORS.line) {
  slide.addShape("line", {
    x,
    y,
    w,
    h: 0,
    line: { color, width: 1.2 },
  });
}

function finalizeSlide(slide, pptx) {
  warnIfSlideHasOverlaps(slide, pptx, { muteContainment: true });
  warnIfSlideElementsOutOfBounds(slide, pptx);
}

module.exports = {
  COLORS,
  createDeck,
  applyBase,
  addChip,
  addCallout,
  addBullets,
  addImageCard,
  addDivider,
  finalizeSlide,
};
