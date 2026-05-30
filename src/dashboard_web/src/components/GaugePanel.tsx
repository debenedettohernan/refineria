export function GaugePanel(label: string, value: string): string {
  return `
    <section class="gauge-panel">
      <p class="gauge-label">${label}</p>
      <div class="gauge-shell">
        <div class="gauge-arc"></div>
        <div class="gauge-needle"></div>
        <p class="gauge-value">${value}</p>
      </div>
    </section>
  `;
}
