#!/usr/bin/env node
/**
 * rough_fx.cjs — Hand-drawn sketchy SVG generator powered by rough-stuff/rough (Rough.js).
 * Usage: NODE_PATH=/home/antigravity/video-toolkit/node_modules node rough_fx.cjs <json_spec>
 * Returns raw SVG <path> elements with hand-drawn wobble + hachure shading (supports seed for line-boil!).
 */
const rough = require('roughjs');

function pathFromOps(drawable) {
  const gen = rough.generator();
  const paths = gen.toPaths(drawable);
  return paths
    .map(
      (p) =>
        `<path d="${p.d}" fill="${p.fill || 'none'}" stroke="${p.stroke || 'none'}" stroke-width="${p.strokeWidth || 2}" stroke-linecap="round" stroke-linejoin="round"/>`,
    )
    .join('');
}

if (require.main === module) {
  const raw = process.argv[2];
  if (!raw) {
    console.error('Usage: node rough_fx.cjs \'{"type":"rectangle","args":[10,10,200,100],"opts":{"roughness":1.4,"seed":1}}\'');
    process.exit(1);
  }
  const spec = JSON.parse(raw);
  const gen = rough.generator();
  const fn = gen[spec.type];
  if (typeof fn !== 'function') throw new Error(`Unknown rough shape: ${spec.type}`);
  const drawable = fn.apply(gen, [...(spec.args || []), spec.opts || {}]);
  process.stdout.write(pathFromOps(drawable));
}

module.exports = { pathFromOps };
