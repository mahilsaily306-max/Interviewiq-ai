"use client";

import Link from "next/link";
import { useCallback, useEffect, useState } from "react";
import ThemeToggle from "@/app/theme-toggle";

export default function Navbar() {
  const [user, setUser] = useState<any>(null);
  const [unreadCount, setUnreadCount] = useState(0);

  useEffect(() => {
    const raw = localStorage.getItem("user");
    if (raw) {
      try { setUser(JSON.parse(raw)); } catch { setUser(null); }
    }
  }, []);

  const fetchUnread = useCallback(async () => {
    try {
      const token = localStorage.getItem("token");
      if (!token) return;
      const res = await fetch("/notifications/api/unread", {
        headers: { Authorization: `Bearer ${token}` },
      });
      if (res.ok) {
        const data = await res.json();
        setUnreadCount(data.count);
      }
    } catch { /* ignore */ }
  }, []);

  useEffect(() => {
    fetchUnread();
    const interval = setInterval(fetchUnread, 30000);
    return () => clearInterval(interval);
  }, [fetchUnread]);

  const handleSignOut = () => {
    localStorage.removeItem("token");
    localStorage.removeItem("user");
    window.location.href = "/auth/login";
  };

  return (
    <nav className="navbar navbar-expand-lg navbar-dark bg-dark border-bottom">
      <div className="container">
        <Link className="navbar-brand" href="/">InterviewIQ</Link>
        <button className="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav">
          <span className="navbar-toggler-icon" />
        </button>
        <div className="collapse navbar-collapse" id="navbarNav">
          <ul className="navbar-nav me-auto">
            <li className="nav-item"><Link className="nav-link" href="/dashboard">Dashboard</Link></li>
            <li className="nav-item"><Link className="nav-link" href="/interviews/new">New Interview</Link></li>
            <li className="nav-item"><Link className="nav-link" href="/resumes">Resumes</Link></li>
            <li className="nav-item"><Link className="nav-link" href="/reports">Reports</Link></li>
            <li className="nav-item"><Link className="nav-link" href="/learning">Learning</Link></li>
            <li className="nav-item">
              <Link className="nav-link position-relative" href="/notifications">
                Notifications
                {unreadCount > 0 && (
                  <span className="position-absolute top-0 start-100 translate-middle badge rounded-pill bg-danger" style={{ fontSize: "0.6rem" }}>
                    {unreadCount > 99 ? "99+" : unreadCount}
                  </span>
                )}
              </Link>
            </li>
            <li className="nav-item"><Link className="nav-link" href="/settings">Settings</Link></li>
          </ul>
          <div className="d-flex align-items-center gap-2">
            <ThemeToggle />
            {user ? (
              <>
                <span className="navbar-text text-light small">{user.email || user.username}</span>
                <button className="btn btn-outline-danger btn-sm" onClick={handleSignOut}>Sign Out</button>
              </>
            ) : (
              <>
                <Link className="btn btn-outline-light btn-sm" href="/auth/login">Sign In</Link>
                <Link className="btn btn-primary btn-sm" href="/auth/register">Register</Link>
              </>
            )}
          </div>
        </div>
      </div>
    </nav>
  );
}
