export type MachineType = "distiller" | "densimeter";
export type MachineStatus =
  | "idle"
  | "running"
  | "paused"
  | "completed"
  | "warning"
  | "error";

export type EventType =
  | "machine_created"
  | "test_started"
  | "value_updated"
  | "warning_detected"
  | "test_paused"
  | "test_completed"
  | "simulation_reset"
  | "error_simulated";

export type MachineValues = {
  temperature: number;
  pressure?: number;
  density?: number;
  progress: number;
  sampleId?: string;
};

export type Machine = {
  id: string;
  name: string;
  type: MachineType;
  status: MachineStatus;
  values: MachineValues;
  result: string;
  createdAt: string;
  updatedAt: string;
};

export type DemoEvent = {
  id: string;
  timestamp: string;
  machineId: string;
  machineName: string;
  machineType: MachineType;
  eventType: EventType;
  description: string;
};

export type DemoState = {
  machines: Machine[];
  events: DemoEvent[];
};

export function createInitialState(): DemoState {
  const now = new Date().toISOString();
  const distiller = createMachine("distiller", 1, now);
  const densimeter = createMachine("densimeter", 1, now);

  return {
    machines: [distiller, densimeter],
    events: [
      createEvent(distiller, "machine_created", "Destilador inicial listo para demostracion.", now),
      createEvent(densimeter, "machine_created", "Densimetro inicial listo para demostracion.", now),
    ],
  };
}

export function createMachine(
  type: MachineType,
  sequence: number,
  timestamp = new Date().toISOString(),
): Machine {
  const prefix = type === "distiller" ? "DEST" : "DENS";
  const name = type === "distiller" ? `Destilador ${sequence}` : `Densimetro ${sequence}`;

  return {
    id: `${prefix}-${String(sequence).padStart(2, "0")}`,
    name,
    type,
    status: "idle",
    values: initialValues(type, sequence),
    result: "Sin prueba ejecutada",
    createdAt: timestamp,
    updatedAt: timestamp,
  };
}

export function createEvent(
  machine: Machine,
  eventType: EventType,
  description: string,
  timestamp = new Date().toISOString(),
): DemoEvent {
  return {
    id: `${timestamp}-${machine.id}-${eventType}-${Math.random().toString(16).slice(2)}`,
    timestamp,
    machineId: machine.id,
    machineName: machine.name,
    machineType: machine.type,
    eventType,
    description,
  };
}

export function nextMachineSequence(machines: Machine[], type: MachineType): number {
  return machines.filter((machine) => machine.type === type).length + 1;
}

export function startMachine(machine: Machine): Machine {
  const shouldReset = machine.status === "completed" || machine.status === "error";
  return {
    ...machine,
    status: "running",
    result: "Prueba en curso",
    values: shouldReset ? initialValues(machine.type, machineIndex(machine.id)) : machine.values,
    updatedAt: new Date().toISOString(),
  };
}

export function pauseMachine(machine: Machine): Machine {
  return {
    ...machine,
    status: "paused",
    updatedAt: new Date().toISOString(),
  };
}

export function finishMachine(machine: Machine): Machine {
  return {
    ...machine,
    status: "completed",
    values: {
      ...machine.values,
      progress: 100,
    },
    result: finalResult(machine),
    updatedAt: new Date().toISOString(),
  };
}

export function resetMachine(machine: Machine): Machine {
  return {
    ...machine,
    status: "idle",
    values: initialValues(machine.type, machineIndex(machine.id)),
    result: "Sin prueba ejecutada",
    updatedAt: new Date().toISOString(),
  };
}

export function simulateError(machine: Machine): Machine {
  return {
    ...machine,
    status: "error",
    result: "Error simulado: requiere revision del operador",
    updatedAt: new Date().toISOString(),
  };
}

export function tickMachine(machine: Machine): { machine: Machine; eventType: EventType; description: string } {
  const active = machine.status === "running" || machine.status === "warning";
  if (!active) {
    return { machine, eventType: "value_updated", description: "Sin cambios." };
  }

  const progress = Math.min(100, machine.values.progress + 7 + Math.random() * 8);
  const updated = machine.type === "distiller"
    ? tickDistiller(machine, progress)
    : tickDensimeter(machine, progress);

  if (progress >= 100) {
    const completed = finishMachine(updated);
    return {
      machine: completed,
      eventType: "test_completed",
      description: completed.result,
    };
  }

  if (updated.status === "warning") {
    return {
      machine: updated,
      eventType: "warning_detected",
      description: warningDescription(updated),
    };
  }

  return {
    machine: updated,
    eventType: "value_updated",
    description: readingDescription(updated),
  };
}

function initialValues(type: MachineType, sequence: number): MachineValues {
  if (type === "distiller") {
    return {
      temperature: 34,
      pressure: 1.01,
      progress: 0,
      sampleId: `M-${String(sequence).padStart(3, "0")}`,
    };
  }

  return {
    temperature: 20,
    density: 0.820,
    progress: 0,
    sampleId: `D-${String(sequence).padStart(3, "0")}`,
  };
}

function tickDistiller(machine: Machine, progress: number): Machine {
  const temperature = 35 + progress * 0.55 + Math.random() * 2.4;
  const pressure = 1.0 + progress * 0.003 + Math.random() * 0.03;
  const status: MachineStatus = temperature > 86 ? "warning" : "running";

  return {
    ...machine,
    status,
    values: {
      ...machine.values,
      temperature,
      pressure,
      progress,
    },
    result: status === "warning" ? "Advertencia: temperatura alta" : "Prueba en curso",
    updatedAt: new Date().toISOString(),
  };
}

function tickDensimeter(machine: Machine, progress: number): Machine {
  const temperature = 20 + Math.sin(progress / 18) * 1.6 + Math.random() * 0.4;
  const density = 0.820 + Math.sin(progress / 22) * 0.018 + Math.random() * 0.006;
  const status: MachineStatus = density > 0.842 ? "warning" : "running";

  return {
    ...machine,
    status,
    values: {
      ...machine.values,
      temperature,
      density,
      progress,
    },
    result: status === "warning" ? "Advertencia: densidad fuera de banda" : "Prueba en curso",
    updatedAt: new Date().toISOString(),
  };
}

function finalResult(machine: Machine): string {
  if (machine.type === "distiller") {
    return machine.status === "warning"
      ? "Finalizado con advertencia de temperatura"
      : "Finalizado: curva de destilacion estable";
  }

  return machine.status === "warning"
    ? "Finalizado con advertencia de densidad"
    : "Finalizado: densidad dentro de rango";
}

function readingDescription(machine: Machine): string {
  if (machine.type === "distiller") {
    return `Temp ${machine.values.temperature.toFixed(1)} C, presion ${machine.values.pressure?.toFixed(2)} bar.`;
  }

  return `Densidad ${machine.values.density?.toFixed(4)} g/cm3, temp ${machine.values.temperature.toFixed(1)} C.`;
}

function warningDescription(machine: Machine): string {
  return machine.result;
}

function machineIndex(id: string): number {
  const numeric = Number(id.split("-")[1]);
  return Number.isFinite(numeric) ? numeric : 1;
}
