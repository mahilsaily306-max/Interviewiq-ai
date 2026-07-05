import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  output: "standalone",
  reactStrictMode: true,
  async rewrites() {
    const dest = process.env.NEXT_PUBLIC_API_URL || "http://localhost:5000";
    return [
      { source: "/api/:path*", destination: `${dest}/api/:path*` },
      { source: "/auth/api/:path*", destination: `${dest}/auth/api/:path*` },
      { source: "/interviews/api/:path*", destination: `${dest}/interviews/api/:path*` },
      { source: "/resume/api/:path*", destination: `${dest}/resume/api/:path*` },
      { source: "/reports/api/:path*", destination: `${dest}/reports/api/:path*` },
      { source: "/notifications/api/:path*", destination: `${dest}/notifications/api/:path*` },
    ];
  },
};

export default nextConfig;
