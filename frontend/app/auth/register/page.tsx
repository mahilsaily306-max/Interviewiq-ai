"use client";

import { FormEvent, useState } from "react";
import { useRouter } from "next/navigation";

export default function RegisterPage() {
  const [form, setForm] = useState({ email: "", username: "", password: "", full_name: "" });
  const [error, setError] = useState("");
  const router = useRouter();

  async function handleSubmit(e: FormEvent) {
    e.preventDefault();
    const res = await fetch("/auth/api/register", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(form),
    });
    if (!res.ok) {
      const data = await res.json();
      setError(data.error || "Registration failed");
      return;
    }
    router.push("/auth/login");
  }

  return (
    <div className="container py-5" style={{ maxWidth: 440 }}>
      <h1>Register</h1>
      <form onSubmit={handleSubmit}>
        {(["email","username","password","full_name"] as const).map(f => (
          <div className="mb-3" key={f}>
            <label className="form-label text-capitalize">{f.replace("_"," ")}</label>
            <input className="form-control" type={f === "password" ? "password" : "text"}
              value={form[f]} onChange={e => setForm({...form, [f]: e.target.value})} required />
          </div>
        ))}
        {error && <div className="alert alert-danger">{error}</div>}
        <button className="btn btn-primary w-100" type="submit">Register</button>
      </form>
    </div>
  );
}
