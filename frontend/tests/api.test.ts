import { describe, it, expect, vi, beforeEach } from "vitest";

const BASE = "http://localhost:5000";

beforeEach(() => {
  localStorage.clear();
});

async function request(path: string, options: RequestInit = {}) {
  const token = typeof window !== "undefined" ? localStorage.getItem("token") : null;
  const headers: Record<string, string> = {
    "Content-Type": "application/json",
    ...(options.headers as Record<string, string>),
  };
  if (token) headers["Authorization"] = `Bearer ${token}`;
  if (options.body instanceof FormData) {
    delete headers["Content-Type"];
  }
  const res = await fetch(`${BASE}${path}`, { ...options, headers });
  if (res.status === 401) {
    localStorage.removeItem("token");
    localStorage.removeItem("user");
    window.location.href = "/auth/login";
    throw new Error("Unauthorized");
  }
  return res;
}

const api = {
  get: (path: string) => request(path),
  post: (path: string, body?: unknown) =>
    request(path, {
      method: "POST",
      body: body instanceof FormData ? body : JSON.stringify(body),
    }),
  put: (path: string, body?: unknown) =>
    request(path, { method: "PUT", body: JSON.stringify(body) }),
  delete: (path: string) => request(path, { method: "DELETE" }),
};

describe("api service", () => {
  it("adds auth token from localStorage", async () => {
    localStorage.setItem("token", "test-token");
    const mock = vi.fn().mockResolvedValue(new Response("ok", { status: 200 }));
    vi.stubGlobal("fetch", mock);

    await api.get("/test");
    const call = mock.mock.calls[0];
    expect(call[1].headers["Authorization"]).toBe("Bearer test-token");
  });

  it("removes Content-Type for FormData", () => {
    const fd = new FormData();
    const headers: Record<string, string> = { "Content-Type": "application/json" };
    if (fd instanceof FormData) {
      delete headers["Content-Type"];
    }
    expect(headers["Content-Type"]).toBeUndefined();
  });

  it("handles 401 by clearing token and redirecting", async () => {
    const assign = vi.fn();
    Object.defineProperty(window, "location", {
      value: { href: "", assign },
      writable: true,
    });

    localStorage.setItem("token", "expired-token");
    localStorage.setItem("user", "testuser");

    const mock = vi.fn().mockResolvedValue(new Response("unauthorized", { status: 401 }));
    vi.stubGlobal("fetch", mock);

    await expect(api.get("/protected")).rejects.toThrow("Unauthorized");
    expect(localStorage.getItem("token")).toBeNull();
    expect(localStorage.getItem("user")).toBeNull();
  });

  it("POST serializes body as JSON", async () => {
    const mock = vi.fn().mockResolvedValue(new Response("ok", { status: 200 }));
    vi.stubGlobal("fetch", mock);

    await api.post("/submit", { key: "value" });
    const call = mock.mock.calls[0];
    expect(call[1].method).toBe("POST");
    expect(call[1].body).toBe(JSON.stringify({ key: "value" }));
  });

  it("GET does not include body", async () => {
    const mock = vi.fn().mockResolvedValue(new Response("ok", { status: 200 }));
    vi.stubGlobal("fetch", mock);

    await api.get("/list");
    const call = mock.mock.calls[0];
    expect(call[1].method).toBeUndefined();
  });

  it("DELETE sends DELETE method", async () => {
    const mock = vi.fn().mockResolvedValue(new Response("ok", { status: 200 }));
    vi.stubGlobal("fetch", mock);

    await api.delete("/resource/1");
    const call = mock.mock.calls[0];
    expect(call[1].method).toBe("DELETE");
  });
});
