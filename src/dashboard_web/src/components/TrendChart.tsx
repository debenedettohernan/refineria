export function TrendChart(title: string): string {
  return `
    <section class="trend-card">
      <p class="trend-title">${title}</p>
      <svg viewBox="0 0 100 30" class="trend-svg" preserveAspectRatio="none">
        <polyline points="0,20 10,12 20,18 30,10 40,16 50,8 60,14 70,9 80,17 90,11 100,15" />
      </svg>
    </section>
  `;
}
