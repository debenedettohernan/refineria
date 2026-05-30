import { GaugePanel } from "./components/GaugePanel";
import { KpiCard } from "./components/KpiCard";
import { TrendChart } from "./components/TrendChart";

export default function App(): string {
  const kpis = [
    KpiCard("Estado Equipo", "ONLINE", "99.8% disponibilidad"),
    KpiCard("Velocidad", "4.7 mL/min", "Dentro de banda"),
    KpiCard("IBP Corrida", "12.4 min", "Objetivo < 15"),
    KpiCard("Residuo", "1.6%", "Normal"),
  ].join("");

  return `
    <div class="dashboard-shell">
      <aside class="nav-col">
        <h1 class="brand">Refineria RBB</h1>
        <p class="brand-sub">Lab IoT Monitor</p>
        <ul class="nav-list">
          <li>Corrida actual</li>
          <li>Historico 90 dias</li>
          <li>Alarmas</li>
          <li>Calidad</li>
        </ul>
      </aside>

      <main class="main-col">
        <header class="kpi-row">${kpis}</header>
        <section class="gauge-row">
          ${GaugePanel("Temp. Condensador", "42.8 C")}
          ${GaugePanel("Temp. Recibidor", "35.1 C")}
        </section>
        <section class="trends-row">
          ${TrendChart("Velocidad de destilacion")}
          ${TrendChart("IBP y punto final")}
        </section>
      </main>

      <aside class="alarm-col">
        <h2>Alarmas activas</h2>
        <div class="alarm-card p1">P1 - max_temp_alarm</div>
        <div class="alarm-card p2">P2 - norm_deviation</div>
        <div class="alarm-card p3">P3 - aviso mantenimiento</div>
      </aside>
    </div>
  `;
}
