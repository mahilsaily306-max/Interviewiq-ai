"use client";

import { FormEvent, useEffect, useState } from "react";
import { api } from "@/services/api";

interface UserProfile {
  id: number;
  uuid: string;
  email: string;
  username: string;
  full_name: string | null;
  bio: string | null;
  is_admin: boolean;
  created_at: string | null;
}

export default function SettingsPage() {
  const [profile, setProfile] = useState<UserProfile | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  const [fullName, setFullName] = useState("");
  const [bio, setBio] = useState("");
  const [saving, setSaving] = useState(false);

  const [currentPassword, setCurrentPassword] = useState("");
  const [newPassword, setNewPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");
  const [changingPassword, setChangingPassword] = useState(false);
  const [passwordError, setPasswordError] = useState("");
  const [passwordSuccess, setPasswordSuccess] = useState("");

  useEffect(() => {
    api.get("/auth/api/me")
      .then((r) => {
        if (!r.ok) throw new Error("Failed to load profile");
        return r.json();
      })
      .then((u) => {
        setProfile(u);
        setFullName(u.full_name || "");
        setBio(u.bio || "");
      })
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false));
  }, []);

  const saveProfile = async (e: FormEvent) => {
    e.preventDefault();
    setSaving(true);
    setError("");
    setSuccess("");
    try {
      const res = await api.put("/auth/api/me", { full_name: fullName, bio });
      if (!res.ok) {
        const d = await res.json();
        throw new Error(d.error || "Failed to update profile");
      }
      setSuccess("Profile updated successfully.");
    } catch (e: any) {
      setError(e.message);
    } finally {
      setSaving(false);
    }
  };

  const changePassword = async (e: FormEvent) => {
    e.preventDefault();
    setPasswordError("");
    setPasswordSuccess("");
    if (newPassword !== confirmPassword) {
      setPasswordError("Passwords do not match.");
      return;
    }
    if (newPassword.length < 6) {
      setPasswordError("Password must be at least 6 characters.");
      return;
    }
    setChangingPassword(true);
    try {
      const res = await api.post("/auth/api/change-password", {
        current_password: currentPassword,
        new_password: newPassword,
      });
      if (!res.ok) {
        const d = await res.json();
        throw new Error(d.error || "Failed to change password");
      }
      setPasswordSuccess("Password changed successfully.");
      setCurrentPassword("");
      setNewPassword("");
      setConfirmPassword("");
    } catch (e: any) {
      setPasswordError(e.message);
    } finally {
      setChangingPassword(false);
    }
  };

  if (loading) {
    return (
      <div className="container py-5 text-center">
        <div className="spinner-border text-primary" role="status" />
        <p className="mt-2 text-muted">Loading profile...</p>
      </div>
    );
  }

  if (error && !profile) {
    return (
      <div className="container py-5">
        <div className="alert alert-danger">{error}</div>
      </div>
    );
  }

  return (
    <div className="container py-4">
      <h1 className="mb-4">Settings</h1>

      <div className="row g-4">
        <div className="col-lg-6">
          <div className="card bg-dark border-secondary">
            <div className="card-body">
              <h5 className="card-title">Profile</h5>
              {profile && (
                <p className="text-muted small">
                  {profile.email} · Joined{" "}
                  {profile.created_at
                    ? new Date(profile.created_at).toLocaleDateString()
                    : "—"}
                </p>
              )}
              {error && <div className="alert alert-danger">{error}</div>}
              {success && <div className="alert alert-success">{success}</div>}
              <form onSubmit={saveProfile}>
                <div className="mb-3">
                  <label className="form-label">Full Name</label>
                  <input
                    className="form-control bg-dark text-light"
                    value={fullName}
                    onChange={(e) => setFullName(e.target.value)}
                  />
                </div>
                <div className="mb-3">
                  <label className="form-label">Bio</label>
                  <textarea
                    className="form-control bg-dark text-light"
                    rows={3}
                    value={bio}
                    onChange={(e) => setBio(e.target.value)}
                  />
                </div>
                <button
                  className="btn btn-primary w-100"
                  type="submit"
                  disabled={saving}
                >
                  {saving ? (
                    <span className="spinner-border spinner-border-sm me-1" />
                  ) : null}
                  Save Changes
                </button>
              </form>
            </div>
          </div>
        </div>

        <div className="col-lg-6">
          <div className="card bg-dark border-secondary">
            <div className="card-body">
              <h5 className="card-title">Change Password</h5>
              {passwordError && (
                <div className="alert alert-danger">{passwordError}</div>
              )}
              {passwordSuccess && (
                <div className="alert alert-success">{passwordSuccess}</div>
              )}
              <form onSubmit={changePassword}>
                <div className="mb-3">
                  <label className="form-label">Current Password</label>
                  <input
                    className="form-control bg-dark text-light"
                    type="password"
                    value={currentPassword}
                    onChange={(e) => setCurrentPassword(e.target.value)}
                    required
                  />
                </div>
                <div className="mb-3">
                  <label className="form-label">New Password</label>
                  <input
                    className="form-control bg-dark text-light"
                    type="password"
                    value={newPassword}
                    onChange={(e) => setNewPassword(e.target.value)}
                    required
                    minLength={6}
                  />
                </div>
                <div className="mb-3">
                  <label className="form-label">Confirm New Password</label>
                  <input
                    className="form-control bg-dark text-light"
                    type="password"
                    value={confirmPassword}
                    onChange={(e) => setConfirmPassword(e.target.value)}
                    required
                    minLength={6}
                  />
                </div>
                <button
                  className="btn btn-warning w-100"
                  type="submit"
                  disabled={changingPassword}
                >
                  {changingPassword ? (
                    <span className="spinner-border spinner-border-sm me-1" />
                  ) : null}
                  Change Password
                </button>
              </form>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
