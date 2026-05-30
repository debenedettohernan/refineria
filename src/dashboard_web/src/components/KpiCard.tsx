export function KpiCard(title: string, value: string, trend: string): string {
  return `
    <article class="kpi-card">
      <p class="kpi-title">${title}</p>
      <p class="kpi-value">${value}</p>
      <p class="kpi-trend">${trend}</p>
    </article>
  `;
}
