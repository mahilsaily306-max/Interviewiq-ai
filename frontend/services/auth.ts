import { api } from "./api";

export const authService = {
  login: (email: string, password: string) =>
    api.post("/auth/api/login", { email, password }).then((r) => r.json()),
  register: (data: {
    email: string;
    username: string;
    password: string;
    full_name?: string;
  }) => api.post("/auth/api/register", data).then((r) => r.json()),
  me: () => api.get("/api/me").then((r) => r.json()),
};
