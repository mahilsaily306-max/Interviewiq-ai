"use client";

import { useParams, useRouter } from "next/navigation";
import { FormEvent, useCallback, useEffect, useRef, useState } from "react";
import { api } from "@/services/api";

interface Question {
  id: number;
  question_text: string;
  question_type: string;
  category: string | null;
  difficulty: string;
  order: number;
  answer: { answer_text: string } | null;
}

interface Interview {
  id: number;
  title: string;
  status: string;
  total_questions: number;
  answered_questions: number;
  role: string | null;
  company: string | null;
  difficulty: string;
  duration_minutes: number | null;
}

export default function InterviewSessionPage() {
  const params = useParams();
  const router = useRouter();
  const id = params.id as string;

  const [interview, setInterview] = useState<Interview | null>(null);
  const [questions, setQuestions] = useState<Question[]>([]);
  const [currentIdx, setCurrentIdx] = useState(0);
  const [answer, setAnswer] = useState("");
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);
  const [finishing, setFinishing] = useState(false);
  const [error, setError] = useState("");
  const [elapsed, setElapsed] = useState(0);
  const timerRef = useRef<NodeJS.Timeout | null>(null);
  const formRef = useRef<HTMLFormElement>(null);
  const durationRef = useRef(60);
  const currentIdxRef = useRef(currentIdx);
  currentIdxRef.current = currentIdx;
  const questionsRef = useRef(questions);
  questionsRef.current = questions;
  const finishRef = useRef(finishInterview);
  finishRef.current = finishInterview;

  useEffect(() => {
    if (!id) return;
    Promise.all([
      api.get(`/interviews/api/${id}`).then((r) => {
        if (!r.ok) throw new Error("Failed to load interview");
        return r.json();
      }),
      api.get(`/interviews/api/${id}/questions`).then((r) => {
        if (!r.ok) throw new Error("Failed to load questions");
        return r.json();
      }),
    ])
      .then(([iv, qs]) => {
        setInterview(iv);
        durationRef.current = iv.duration_minutes || 60;
        setQuestions(qs);
        const firstUnanswered = qs.findIndex(
          (q: Question) => !q.answer?.answer_text
        );
        setCurrentIdx(firstUnanswered >= 0 ? firstUnanswered : 0);
        if (qs.length > 0 && firstUnanswered < 0) {
          const lastQ = qs[qs.length - 1];
          if (lastQ.answer?.answer_text) setAnswer(lastQ.answer.answer_text);
        }
      })
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false));

    timerRef.current = setInterval(() => {
      setElapsed((t) => {
        const next = t + 1;
        if (next >= durationRef.current * 60) {
          clearInterval(timerRef.current!);
          finishRef.current();
          return next;
        }
        return next;
      });
    }, 1000);
    return () => {
      if (timerRef.current) clearInterval(timerRef.current);
    };
  }, [id]);

  useEffect(() => {
    const handler = (e: KeyboardEvent) => {
      const target = e.target as HTMLElement;
      if (
        target.tagName === "INPUT" ||
        target.tagName === "TEXTAREA" ||
        target.isContentEditable
      )
        return;

      if (e.ctrlKey && e.key === "Enter") {
        e.preventDefault();
        formRef.current?.requestSubmit();
        return;
      }

      if (e.ctrlKey || e.altKey || e.metaKey) return;

      const idx = currentIdxRef.current;
      const qs = questionsRef.current;

      switch (e.key.toLowerCase()) {
        case "n":
          if (idx < qs.length - 1) {
            const next = idx + 1;
            setCurrentIdx(next);
            setAnswer(qs[next]?.answer?.answer_text || "");
          }
          break;
        case "p":
          if (idx > 0) {
            const prev = idx - 1;
            setCurrentIdx(prev);
            setAnswer(qs[prev]?.answer?.answer_text || "");
          }
          break;
        case "f":
          if (idx === qs.length - 1) finishRef.current();
          break;
      }
    };

    window.addEventListener("keydown", handler);
    return () => window.removeEventListener("keydown", handler);
  }, []);

  const current = questions[currentIdx];
  const answeredCount = questions.filter((q) => q.answer?.answer_text).length;

  const submitAnswer = useCallback(
    async (e: FormEvent) => {
      e.preventDefault();
      if (!current || !answer.trim()) return;
      setSubmitting(true);
      try {
        const res = await api.post(`/api/interviews/${id}/answer`, {
          question_id: current.id,
          answer_text: answer,
          time_taken: elapsed,
        });
        if (!res.ok) {
          const d = await res.json();
          throw new Error(d.error || "Failed to submit answer");
        }
        const updated = [...questions];
        updated[currentIdx] = {
          ...updated[currentIdx],
          answer: { answer_text: answer },
        };
        setQuestions(updated);
        setAnswer("");
        if (currentIdx < questions.length - 1) {
          setCurrentIdx(currentIdx + 1);
        }
      } catch (e: any) {
        setError(e.message);
      } finally {
        setSubmitting(false);
      }
    },
    [current, answer, id, elapsed, questions, currentIdx]
  );

  async function finishInterview() {
    setFinishing(true);
    try {
      const res = await api.post(`/api/interviews/${id}/report`);
      if (!res.ok) throw new Error("Failed to generate report");
      router.push(`/reports/${id}`);
    } catch (e: any) {
      setError(e.message);
      setFinishing(false);
    }
  }

  if (loading) {
    return (
      <div className="container py-5 text-center">
        <div className="spinner-border text-primary" role="status" />
        <p className="mt-2 text-muted">Loading interview...</p>
      </div>
    );
  }

  if (error && !interview) {
    return (
      <div className="container py-5">
        <div className="alert alert-danger">{error}</div>
        <button className="btn btn-primary" onClick={() => router.push("/dashboard")}>
          Back to Dashboard
        </button>
      </div>
    );
  }

  if (!interview) {
    return (
      <div className="container py-5">
        <div className="alert alert-warning">Interview not found.</div>
        <button className="btn btn-primary" onClick={() => router.push("/dashboard")}>
          Back to Dashboard
        </button>
      </div>
    );
  }

  if (interview.status === "completed") {
    return (
      <div className="container py-5">
        <div className="alert alert-info">This interview is already completed.</div>
        <button className="btn btn-primary me-2" onClick={() => router.push(`/reports/${id}`)}>
          View Report
        </button>
        <button className="btn btn-outline-secondary" onClick={() => router.push("/dashboard")}>
          Dashboard
        </button>
      </div>
    );
  }

  const fmt = (s: number) => {
    const m = Math.floor(s / 60);
    const sec = s % 60;
    return `${String(m).padStart(2, "0")}:${String(sec).padStart(2, "0")}`;
  };

  return (
    <div className="container py-4">
      <div className="d-flex justify-content-between align-items-center mb-3">
        <div>
          <h4 className="mb-0">{interview.title}</h4>
          <small className="text-muted">
            {interview.role && `${interview.role}`}
            {interview.company && ` @ ${interview.company}`}
            {interview.difficulty && ` · ${interview.difficulty}`}
          </small>
        </div>
        <div className="text-end">
          <div className="fs-4 fw-mono">{fmt(elapsed)}</div>
          <small className="text-muted">
            {answeredCount}/{questions.length} answered
          </small>
        </div>
      </div>

      <div className="progress mb-4" style={{ height: 6 }}>
        <div
          className="progress-bar"
          style={{ width: `${questions.length ? (answeredCount / questions.length) * 100 : 0}%` }}
        />
      </div>

      {error && (
        <div className="alert alert-danger alert-dismissible fade show">
          {error}
          <button className="btn-close" onClick={() => setError("")} />
        </div>
      )}

      {questions.length === 0 ? (
        <div className="alert alert-warning">
          No questions available for this interview yet.
        </div>
      ) : (
        <div className="card bg-dark border-secondary">
          <div className="card-header d-flex justify-content-between">
            <span>
              Question {currentIdx + 1} of {questions.length}
            </span>
            <span className="badge bg-info text-dark">{current?.category || "General"}</span>
          </div>
          <div className="card-body">
            <p className="fs-5 mb-3">{current?.question_text}</p>
            <form ref={formRef} onSubmit={submitAnswer}>
              <div className="mb-3">
                <label className="form-label">Your Answer</label>
                <textarea
                  className="form-control bg-dark text-light"
                  rows={6}
                  value={answer}
                  onChange={(e) => setAnswer(e.target.value)}
                  placeholder="Type your answer here..."
                  required
                />
              </div>
              <div className="d-flex gap-2">
                <button
                  className="btn btn-primary"
                  type="submit"
                  disabled={submitting || !answer.trim()}
                >
                  {submitting ? (
                    <span className="spinner-border spinner-border-sm me-1" />
                  ) : null}
                  {currentIdx < questions.length - 1 ? "Submit & Next" : "Submit Answer"}
                </button>
                {currentIdx < questions.length - 1 && (
                  <button
                    type="button"
                    className="btn btn-outline-secondary"
                    onClick={() => {
                      setCurrentIdx(currentIdx + 1);
                      setAnswer("");
                    }}
                  >
                    Skip
                  </button>
                )}
              </div>
            </form>
          </div>
        </div>
      )}

      <div className="d-flex justify-content-between mt-4">
        <div>
          {currentIdx > 0 && (
            <button
              className="btn btn-outline-light btn-sm me-2"
              onClick={() => {
                setCurrentIdx(currentIdx - 1);
                const prev = questions[currentIdx - 1];
                setAnswer(prev?.answer?.answer_text || "");
              }}
            >
              ← Previous
            </button>
          )}
          {questions.map((_, i) => (
            <button
              key={i}
              className={`btn btn-sm me-1 mb-1 ${i === currentIdx ? "btn-primary" : questions[i].answer?.answer_text ? "btn-success" : "btn-outline-secondary"}`}
              style={{ width: 36 }}
              onClick={() => {
                setCurrentIdx(i);
                setAnswer(questions[i]?.answer?.answer_text || "");
              }}
            >
              {i + 1}
            </button>
          ))}
        </div>
        <button
          className="btn btn-warning"
          onClick={finishInterview}
          disabled={finishing}
        >
          {finishing ? (
            <span className="spinner-border spinner-border-sm me-1" />
          ) : null}
          Finish Interview
        </button>
      </div>
      <div className="position-fixed bottom-0 end-0 m-3" style={{ zIndex: 1050 }}>
        <div className="badge bg-dark text-white-50 border border-secondary p-2 small opacity-75">
          ⌨️ Ctrl+Enter submit | N next | P prev
        </div>
      </div>
    </div>
  );
}
