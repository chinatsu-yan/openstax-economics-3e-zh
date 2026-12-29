#!/usr/bin/env node
/**
 * Batch KaTeX math renderer for OpenStax Principles of Economics 3e (ZH).
 * Reads a JSON array from stdin: [{ id, tex, display }, ...]
 * Writes a JSON object to stdout: { [id]: { html, mathml, error } }
 */
'use strict';

const katex = require('katex');

let raw = '';
process.stdin.setEncoding('utf8');
process.stdin.on('data', (chunk) => {
  raw += chunk;
});

process.stdin.on('end', () => {
  let items;
  try {
    items = JSON.parse(raw || '[]');
  } catch (err) {
    process.stderr.write(`render_math.js: invalid JSON input: ${err.message}\n`);
    process.exit(1);
  }

  const out = {};
  for (const item of items) {
    const id = item.id;
    const tex = String(item.tex || '');
    const displayMode = Boolean(item.display);
    let html = '';
    let mathml = '';
    let error = null;

    try {
      html = katex.renderToString(tex, {
        displayMode,
        throwOnError: false,
        strict: false,
        trust: true,
        output: 'htmlAndMathml',
      });
    } catch (err) {
      error = err.message || String(err);
      html = `<span class="math-error">${escapeXml(tex)}</span>`;
    }

    try {
      mathml = katex.renderToString(tex, {
        displayMode,
        throwOnError: false,
        strict: false,
        trust: true,
        output: 'mathml',
      });
    } catch (err) {
      if (!error) error = err.message || String(err);
      mathml = `<span class="math-fallback">${escapeXml(tex)}</span>`;
    }

    out[id] = { html, mathml, error };
  }

  process.stdout.write(JSON.stringify(out));
});

function escapeXml(str) {
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}
