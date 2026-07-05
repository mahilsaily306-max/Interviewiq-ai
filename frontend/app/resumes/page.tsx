"use client";

import { FormEvent, useEffect, useState } from "react";
import { api } from "@/services/api";

interface Resume {
  id: number;
  uuid: string;
  original_filename: string;
  file_type: string;
  file_size: number;
  ats_score: number | null;
  created_at: string | null;
}

export default function ResumesPage() {
  const [resumes, setResumes] = useState<Resume[]>([]);
  const [loading, setLoading] = useState(true);
  const [uploading, setUploading] = useState(false);
  const [deleting, setDeleting] = useState<number | null>(null);
  const [error, setError] = useState("");
  const [file, setFile] = useState<File | null>(null);

  const fetchResumes = async () => {
    try {
      const res = await api.get("/resume/api/list");
      if (!res.ok) throw new Error("Failed to load resumes");
      setResumes(await res.json());
    } catch (e: any) {
      setError(e.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchResumes();
  }, []);

  const handleUpload = async (e: FormEvent) => {
    e.preventDefault();
    if (!file) return;
    setUploading(true);
    setError("");
    try {
      const fd = new FormData();
      fd.append("file", file);
      const token = localStorage.getItem("token");
      const headers: Record<string, string> = {};
      if (token) headers["Authorization"] = `Bearer ${token}`;
      const res = await fetch("/resume/api/upload", {
        method: "POST",
        headers,
        body: fd,
      });
      if (!res.ok) {
        const d = await res.json();
        throw new Error(d.error || "Upload failed");
      }
      setFile(null);
      await fetchResumes();
    } catch (e: any) {
      setError(e.message);
    } finally {
      setUploading(false);
    }
  };

  const handleDelete = async (id: number) => {
    setDeleting(id);
    try {
      const res = await api.post(`/resume/api/${id}/delete`);
      if (!res.ok) throw new Error("Delete failed");
      setResumes((prev) => prev.filter((r) => r.id !== id));
    } catch (e: any) {
      setError(e.message);
    } finally {
      setDeleting(null);
    }
  };

  const formatDate = (d: string | null) =>
    d ? new Date(d).toLocaleDateString() : "—";

  if (loading) {
    return (
      <div className="container py-5 text-center">
        <div className="spinner-border text-primary" role="status" />
        <p className="mt-2 text-muted">Loading resumes...</p>
      </div>
    );
  }

  return (
    <div className="container py-4">
      <h1 className="mb-4">My Resumes</h1>

      {error && (
        <div className="alert alert-danger alert-dismissible fade show">
          {error}
          <button className="btn-close" onClick={() => setError("")} />
        </div>
      )}

      <div className="card bg-dark border-secondary mb-4">
        <div className="card-body">
          <h5 className="card-title">Upload New Resume</h5>
          <form onSubmit={handleUpload} className="d-flex gap-3 align-items-end">
            <div className="flex-grow-1">
              <input
                className="form-control bg-dark text-light"
                type="file"
                accept=".pdf,.docx,.txt"
                onChange={(e) => setFile(e.target.files?.[0] || null)}
                required
              />
              <small className="text-muted">PDF, DOCX, or TXT</small>
            </div>
            <button
              className="btn btn-primary"
              type="submit"
              disabled={uploading || !file}
            >
              {uploading ? (
                <span className="spinner-border spinner-border-sm me-1" />
              ) : null}
              Upload
            </button>
          </form>
        </div>
      </div>

      {resumes.length === 0 ? (
        <div className="alert alert-info">
          No resumes uploaded yet. Upload your first resume above.
        </div>
      ) : (
        <div className="table-responsive">
          <table className="table table-dark table-striped table-hover mb-0">
            <thead>
              <tr>
                <th>Filename</th>
                <th>Type</th>
                <th>Size</th>
                <th>ATS Score</th>
                <th>Uploaded</th>
                <th />
              </tr>
            </thead>
            <tbody>
              {resumes.map((r) => (
                <tr key={r.id}>
                  <td>{r.original_filename}</td>
                  <td>{r.file_type?.toUpperCase()}</td>
                  <td>{r.file_size ? `${(r.file_size / 1024).toFixed(1)} KB` : "—"}</td>
                  <td>
                    {r.ats_score != null ? (
                      <span className={`badge ${r.ats_score >= 70 ? "bg-success" : r.ats_score >= 40 ? "bg-warning text-dark" : "bg-danger"}`}>
                        {r.ats_score}/100
                      </span>
                    ) : (
                      <span className="text-muted">Pending</span>
                    )}
                  </td>
                  <td>{formatDate(r.created_at)}</td>
                  <td>
                    <button
                      className="btn btn-sm btn-outline-danger"
                      onClick={() => handleDelete(r.id)}
                      disabled={deleting === r.id}
                    >
                      {deleting === r.id ? (
                        <span className="spinner-border spinner-border-sm" />
                      ) : (
                        "Delete"
                      )}
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
