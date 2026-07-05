"use client";

import { useEffect, useState } from "react";
import { api } from "@/services/api";

interface Notification {
  id: number;
  uuid: string;
  type: string;
  title: string;
  message: string | null;
  link: string | null;
  is_read: boolean;
  created_at: string | null;
}

export default function NotificationsPage() {
  const [notifications, setNotifications] = useState<Notification[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [marking, setMarking] = useState<number | null>(null);
  const [markingAll, setMarkingAll] = useState(false);

  const fetchNotifications = async () => {
    try {
      const res = await api.get("/notifications/api/list");
      if (!res.ok) throw new Error("Failed to load notifications");
      setNotifications(await res.json());
    } catch (e: any) {
      setError(e.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchNotifications();
  }, []);

  const markRead = async (nid: number) => {
    setMarking(nid);
    try {
      const res = await api.post(`/notifications/api/${nid}/read`);
      if (!res.ok) throw new Error("Failed to mark as read");
      setNotifications((prev) =>
        prev.map((n) => (n.id === nid ? { ...n, is_read: true } : n))
      );
    } catch (e: any) {
      setError(e.message);
    } finally {
      setMarking(null);
    }
  };

  const markAllRead = async () => {
    setMarkingAll(true);
    try {
      const res = await api.post("/notifications/api/read-all");
      if (!res.ok) throw new Error("Failed to mark all as read");
      setNotifications((prev) => prev.map((n) => ({ ...n, is_read: true })));
    } catch (e: any) {
      setError(e.message);
    } finally {
      setMarkingAll(false);
    }
  };

  const unreadCount = notifications.filter((n) => !n.is_read).length;
  const formatDate = (d: string | null) =>
    d ? new Date(d).toLocaleString() : "—";

  if (loading) {
    return (
      <div className="container py-5 text-center">
        <div className="spinner-border text-primary" role="status" />
        <p className="mt-2 text-muted">Loading notifications...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="container py-5">
        <div className="alert alert-danger">{error}</div>
      </div>
    );
  }

  return (
    <div className="container py-4">
      <div className="d-flex justify-content-between align-items-center mb-4">
        <h1 className="mb-0">
          Notifications
          {unreadCount > 0 && (
            <span className="badge bg-primary ms-2">{unreadCount} unread</span>
          )}
        </h1>
        {unreadCount > 0 && (
          <button
            className="btn btn-outline-primary btn-sm"
            onClick={markAllRead}
            disabled={markingAll}
          >
            {markingAll ? (
              <span className="spinner-border spinner-border-sm me-1" />
            ) : null}
            Mark All Read
          </button>
        )}
      </div>

      {notifications.length === 0 ? (
        <div className="alert alert-info">No notifications yet.</div>
      ) : (
        <div className="list-group">
          {notifications.map((n) => (
            <div
              key={n.id}
              className={`list-group-item list-group-item-action d-flex justify-content-between align-items-center ${
                !n.is_read ? "list-group-item-dark border-primary" : "bg-dark text-light border-secondary"
              }`}
            >
              <div className="flex-grow-1 me-3">
                <div className="d-flex align-items-center gap-2">
                  {!n.is_read && (
                    <span className="badge bg-primary rounded-pill" style={{ width: 8, height: 8, padding: 0 }} />
                  )}
                  <strong className={!n.is_read ? "" : "fw-normal"}>{n.title}</strong>
                </div>
                {n.message && (
                  <p className="mb-0 text-muted small mt-1">{n.message}</p>
                )}
                <small className="text-muted">{formatDate(n.created_at)}</small>
              </div>
              {!n.is_read && (
                <button
                  className="btn btn-sm btn-outline-light"
                  onClick={() => markRead(n.id)}
                  disabled={marking === n.id}
                >
                  {marking === n.id ? (
                    <span className="spinner-border spinner-border-sm" />
                  ) : (
                    "Mark Read"
                  )}
                </button>
              )}
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
