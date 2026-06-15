import { readFileSync } from "node:fs";
import { join } from "node:path";

const base = process.cwd();
const app = readFileSync(join(base, "src", "App.tsx"), "utf8");
const main = readFileSync(join(base, "src", "main.tsx"), "utf8");
const storage = readFileSync(join(base, "src", "demo", "storage.ts"), "utf8");
const styles = readFileSync(join(base, "src", "styles.css"), "utf8");

const checks = [
  ["add distiller action", app.includes("Agregar destilador")],
  ["add densimeter action", app.includes("Agregar densimetro")],
  ["history view", app.includes("Historial / Eventos")],
  ["manual test controls", app.includes("Iniciar") && app.includes("Pausar") && app.includes("Finalizar")],
  ["safe app mount", !main.includes("innerHTML") && main.includes("mountDemoApp")],
  ["local storage persistence", storage.includes("localStorage")],
  ["machine cards", styles.includes(".machine-card") && styles.includes(".status-pill")],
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
