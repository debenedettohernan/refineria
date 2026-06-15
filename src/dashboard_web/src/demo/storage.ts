import { createInitialState, DemoEvent, DemoState } from "./state";

const STORAGE_KEY = "refineria-demo-state-v1";
const MAX_EVENTS = 250;

export function loadDemoState(): DemoState {
  const stored = localStorage.getItem(STORAGE_KEY);
  if (!stored) {
    return createInitialState();
  }

  try {
    const parsed = JSON.parse(stored) as DemoState;
    if (!Array.isArray(parsed.machines) || !Array.isArray(parsed.events)) {
      return createInitialState();
    }
    return {
      machines: parsed.machines,
      events: parsed.events.slice(0, MAX_EVENTS),
    };
  } catch {
    return createInitialState();
  }
}

export function saveDemoState(state: DemoState): void {
  const trimmed: DemoState = {
    machines: state.machines,
    events: state.events.slice(0, MAX_EVENTS),
  };
  localStorage.setItem(STORAGE_KEY, JSON.stringify(trimmed));
}

export function prependEvent(events: DemoEvent[], event: DemoEvent): DemoEvent[] {
  return [event, ...events].slice(0, MAX_EVENTS);
}
