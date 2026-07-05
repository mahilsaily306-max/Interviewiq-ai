"use client";

import { useEffect, useState } from "react";
import { api } from "@/services/api";

interface Resource {
  id: number;
  path_id: number;
  title: string;
  url: string | null;
  resource_type: string;
  description: string | null;
  completed: number;
}

interface LearningPath {
  id: number;
  title: string;
  description: string | null;
  topics: any[];
  duration_days: number;
  difficulty: string;
  progress: number;
  status: string;
  created_at: string | null;
  resources?: Resource[];
}

export default function LearningPage() {
  const [paths, setPaths] = useState<LearningPath[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [expandedId, setExpandedId] = useState<number | null>(null);
  const [completing, setCompleting] = useState<number | null>(null);

  const fetchPaths = async () => {
    try {
      const res = await api.get("/api/learning-roadmap");
      if (!res.ok) throw new Error("Failed to load learning paths");
      setPaths(await res.json());
    } catch (e: any) {
      setError(e.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchPaths();
  }, []);

  const toggleExpand = (id: number) => {
    setExpandedId(expandedId === id ? null : id);
  };

  const markComplete = async (resourceId: number, pathId: number) => {
    setCompleting(resourceId);
    try {
      const res = await api.post(`/api/learning/resource/${resourceId}/complete`);
      if (!res.ok) throw new Error("Failed to mark complete");
      setPaths((prev) =>
        prev.map((p) => {
          if (p.id !== pathId) return p;
          const updatedResources = (p.resources || []).map((r) =>
            r.id === resourceId ? { ...r, completed: 1 } : r
          );
          const completedCount = updatedResources.filter((r) => r.completed).length;
          const progress =
            updatedResources.length > 0
              ? Math.round((completedCount / updatedResources.length) * 100)
              : 0;
          return { ...p, resources: updatedResources, progress };
        })
      );
    } catch (e: any) {
      setError(e.message);
    } finally {
      setCompleting(null);
    }
  };

  const difficultyBadge = (d: string) => {
    const map: Record<string, string> = {
      beginner: "bg-success",
      intermediate: "bg-warning text-dark",
      advanced: "bg-danger",
    };
    return map[d] || "bg-secondary";
  };

  if (loading) {
    return (
      <div className="container py-5 text-center">
        <div className="spinner-border text-primary" role="status" />
        <p className="mt-2 text-muted">Loading learning paths...</p>
      </div>
    );
  }

  if (error && paths.length === 0) {
    return (
      <div className="container py-5">
        <div className="alert alert-danger">{error}</div>
      </div>
    );
  }

  return (
    <div className="container py-4">
      <h1 className="mb-4">Learning Roadmap</h1>

      {error && (
        <div className="alert alert-danger alert-dismissible fade show">
          {error}
          <button className="btn-close" onClick={() => setError("")} />
        </div>
      )}

      {paths.length === 0 ? (
        <div className="alert alert-info">
          No learning paths yet. Complete an interview and generate a report to
          get started.
        </div>
      ) : (
        <div className="row g-3">
          {paths.map((p) => {
            const resources = p.resources || [];
            const completedCount = resources.filter((r) => r.completed).length;
            return (
              <div className="col-12" key={p.id}>
                <div className="card bg-dark border-secondary">
                  <div
                    className="card-body"
                    style={{ cursor: "pointer" }}
                    onClick={() => toggleExpand(p.id)}
                  >
                    <div className="d-flex justify-content-between align-items-start">
                      <div className="flex-grow-1 me-3">
                        <h5 className="card-title mb-1">{p.title}</h5>
                        {p.description && (
                          <p className="text-muted small mb-2">{p.description}</p>
                        )}
                        <div className="d-flex gap-2 mb-2">
                          <span className={`badge ${difficultyBadge(p.difficulty)}`}>
                            {p.difficulty}
                          </span>
                          <span className="badge bg-secondary">
                            {p.duration_days} days
                          </span>
                          {p.status === "completed" && (
                            <span className="badge bg-success">Completed</span>
                          )}
                        </div>
                      </div>
                      <div className="text-end" style={{ minWidth: 120 }}>
                        <div className="fs-4 fw-bold">{Math.round(p.progress)}%</div>
                        <small className="text-muted">
                          {completedCount}/{resources.length} resources
                        </small>
                      </div>
                    </div>
                    <div className="progress" style={{ height: 8 }}>
                      <div
                        className="progress-bar"
                        role="progressbar"
                        style={{ width: `${p.progress}%` }}
                        aria-valuenow={p.progress}
                        aria-valuemin={0}
                        aria-valuemax={100}
                      />
                    </div>
                  </div>
                  {expandedId === p.id && resources.length > 0 && (
                    <div className="card-footer border-top border-secondary">
                      <ul className="list-group list-group-flush bg-transparent">
                        {resources.map((r) => (
                          <li
                            key={r.id}
                            className="list-group-item bg-transparent text-light d-flex justify-content-between align-items-center"
                          >
                            <div>
                              <span
                                className={`me-2 ${r.completed ? "text-success" : "text-muted"}`}
                              >
                                {r.completed ? "✓" : "○"}
                              </span>
                              {r.url ? (
                                <a
                                  href={r.url}
                                  target="_blank"
                                  rel="noopener noreferrer"
                                  className="text-light text-decoration-none"
                                >
                                  {r.title}
                                </a>
                              ) : (
                                <span>{r.title}</span>
                              )}
                              <span className="badge bg-secondary ms-2">
                                {r.resource_type}
                              </span>
                              {r.description && (
                                <p className="text-muted small mb-0 mt-1 ms-4">
                                  {r.description}
                                </p>
                              )}
                            </div>
                            {!r.completed && (
                              <button
                                className="btn btn-sm btn-outline-success"
                                onClick={(e) => {
                                  e.stopPropagation();
                                  markComplete(r.id, p.id);
                                }}
                                disabled={completing === r.id}
                              >
                                {completing === r.id ? (
                                  <span className="spinner-border spinner-border-sm" />
                                ) : (
                                  "Mark Complete"
                                )}
                              </button>
                            )}
                          </li>
                        ))}
                      </ul>
                    </div>
                  )}
                  {expandedId === p.id && resources.length === 0 && (
                    <div className="card-footer">
                      <p className="text-muted small mb-0">
                        No resources listed yet.
                      </p>
                    </div>
                  )}
                </div>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
}
