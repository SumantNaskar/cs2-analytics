"use client";

import { useRouter } from "next/navigation";

export default function MatchesPage() {
  const router = useRouter();

  return (
    <main className="p-8 text-white">
      <h1 className="text-3xl font-bold mb-4">Matches</h1>

      <p className="text-gray-400">
        View your matches from the dashboard.
      </p>

      <button
        onClick={() => router.push("/dashboard")}
        className="mt-4 px-4 py-2 bg-blue-600 rounded"
      >
        Go to Dashboard
      </button>
    </main>
  );
}