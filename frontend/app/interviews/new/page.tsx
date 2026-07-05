"use client";

import { FormEvent, useState } from "react";
import { useRouter } from "next/navigation";
import { api } from "@/services/api";

export default function NewInterviewPage() {
  const [form, setForm] = useState({ title: "", type: "technical", role: "", company: "", difficulty: "medium" });
  const router = useRouter();

  async function handleSubmit(e: FormEvent) {
    e.preventDefault();
    const res = await api.post("/api/interviews/create", form);
    if (!res.ok) return;
    const data = await res.json();
    router.push(`/interviews/${data.id}`);
  }

  return (
    <div className="container py-5" style={{ maxWidth: 560 }}>
      <h1>New Interview</h1>
      <form onSubmit={handleSubmit}>
        {(["title","type","role","company","difficulty"] as const).map(f => (
          <div className="mb-3" key={f}>
            <label className="form-label text-capitalize">{f}</label>
            {f === "difficulty" ? (
              <select className="form-select" value={form[f]} onChange={e => setForm({...form, [f]: e.target.value})}>
                <option value="easy">Easy</option>
                <option value="medium">Medium</option>
                <option value="hard">Hard</option>
              </select>
            ) : (
              <input className="form-control" value={form[f]} onChange={e => setForm({...form, [f]: e.target.value})} required />
            )}
          </div>
        ))}
        <button className="btn btn-primary w-100" type="submit">Start Interview</button>
      </form>
    </div>
  );
}
