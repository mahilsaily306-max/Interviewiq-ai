"use client";

import { useParams, useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import { api } from "@/services/api";

interface Report {
  id: number;
  uuid: string;
  title: string;
  summary: string | null;
  overall_score: number | null;
  strengths: string[] | null;
  weaknesses: string[] | null;
  recommendations: string[] | null;
  learning_roadmap: any;
  report_type: string;
  created_at: string | null;
}

export default function ReportDetailPage() {
  const params = useParams();
  const router = useRouter();
  const id = params.id as string;

  const [report, setReport] = useState<Report | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [generating, setGenerating] = useState(false);
  const [roadmapMsg, setRoadmapMsg] = useState("");

  useEffect(() => {
    if (!id) return;
    api.get(`/reports/api/${id}`)
      .then((r) => {
        if (!r.ok) throw new Error("Failed to load report");
        return r.json();
      })
      .then(setReport)
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false));
  }, [id]);

  const generateRoadmap = async () => {
    setGenerating(true);
    setRoadmapMsg("");
    try {
      const res = await api.post("/api/learning-roadmap", {
        strengths: report?.strengths || [],
        weaknesses: report?.weaknesses || [],
      });
      if (!res.ok) throw new Error("Failed to generate roadmap");
      setRoadmapMsg("Learning roadmap generated successfully!");
      setTimeout(() => router.push("/learning"), 1500);
    } catch (e: any) {
      setError(e.message);
    } finally {
      setGenerating(false);
    }
  };

  const downloadPdf = async () => {
    try {
      const res = await api.get(`/reports/api/${id}/pdf`);
      if (!res.ok) throw new Error("Failed to download PDF");
      const blob = await res.blob();
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = `report_${id}.pdf`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
    } catch (e: any) {
      setError(e.message);
    }
  };

  if (loading) {
    return (
      <div className="container py-5 text-center">
        <div className="spinner-border text-primary" role="status" />
        <p className="mt-2 text-muted">Loading report...</p>
      </div>
    );
  }

  if (error && !report) {
    return (
      <div className="container py-5">
        <div className="alert alert-danger">{error}</div>
        <button className="btn btn-primary" onClick={() => router.push("/reports")}>
          Back to Reports
        </button>
      </div>
    );
  }

  if (!report) {
    return (
      <div className="container py-5">
        <div className="alert alert-warning">Report not found.</div>
        <button className="btn btn-primary" onClick={() => router.push("/reports")}>
          Back to Reports
        </button>
      </div>
    );
  }

  return (
    <div className="container py-4">
      <div className="d-flex justify-content-between align-items-start mb-4">
        <div>
          <h2 className="mb-1">{report.title}</h2>
          <small className="text-muted">
            {report.report_type} ·{" "}
            {report.created_at
              ? new Date(report.created_at).toLocaleDateString()
              : "—"}
          </small>
        </div>
        {report.overall_score != null && (
          <div
            className={`text-center p-3 rounded ${
              report.overall_score >= 70
                ? "bg-success"
                : report.overall_score >= 40
                  ? "bg-warning"
                  : "bg-danger"
            }`}
            style={{ minWidth: 100 }}
          >
            <div className="fs-1 fw-bold">
              {Math.round(report.overall_score)}%
            </div>
            <small>Overall Score</small>
          </div>
        )}
        <div className="d-flex gap-2 mt-2 mt-md-0">
          <button className="btn btn-outline-light btn-sm" onClick={downloadPdf}>
            Download PDF
          </button>
        </div>
      </div>

      {error && (
        <div className="alert alert-danger alert-dismissible fade show">
          {error}
          <button className="btn-close" onClick={() => setError("")} />
        </div>
      )}

      {roadmapMsg && (
        <div className="alert alert-success">{roadmapMsg}</div>
      )}

      {report.summary && (
        <div className="card bg-dark border-secondary mb-3">
          <div className="card-body">
            <h5 className="card-title">Summary</h5>
            <p className="card-text">{report.summary}</p>
          </div>
        </div>
      )}

      <div className="row g-3 mb-3">
        {report.strengths && report.strengths.length > 0 && (
          <div className="col-md-4">
            <div className="card bg-dark border-success h-100">
              <div className="card-body">
                <h5 className="card-title text-success">Strengths</h5>
                <ul className="mb-0">
                  {report.strengths.map((s, i) => (
                    <li key={i}>{s}</li>
                  ))}
                </ul>
              </div>
            </div>
          </div>
        )}
        {report.weaknesses && report.weaknesses.length > 0 && (
          <div className="col-md-4">
            <div className="card bg-dark border-danger h-100">
              <div className="card-body">
                <h5 className="card-title text-danger">Weaknesses</h5>
                <ul className="mb-0">
                  {report.weaknesses.map((w, i) => (
                    <li key={i}>{w}</li>
                  ))}
                </ul>
              </div>
            </div>
          </div>
        )}
        {report.recommendations && report.recommendations.length > 0 && (
          <div className="col-md-4">
            <div className="card bg-dark border-info h-100">
              <div className="card-body">
                <h5 className="card-title text-info">Recommendations</h5>
                <ul className="mb-0">
                  {report.recommendations.map((r, i) => (
                    <li key={i}>{r}</li>
                  ))}
                </ul>
              </div>
            </div>
          </div>
        )}
      </div>

      <button
        className="btn btn-primary"
        onClick={generateRoadmap}
        disabled={generating}
      >
        {generating ? (
          <span className="spinner-border spinner-border-sm me-1" />
        ) : null}
        Generate Learning Roadmap
      </button>
    </div>
  );
}
