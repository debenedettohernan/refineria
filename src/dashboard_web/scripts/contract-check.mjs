import { readFileSync } from "node:fs";
import { join } from "node:path";

const base = process.cwd();
const app = readFileSync(join(base, "src", "App.tsx"), "utf8");
const styles = readFileSync(join(base, "src", "styles.css"), "utf8");

const checks = [
  ["kpi count", (app.match(/KpiCard\(/g) || []).length >= 4],
  ["gauge count", (app.match(/GaugePanel\(/g) || []).length >= 2],
  ["alarm panel", app.includes("Alarmas activas")],
  ["trend views", app.includes("Velocidad de destilacion") && app.includes("IBP y punto final")],
  ["dark yellow theme", styles.includes("--bg: #242629") && styles.includes("--accent: #f2be22")],
];

const failed = checks.filter(([, ok]) => !ok);
if (failed.length) {
  for (const [name] of failed) {
    console.error(`Contract check failed: ${name}`);
  }
  process.exit(1);
}

console.log("Contract checks passed.");
