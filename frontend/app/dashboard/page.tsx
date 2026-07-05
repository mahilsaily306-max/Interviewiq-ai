"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { api } from "@/services/api";

export default function DashboardPage() {
  const [loading, setLoading] = useState(true);
  const [analytics, setAnalytics] = useState<any>(null);

  useEffect(() => {
    api.get("/api/analytics")
      .then(r => r.json())
      .then(setAnalytics)
      .catch(() => {})
      .finally(() => setLoading(false));
  }, []);

  return (
    <div className="container py-5">
      <h1>Dashboard</h1>
      <div className="row g-3 my-3">
        <div className="col-md-3">
          <div className="card"><div className="card-body">
            <h5>Interviews</h5>
            <p className="fs-2">{loading ? <span className="spinner-border spinner-border-sm" /> : (analytics?.total_interviews ?? "—")}</p>
          </div></div>
        </div>
        <div className="col-md-3">
          <div className="card"><div className="card-body">
            <h5>Avg Score</h5>
            <p className="fs-2">{loading ? <span className="spinner-border spinner-border-sm" /> : (analytics?.average_score ? `${analytics.average_score}%` : "—")}</p>
          </div></div>
        </div>
        <div className="col-md-3">
          <div className="card"><div className="card-body">
            <h5>Reports</h5>
            <p className="fs-2">{loading ? <span className="spinner-border spinner-border-sm" /> : (analytics?.completed_interviews ?? "—")}</p>
          </div></div>
        </div>
      </div>
      <div className="d-flex flex-wrap gap-2 mt-4">
        <Link href="/interviews/new" className="btn btn-primary">New Interview</Link>
        <Link href="/resumes" className="btn btn-outline-info">Resumes</Link>
        <Link href="/reports" className="btn btn-outline-warning">Reports</Link>
        <Link href="/learning" className="btn btn-outline-success">Learning</Link>
        <Link href="/notifications" className="btn btn-outline-light">Notifications</Link>
        <Link href="/settings" className="btn btn-outline-secondary">Settings</Link>
      </div>
    </div>
  );
}
