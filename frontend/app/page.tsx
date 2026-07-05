import Link from "next/link";

export default function Home() {
  return (
    <main className="container py-5">
      <h1>InterviewIQ AI</h1>
      <p>AI-powered interview preparation platform.</p>
      <div className="d-flex gap-2">
        <Link href="/auth/login" className="btn btn-primary">Sign In</Link>
        <Link href="/auth/register" className="btn btn-outline-primary">Register</Link>
      </div>
    </main>
  );
}
