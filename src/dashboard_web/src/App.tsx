import {
  createEvent,
  createInitialState,
  createMachine,
  DemoEvent,
  DemoState,
  finishMachine,
  Machine,
  MachineStatus,
  MachineType,
  nextMachineSequence,
  pauseMachine,
  resetMachine,
  simulateError,
  startMachine,
  tickMachine,
} from "./demo/state";
import { clear, button, el } from "./demo/render";
import { loadDemoState, prependEvent, saveDemoState } from "./demo/storage";

type DemoTab = "dashboard" | "machines" | "history";

const TICK_MS = 1000;

export class DemoApp {
  private state: DemoState;
  private activeTab: DemoTab = "dashboard";
  private intervalId: number | undefined;

  constructor(private readonly root: HTMLElement) {
    this.state = loadDemoState();
  }

  start(): void {
    this.render();
    this.intervalId = window.setInterval(() => this.tick(), TICK_MS);
  }

  stop(): void {
    if (this.intervalId !== undefined) {
      window.clearInterval(this.intervalId);
    }
  }

  private render(): void {
    clear(this.root);
    this.root.append(
      el("div", {
        className: "dashboard-shell",
        children: [
          this.renderNav(),
          el("main", {
            className: "main-col demo-main",
            children: [
              this.renderSummary(),
              this.renderTabActions(),
              this.renderActiveTab(),
            ],
          }),
          this.renderAlerts(),
        ],
      }),
    );
  }

  private renderNav(): HTMLElement {
    const navItems: Array<[DemoTab, string]> = [
      ["dashboard", "Dashboard"],
      ["machines", "Maquinas"],
      ["history", "Historial"],
    ];

    return el("aside", {
      className: "nav-col",
      children: [
        el("h1", { className: "brand", text: "Refineria RBB" }),
        el("p", { className: "brand-sub", text: "Demo Lab IoT" }),
        el("div", {
          className: "tab-list",
          children: navItems.map(([tab, label]) =>
            button(label, `tab-button ${this.activeTab === tab ? "active" : ""}`, () => {
              this.activeTab = tab;
              this.render();
            }),
          ),
        }),
      ],
    });
  }

  private renderSummary(): HTMLElement {
    const distillers = this.state.machines.filter((machine) => machine.type === "distiller").length;
    const densimeters = this.state.machines.filter((machine) => machine.type === "densimeter").length;
    const active = this.state.machines.filter((machine) =>
      machine.status === "running" || machine.status === "warning",
    ).length;
    const alerts = this.state.machines.filter((machine) =>
      machine.status === "warning" || machine.status === "error",
    ).length;

    return el("header", {
      className: "kpi-row",
      children: [
        this.kpiCard("Destiladores", distillers, "Simulados"),
        this.kpiCard("Densimetros", densimeters, "Simulados"),
        this.kpiCard("Maquinas activas", active, "Pruebas en curso"),
        this.kpiCard("Alertas demo", alerts, alerts > 0 ? "Revisar eventos" : "Sin alertas"),
      ],
    });
  }

  private renderTabActions(): HTMLElement {
    return el("section", {
      className: "toolbar",
      children: [
        button("Agregar destilador", "primary-button", () => this.addMachine("distiller")),
        button("Agregar densimetro", "primary-button", () => this.addMachine("densimeter")),
        button("Reiniciar demo", "secondary-button", () => this.resetDemo()),
      ],
    });
  }

  private renderActiveTab(): HTMLElement {
    if (this.activeTab === "history") {
      return this.renderHistory();
    }

    if (this.activeTab === "machines") {
      return this.renderMachines();
    }

    return el("section", {
      className: "demo-grid",
      children: [
        this.renderMachines(),
        this.renderHistory(true),
      ],
    });
  }

  private renderMachines(): HTMLElement {
    if (this.state.machines.length === 0) {
      return el("section", {
        className: "empty-panel",
        text: "No hay maquinas simuladas.",
      });
    }

    return el("section", {
      className: "machine-grid",
      children: this.state.machines.map((machine) => this.renderMachineCard(machine)),
    });
  }

