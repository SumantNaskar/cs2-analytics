"use client";

import { useEffect } from "react";
import { useRouter } from "next/navigation";
import { useAuth } from "@/context/AuthContext";

export default function HomePage() {
  const { token } = useAuth();
  const router = useRouter();

  useEffect(() => {
    if (token) {
      router.push("/dashboard");
    }
  }, [token, router]);

  if (token) return null;

  return (
    <main className="min-h-screen flex flex-col items-center justify-center space-y-6">
      <h1 className="text-4xl font-bold">CS2 Analytics</h1>

      <div className="flex space-x-4">
        <button
          onClick={() => router.push("/login")}
          className="px-6 py-3 bg-blue-600 text-white rounded"
        >
          Login
        </button>

        <button
          onClick={() => router.push("/register")}
          className="px-6 py-3 bg-green-600 text-white rounded"
        >
          Sign Up
        </button>
      </div>
    </main>
  );
}