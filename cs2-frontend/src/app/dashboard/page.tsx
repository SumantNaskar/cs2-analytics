"use client";

import { useEffect, useState } from "react";
import { useAuth } from "@/context/AuthContext";
import { useRouter } from "next/navigation";

interface Match {
  id: string;
  map_name: string;
  rounds_played: number;
  created_at: string;
}

export default function DashboardPage() {
  const { token, logout } = useAuth();
  const router = useRouter();

  const [matches, setMatches] = useState<Match[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!token) {
      router.push("/login");
      return;
    }

    const fetchMatches = async () => {
      try {
        const res = await fetch(
          `${process.env.NEXT_PUBLIC_API_URL}/matches`,
          {
            headers: {
              Authorization: `Bearer ${token}`,
            },
          }
        );

        if (!res.ok) {
          const errData = await res.json().catch(() => null);
          setError(errData?.detail || "Failed to fetch matches");
          setMatches([]);
          return;
        }

        const data = await res.json();

        if (!Array.isArray(data)) {
          console.error("Invalid matches response:", data);
          setMatches([]);
          return;
        }

        setMatches(data);
      } catch (err) {
        console.error("Fetch error:", err);
        setError("Something went wrong while loading matches.");
        setMatches([]);
      } finally {
        setLoading(false);
      }
    };

    fetchMatches();
  }, [token, router]);

  if (loading) {
    return (
      <main className="p-8 text-white">
        <p>Loading dashboard...</p>
      </main>
    );
  }

  return (
    <main className="p-8 space-y-8 text-white">
      {/* Header */}
      <div className="flex justify-between items-center">
        <h1 className="text-3xl font-bold">Dashboard</h1>
        <button
          onClick={logout}
          className="px-4 py-2 bg-red-600 text-white rounded"
        >
          Logout
        </button>
      </div>

      {/* Upload Section */}
      <div className="p-6 border rounded bg-gray-900">
        <h2 className="text-xl font-semibold mb-4">
          Upload a new demo
        </h2>
        <button
          onClick={() => router.push("/upload")}
          className="px-6 py-3 bg-blue-600 text-white rounded hover:bg-blue-700 transition"
        >
          Upload Demo
        </button>
      </div>

      {/* Error Message */}
      {error && (
        <div className="text-red-500">
          {error}
        </div>
      )}

      {/* Matches Section */}
      <div>
        <h2 className="text-xl font-semibold mb-4">
          Your Matches
        </h2>

        {matches.length === 0 ? (
          <p className="text-gray-400">
            No matches yet.
          </p>
        ) : (
          <ul className="space-y-3">
            {matches.map((match) => (
              <li
                key={match.id}
                onClick={() =>
                  router.push(`/matches/${match.id}`)
                }
                className="p-4 border rounded shadow-sm cursor-pointer hover:bg-gray-800 transition"
              >
                <p>
                  <strong>Map:</strong> {match.map_name}
                </p>
                <p>
                  <strong>Rounds:</strong>{" "}
                  {match.rounds_played}
                </p>
                <p>
                  <strong>Date:</strong>{" "}
                  {new Date(match.created_at).toLocaleString()}
                </p>
              </li>
            ))}
          </ul>
        )}
      </div>
    </main>
  );
}