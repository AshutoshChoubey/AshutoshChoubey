#!/usr/bin/env node
import { execFileSync, spawnSync } from 'node:child_process';
import { mkdirSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import path from 'node:path';

const root = fileURLToPath(new URL('../../', import.meta.url));
const cli = 'visual-authenticity/toolkit/cli/bin/cli.js';
const defaults = ['previews/light.html', 'previews/dark.html', 'previews/inspect.html'];
const [command, ...args] = process.argv.slice(2);
if (command === 'status') {
  console.log({ root, cli, defaults });
  process.exit(0);
}
if (command !== 'detect') {
  console.log('Usage: node visual-authenticity/bin/engine.mjs detect [targets...] | status');
  process.exit(command === 'help' ? 0 : 1);
}
if (!args.length) execFileSync(process.execPath, ['scripts/render-preview.mjs'], { cwd: root });
const result = spawnSync(process.execPath, [cli, 'detect', '--json', ...(args.length ? args : defaults)], {
  cwd: root, encoding: 'utf8', maxBuffer: 64 * 1024 * 1024
});
if (result.error || ![0, 2].includes(result.status)) {
  throw result.error || new Error(result.stderr || 'Detector failed');
}
const issues = JSON.parse(result.stdout);
if (!Array.isArray(issues)) throw new Error('Expected a JSON array of findings');
for (const issue of issues) {
  if (issue.file) issue.file = path.relative(root, issue.file);
}
const output = process.env.VISUAL_AUDIT_OUTPUT || path.join(root, 'visual-authenticity/audit/DETECTION_RESULTS.json');
mkdirSync(path.dirname(output), { recursive: true });
writeFileSync(output, JSON.stringify(issues, null, 2), 'utf8');
console.log(`Visual Authenticity: ${issues.length} findings written to ${output}`);
