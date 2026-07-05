"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { api } from "@/services/api";

interface Report {
  id: number;
  uuid: string;
  title: string;
  overall_score: number | null;
  summary: string | null;
  report_type: string;
  created_at: string | null;
}

export default function ReportsPage() {
  const [reports, setReports] = useState<Report[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    api.get("/reports/api/list")
      .then((r) => {
        if (!r.ok) throw new Error("Failed to load reports");
        return r.json();
      })
      .then(setReports)
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false));
  }, []);

  const formatDate = (d: string | null) =>
    d ? new Date(d).toLocaleDateString() : "—";

  if (loading) {
    return (
      <div className="container py-5 text-center">
        <div className="spinner-border text-primary" role="status" />
        <p className="mt-2 text-muted">Loading reports...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="container py-5">
        <div className="alert alert-danger">{error}</div>
        <Link href="/dashboard" className="btn btn-primary">
          Back to Dashboard
        </Link>
      </div>
    );
  }

  return (
    <div className="container py-4">
      <h1 className="mb-4">My Reports</h1>

      {reports.length === 0 ? (
        <div className="alert alert-info">
          No reports yet. Complete an interview to generate a report.
        </div>
      ) : (
        <div className="row g-3">
          {reports.map((r) => (
            <div className="col-md-6 col-lg-4" key={r.id}>
              <div className="card bg-dark border-secondary h-100">
                <div className="card-body d-flex flex-column">
                  <h5 className="card-title">{r.title}</h5>
                  {r.overall_score != null && (
                    <div className="mb-2">
                      <span
                        className={`badge fs-6 ${
                          r.overall_score >= 70
                            ? "bg-success"
                            : r.overall_score >= 40
                              ? "bg-warning text-dark"
                              : "bg-danger"
                        }`}
                      >
                        Score: {Math.round(r.overall_score)}%
                      </span>
                    </div>
                  )}
                  <p className="card-text text-muted small flex-grow-1">
                    {r.summary
                      ? r.summary.length > 120
                        ? r.summary.slice(0, 120) + "…"
                        : r.summary
                      : "No summary available"}
                  </p>
                  <div className="d-flex justify-content-between align-items-center mt-2">
                    <small className="text-muted">{formatDate(r.created_at)}</small>
                    <Link href={`/reports/${r.id}`} className="btn btn-outline-primary btn-sm">
                      View Details
                    </Link>
                  </div>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
