type Child = HTMLElement | string | number | null | undefined;

export function el<K extends keyof HTMLElementTagNameMap>(
  tagName: K,
  options: {
    className?: string;
    text?: string | number;
    attrs?: Record<string, string>;
    children?: Child[];
  } = {},
): HTMLElementTagNameMap[K] {
  const node = document.createElement(tagName);

  if (options.className) {
    node.className = options.className;
  }

  if (options.text !== undefined) {
    node.textContent = String(options.text);
  }

  for (const [name, value] of Object.entries(options.attrs ?? {})) {
    node.setAttribute(name, value);
  }

  appendChildren(node, options.children ?? []);
  return node;
}

export function button(
  label: string,
  className: string,
  onClick: () => void,
  disabled = false,
): HTMLButtonElement {
  const node = el("button", {
    className,
    text: label,
    attrs: { type: "button" },
  });
  node.disabled = disabled;
  node.addEventListener("click", onClick);
  return node;
}

export function clear(node: HTMLElement): void {
  node.replaceChildren();
}

function appendChildren(node: HTMLElement, children: Child[]): void {
  for (const child of children) {
    if (child === null || child === undefined) {
      continue;
    }
    if (typeof child === "string" || typeof child === "number") {
      node.append(document.createTextNode(String(child)));
      continue;
    }
    node.append(child);
  }
}