  private renderMachineCard(machine: Machine): HTMLElement {
    const canStart = machine.status === "idle" || machine.status === "paused" || machine.status === "completed";
    const canPause = machine.status === "running" || machine.status === "warning";
    const canFinish = machine.status === "running" || machine.status === "warning" || machine.status === "paused";

    return el("article", {
      className: `machine-card status-${machine.status}`,
      children: [
        el("div", {
          className: "machine-card-head",
          children: [
            el("div", {
              children: [
                el("p", { className: "machine-type", text: machine.type === "distiller" ? "Destilador" : "Densimetro" }),
                el("h2", { className: "machine-name", text: machine.name }),
              ],
            }),
            el("span", { className: "status-pill", text: statusLabel(machine.status) }),
          ],
        }),
        this.renderMachineReadings(machine),
        this.renderProgress(machine.values.progress),
        el("p", { className: "machine-result", text: machine.result }),
        el("div", {
          className: "machine-actions",
          children: [
            button("Iniciar", "small-button", () => this.startMachine(machine.id), !canStart),
            button("Pausar", "small-button", () => this.pauseMachine(machine.id), !canPause),
            button("Finalizar", "small-button", () => this.finishMachine(machine.id), !canFinish),
            button("Reiniciar", "small-button", () => this.resetMachine(machine.id)),
            button("Error", "danger-button", () => this.simulateError(machine.id)),
          ],
        }),
      ],
    });
  }

  private renderMachineReadings(machine: Machine): HTMLElement {
    const readings = [
      ["Muestra", machine.values.sampleId ?? "-"],
      ["Temperatura", `${machine.values.temperature.toFixed(1)} C`],
    ];

    if (machine.type === "distiller") {
      readings.push(["Presion", `${machine.values.pressure?.toFixed(2) ?? "-"} bar`]);
    } else {
      readings.push(["Densidad", `${machine.values.density?.toFixed(4) ?? "-"} g/cm3`]);
    }

    return el("dl", {
      className: "reading-list",
      children: readings.flatMap(([label, value]) => [
        el("dt", { text: label }),
        el("dd", { text: value }),
      ]),
    });
  }

  private renderProgress(progress: number): HTMLElement {
    return el("div", {
      className: "progress-shell",
      children: [
        el("div", {
          className: "progress-bar",
          attrs: { style: `width: ${Math.round(progress)}%` },
        }),
        el("span", { className: "progress-label", text: `${Math.round(progress)}%` }),
      ],
    });
  }

  private renderHistory(compact = false): HTMLElement {
    const events = compact ? this.state.events.slice(0, 6) : this.state.events;
    return el("section", {
      className: "history-panel",
      children: [
        el("div", {
          className: "section-head",
          children: [
            el("h2", { text: compact ? "Eventos recientes" : "Historial / Eventos" }),
            el("p", { text: `${this.state.events.length} eventos guardados localmente` }),
          ],
        }),
        el("div", {
          className: "event-list",
          children: events.map((event) => this.renderEvent(event)),
        }),
      ],
    });
  }

  private renderEvent(event: DemoEvent): HTMLElement {
    return el("article", {
      className: `event-row event-${event.eventType}`,
      children: [
        el("time", { text: formatTime(event.timestamp) }),
        el("strong", { text: event.machineName }),
        el("span", { className: "event-type", text: eventLabel(event.eventType) }),
        el("p", { text: event.description }),
      ],
    });
  }

  private renderAlerts(): HTMLElement {
    const activeAlerts = this.state.machines.filter((machine) =>
      machine.status === "warning" || machine.status === "error",
    );

    return el("aside", {
      className: "alarm-col",
      children: [
        el("h2", { text: "Alertas simuladas" }),
        ...(
          activeAlerts.length > 0
            ? activeAlerts.map((machine) =>
              el("div", {
                className: `alarm-card ${machine.status === "error" ? "p1" : "p2"}`,
                text: `${machine.status === "error" ? "Error" : "Advertencia"} - ${machine.name}`,
              }),
            )
            : [el("div", { className: "alarm-card p3", text: "Sin alertas activas" })]
        ),
      ],
    });
  }

