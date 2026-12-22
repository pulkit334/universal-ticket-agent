#!/usr/bin/env node
import { cpSync, existsSync, mkdirSync, rmSync } from "node:fs";
import { homedir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = dirname(fileURLToPath(import.meta.url));
const pkgRoot = resolve(__dirname, "..");

const args = new Set(process.argv.slice(2));
const wantsHelp = args.has("--help") || args.has("-h");
const dryRun = args.has("--dry-run");
const force = args.has("--force");
const isGlobal = args.has("--global") || args.has("-g");

if (wantsHelp) {
  console.log(`universal-ticket-agent — One-command installer

Usage:
  npx github:pulkit334/universal-ticket-agent [options]

Options:
  --global, -g   Install into your user home (~/.agents/plugins/)
  --force        Overwrite an existing installation
  --dry-run      Show what would be copied without changing files
  --help, -h     Show this help message

Works with Google Antigravity and any agent runtime supporting .agents/plugins/.`);
  process.exit(0);
}

const targetBase = isGlobal ? homedir() : process.cwd();
const pluginSrc = join(pkgRoot, ".agents", "plugins", "universal-ticket-agent");
const schemaSrc = join(pkgRoot, "schemas", "ticket_result.schema.json");

const pluginDest = join(targetBase, ".agents", "plugins", "universal-ticket-agent");
const schemaDestDir = join(targetBase, "schemas");
const schemaDest = join(schemaDestDir, "ticket_result.schema.json");

if (!existsSync(pluginSrc)) {
  console.error("Error: Plugin source folder not found inside package.");
  process.exit(1);
}

if (dryRun) {
  console.log("[dry-run] Would copy:");
  console.log(`  plugin -> ${pluginDest}`);
  console.log(`  schema -> ${schemaDest}`);
  if (existsSync(pluginDest) && !force) {
    console.log("[dry-run] Note: destination already exists (pass --force to replace).");
  }
  process.exit(0);
}

if (existsSync(pluginDest)) {
  if (!force) {
    console.error(`Already installed at ${pluginDest}`);
    console.error("Re-run with --force to replace the existing copy.");
    process.exit(1);
  }
  rmSync(pluginDest, { recursive: true, force: true });
}

mkdirSync(dirname(pluginDest), { recursive: true });
cpSync(pluginSrc, pluginDest, { recursive: true });

if (existsSync(schemaSrc)) {
  mkdirSync(schemaDestDir, { recursive: true });
  cpSync(schemaSrc, schemaDest);
}

console.log(`Installed universal-ticket-agent (${isGlobal ? "global" : "workspace"}):`);
console.log(`  plugin -> ${pluginDest}`);
console.log(`  schema -> ${schemaDest}`);
console.log(`
Next 3 steps:
  1. Open ${targetBase} in your AI agent app.
  2. All safety rules (AGENTS.md) and 3 skills load automatically:
     - universal-ticket-finder (25+ platform playbooks)
     - parallel-agent-orchestrator (3-4 parallel browser agents)
     - split-route-arbitrage (same-vehicle split-ticket finder)
  3. Ask in plain English (route, date, pax count, budget).
     Log in on screen if prompted — checkout always stays manual.`);
