#!/usr/bin/env node
/**
 * render_resvg.cjs — Ultra-fast Rust SVG->PNG renderer powered by @resvg/resvg-js (10-30x faster than Chrome).
 * Usage: NODE_PATH=/home/antigravity/video-toolkit/node_modules node render_resvg.cjs art/man.json
 */
const fs = require('fs');
const path = require('path');
const { Resvg } = require('@resvg/resvg-js');

const FONT_CANDIDATES = [
  '/usr/share/fonts/truetype/noto/NotoSansThai-Black.ttf',
  '/usr/share/fonts/truetype/noto/NotoSansThai-Bold.ttf',
  '/usr/share/fonts/truetype/noto/NotoSansThai-Regular.ttf',
  '/usr/share/fonts/truetype/noto/NotoSerifThai-Black.ttf',
  '/usr/share/fonts/truetype/noto/NotoSerifThai-Bold.ttf',
  '/usr/share/fonts/truetype/noto/NotoSerifThai-Regular.ttf',
  '/usr/share/fonts/truetype/noto/NotoSans-Black.ttf',
  '/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf',
  '/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf',
  '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
  '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
].filter((p) => fs.existsSync(p));

function extractSvg(htmlStr) {
  const idx = htmlStr.indexOf('<svg');
  if (idx === -1) throw new Error('No <svg> found in HTML');
  let svg = htmlStr.slice(idx);
  if (!/xmlns=/.test(svg.slice(0, 200))) {
    svg = svg.replace('<svg', '<svg xmlns="http://www.w3.org/2000/svg"');
  }
  // Map skill font aliases (NT/NTL -> Noto Sans Thai, NS/NSL -> Noto Serif Thai) for resvg TTF matching
  svg = svg
    .replace(/font-family="NT,\s*NTL[^"]*"/g, 'font-family="Noto Sans Thai, Noto Sans, DejaVu Sans"')
    .replace(/font-family="NS,\s*NSL[^"]*"/g, 'font-family="Noto Serif Thai, Noto Sans Thai, DejaVu Sans"');
  return svg;
}

const manPath = process.argv[2];
if (!manPath) {
  console.error('Usage: node render_resvg.cjs <art/man.json>');
  process.exit(1);
}

const t0 = Date.now();
const man = JSON.parse(fs.readFileSync(manPath, 'utf8'));
for (const m of man) {
  const html = fs.readFileSync(m.html, 'utf8');
  const svg = extractSvg(html);
  const resvg = new Resvg(svg, {
    fitTo: { mode: 'width', value: Math.round(m.w * m.scale) },
    font: {
      fontFiles: FONT_CANDIDATES,
      loadSystemFonts: false,
      defaultFontFamily: 'Noto Sans Thai',
    },
  });
  const pngData = resvg.render();
  fs.writeFileSync(m.png, pngData.asPng());
}
const dt = ((Date.now() - t0) / 1000).toFixed(2);
console.log(`[resvg-js] rendered ${man.length} PNGs in ${dt}s (${FONT_CANDIDATES.length} TTF fonts)`);