  private kpiCard(title: string, value: string | number, trend: string): HTMLElement {
    return el("article", {
      className: "kpi-card",
      children: [
        el("p", { className: "kpi-title", text: title }),
        el("p", { className: "kpi-value", text: value }),
        el("p", { className: "kpi-trend", text: trend }),
      ],
    });
  }

  private addMachine(type: MachineType): void {
    const machine = createMachine(type, nextMachineSequence(this.state.machines, type));
    this.state = {
      machines: [...this.state.machines, machine],
      events: prependEvent(
        this.state.events,
        createEvent(machine, "machine_created", `${machine.name} agregado a la demo.`),
      ),
    };
    this.persistAndRender();
  }

  private startMachine(machineId: string): void {
    this.updateMachine(machineId, startMachine, "test_started", "Prueba iniciada manualmente.");
  }

  private pauseMachine(machineId: string): void {
    this.updateMachine(machineId, pauseMachine, "test_paused", "Prueba pausada por el operador.");
  }

  private finishMachine(machineId: string): void {
    this.updateMachine(machineId, finishMachine, "test_completed", "Prueba finalizada manualmente.");
  }

  private resetMachine(machineId: string): void {
    this.updateMachine(machineId, resetMachine, "simulation_reset", "Maquina reiniciada.");
  }

  private simulateError(machineId: string): void {
    this.updateMachine(machineId, simulateError, "error_simulated", "Error simulado desde la demo.");
  }

  private updateMachine(
    machineId: string,
    update: (machine: Machine) => Machine,
    eventType: DemoEvent["eventType"],
    description: string,
  ): void {
    const original = this.state.machines.find((machine) => machine.id === machineId);
    if (!original) {
      return;
    }
    const updated = update(original);
    this.state = {
      machines: this.state.machines.map((machine) => machine.id === machineId ? updated : machine),
      events: prependEvent(this.state.events, createEvent(updated, eventType, description)),
    };
    this.persistAndRender();
  }

  private resetDemo(): void {
    this.state = createInitialState();
    this.activeTab = "dashboard";
    this.persistAndRender();
  }

  private tick(): void {
    let changed = false;
    const events: DemoEvent[] = [];
    const machines = this.state.machines.map((machine) => {
      if (machine.status !== "running" && machine.status !== "warning") {
        return machine;
      }

      const ticked = tickMachine(machine);
      changed = true;
      events.push(createEvent(ticked.machine, ticked.eventType, ticked.description));
      return ticked.machine;
    });

    if (!changed) {
      return;
    }

    this.state = {
      machines,
      events: events.reduce((current, event) => prependEvent(current, event), this.state.events),
    };
    this.persistAndRender();
  }

  private persistAndRender(): void {
    saveDemoState(this.state);
    this.render();
  }
}

export default function mountDemoApp(root: HTMLElement): DemoApp {
  const app = new DemoApp(root);
  app.start();
  return app;
}

function statusLabel(status: MachineStatus): string {
  const labels: Record<MachineStatus, string> = {
    idle: "Activo",
    running: "En prueba",
    paused: "Pausado",
    completed: "Finalizado",
    warning: "Advertencia",
    error: "Error",
  };
  return labels[status];
}

function eventLabel(eventType: DemoEvent["eventType"]): string {
  const labels: Record<DemoEvent["eventType"], string> = {
    machine_created: "Maquina creada",
    test_started: "Prueba iniciada",
    value_updated: "Valor actualizado",
    warning_detected: "Advertencia",
    test_paused: "Prueba pausada",
    test_completed: "Prueba finalizada",
    simulation_reset: "Reinicio",
    error_simulated: "Error simulado",
  };
  return labels[eventType];
}

function formatTime(timestamp: string): string {
  return new Intl.DateTimeFormat("es-AR", {
    dateStyle: "short",
    timeStyle: "medium",
  }).format(new Date(timestamp));
}
