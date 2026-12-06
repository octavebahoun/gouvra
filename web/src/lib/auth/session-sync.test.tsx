import { render } from "@testing-library/react";
import { beforeEach, expect, it, vi } from "vitest";

type FakeSession = { user: { id: string; theme: string; locale: string } };

const state = vi.hoisted(() => ({
  session: undefined as FakeSession | undefined,
  preference: "system",
  language: "en",
  saveProfile: vi.fn(),
  changeLanguage: vi.fn(),
  setThemePreference: vi.fn(),
}));

vi.mock("./session", () => ({
  useSession: () => ({ data: state.session }),
  useUpdateProfile: () => ({ mutate: state.saveProfile }),
  applySignedOut: vi.fn(),
  authKeys: { session: ["session"] },
}));
vi.mock("./storage", () => ({
  markLocalPreferencesChosen: vi.fn(),
  takeLocalPreferencesChosen: () => false,
}));
vi.mock("@/lib/theme", () => ({
  useTheme: () => ({ preference: state.preference }),
  getThemePreference: () => state.preference,
  setThemePreference: state.setThemePreference,
}));
vi.mock("react-i18next", () => ({
  useTranslation: () => ({
    t: (key: string) => key,
    i18n: { resolvedLanguage: state.language, changeLanguage: state.changeLanguage },
  }),
}));

const { PreferencesSync } = await import("./session-sync");

beforeEach(() => {
  state.session = undefined;
  state.preference = "system";
  state.language = "en";
  vi.clearAllMocks();
});

it("a new device applies the saved language without sending its default one back", () => {
  const view = render(<PreferencesSync />);
  state.session = { user: { id: "u1", theme: "dark", locale: "fr" } };
  view.rerender(<PreferencesSync />);
  expect(state.setThemePreference).toHaveBeenCalledWith("dark");
  expect(state.changeLanguage).toHaveBeenCalledWith("fr");

  // The theme lands first; French is still loading, so the default English still shows.
  state.preference = "dark";
  view.rerender(<PreferencesSync />);
  state.language = "fr";
  view.rerender(<PreferencesSync />);

  expect(state.saveProfile).not.toHaveBeenCalled();
});

it("saves what the person changes on the device", () => {
  state.session = { user: { id: "u1", theme: "dark", locale: "fr" } };
  state.preference = "dark";
  state.language = "fr";
  const view = render(<PreferencesSync />);

  state.language = "en";
  view.rerender(<PreferencesSync />);
  expect(state.saveProfile).toHaveBeenLastCalledWith({ locale: "en" }, expect.anything());

  state.preference = "light";
  view.rerender(<PreferencesSync />);
  expect(state.saveProfile).toHaveBeenLastCalledWith({ theme: "light" }, expect.anything());
});
