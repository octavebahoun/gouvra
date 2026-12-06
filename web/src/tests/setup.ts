import "@testing-library/jest-dom/vitest";
import { i18nReady } from "@/lib/i18n";

await i18nReady;

// jsdom lacks these browser APIs used by the UI.
Object.defineProperty(window, "matchMedia", {
  writable: true,
  value: (query: string): MediaQueryList =>
    ({
      matches: false,
      media: query,
      onchange: null,
      addEventListener: () => undefined,
      removeEventListener: () => undefined,
      // The stub implements the whole MediaQueryList interface, its legacy methods included.
      /* eslint-disable @typescript-eslint/no-deprecated */
      addListener: () => undefined,
      removeListener: () => undefined,
      /* eslint-enable @typescript-eslint/no-deprecated */
      dispatchEvent: () => false,
    }) as MediaQueryList,
});

class ResizeObserverStub {
  observe(): void {
    /* no layout in jsdom */
  }
  unobserve(): void {
    /* no layout in jsdom */
  }
  disconnect(): void {
    /* no layout in jsdom */
  }
}
Object.defineProperty(window, "ResizeObserver", { writable: true, value: ResizeObserverStub });
