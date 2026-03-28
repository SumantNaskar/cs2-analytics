"use client";

import { useEffect, useState } from "react";
import { useAuth } from "@/context/AuthContext";
import { useRouter, useParams } from "next/navigation";

interface PlayerStats {
  steamid: string;
  name: string;
  team: string;

  general: {
    kills: number;
    deaths: number;
    assists: number;
    adr: number;
    hs_percent: number;
    kd: number;
    kr: number;
  } | null;

  advanced: {
    accuracy: number;
    spotted_accuracy: number;
    multikills: number;
  } | null;

  entry: {
    entry_attempts: number;
    entry_kills: number;
    entry_deaths: number;
    entry_diff: number;
    entry_success: number;
  } | null;

  trade: {
    trade_kills: number;
    deaths_traded: number;
    traded_entry_kills: number;
    traded_entry_deaths: number;
  } | null;
}

interface MatchDetails {
  match: {
    id: string;
    map_name: string;
    rounds_played: number;
    created_at: string;
  };
  players: PlayerStats[];
}

export default function MatchDetailsPage() {
  const { token, loading: authLoading } = useAuth();
  const router = useRouter();
  const params = useParams();
  const matchId = params.id as string;

  const [data, setData] = useState<MatchDetails | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [activeTab, setActiveTab] = useState<
    "general" | "advanced" | "entry" | "trade"
  >("general");

  useEffect(() => {
    if (authLoading) return;

    if (!token || !matchId) {
      router.push("/login");
      return;
    }

    const fetchMatch = async () => {
      setLoading(true);

      try {
        const res = await fetch(
          `${process.env.NEXT_PUBLIC_API_URL}/matches/${matchId}`,
          {
            headers: {
              Authorization: `Bearer ${token}`,
            },
          }
        );

        if (!res.ok) {
          throw new Error("Failed to fetch match analytics");
        }

        const result = await res.json();
        setData(result);
      } catch (err: any) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchMatch();
  }, [token, authLoading, matchId, router]);

  if (authLoading) {
    return <div className="p-6 text-white">Checking authentication...</div>;
  }

  if (loading) {
    return <div className="p-6 text-white">Loading match...</div>;
  }

  if (error) {
    return <div className="p-6 text-red-500">Error: {error}</div>;
  }

  if (!data) {
    return <div className="p-6 text-white">Match not found.</div>;
  }

  const sortedPlayers = [...data.players].sort((a, b) => {
    const aKills = a.general?.kills ?? 0;
    const bKills = b.general?.kills ?? 0;
    return bKills - aKills;
  });

  const teams = [...new Set(sortedPlayers.map((p) => p.team))];

  const teamData = teams.map((team, index) => ({
    name: `Team ${index + 1}`,
    players: sortedPlayers.filter((p) => p.team === team),
  }));

  return (
    <main className="p-8 text-white space-y-8 bg-black min-h-screen">
      <h1 className="text-3xl font-bold">Match Analytics</h1>

      {/* Match Info */}
      <div className="bg-gray-900 p-4 rounded border border-gray-800">
        <p>
          <strong>Map:</strong> {data.match.map_name}
        </p>

        <p>
          <strong>Rounds:</strong> {data.match.rounds_played}
        </p>

        <p>
          <strong>Date:</strong>{" "}
          {new Date(data.match.created_at).toLocaleString()}
        </p>
      </div>

      {/* Tabs */}
      <div className="flex gap-4 border-b border-gray-800 pb-2">
        {["general", "advanced", "entry", "trade"].map((tab) => (
          <button
            key={tab}
            onClick={() => setActiveTab(tab as any)}
            className={`capitalize px-4 py-2 rounded ${
              activeTab === tab
                ? "bg-orange-600 text-white"
                : "bg-gray-800 text-gray-400"
            }`}
          >
            {tab}
          </button>
        ))}
      </div>

      {/* Teams */}
      {teamData.map((team) => (
        <div key={team.name} className="space-y-4">
          <h2 className="text-xl font-semibold">{team.name}</h2>

          <div className="overflow-x-auto">
            <table className="w-full text-sm border border-gray-800">
              <thead className="bg-gray-900 text-gray-400">
                <tr>
                  <th className="p-2 text-left">Player</th>

                  {activeTab === "general" && (
                    <>
                      <th>K</th>
                      <th>D</th>
                      <th>A</th>
                      <th>ADR</th>
                      <th>K/D</th>
                      <th>HS%</th>
                    </>
                  )}

                  {activeTab === "advanced" && (
                    <>
                      <th>Acc</th>
                      <th>S.Acc</th>
                      <th>MK</th>
                    </>
                  )}

                  {activeTab === "entry" && (
                    <>
                      <th>Attempts</th>
                      <th>Kills</th>
                      <th>Deaths</th>
                      <th>Diff</th>
                      <th>Success%</th>
                    </>
                  )}

                  {activeTab === "trade" && (
                    <>
                      <th>Trade Kills</th>
                      <th>Deaths Traded</th>
                      <th>Traded EK</th>
                      <th>Traded ED</th>
                    </>
                  )}
                </tr>
              </thead>

              <tbody>
                {team.players.map((p) => (
                  <tr
                    key={p.steamid}
                    className="border-t border-gray-800 hover:bg-gray-900"
                  >
                    <td className="p-2 font-semibold">{p.name}</td>

                    {activeTab === "general" && (
                      <>
                        <td>{p.general?.kills}</td>
                        <td>{p.general?.deaths}</td>
                        <td>{p.general?.assists}</td>
                        <td>{p.general?.adr}</td>
                        <td>{p.general?.kd}</td>
                        <td>{p.general?.hs_percent}</td>
                      </>
                    )}

                    {activeTab === "advanced" && (
                      <>
                        <td>{p.advanced?.accuracy}</td>
                        <td>{p.advanced?.spotted_accuracy}</td>
                        <td>{p.advanced?.multikills}</td>
                      </>
                    )}

                    {activeTab === "entry" && (
                      <>
                        <td>{p.entry?.entry_attempts}</td>
                        <td>{p.entry?.entry_kills}</td>
                        <td>{p.entry?.entry_deaths}</td>
                        <td>{p.entry?.entry_diff}</td>
                        <td>{p.entry?.entry_success}</td>
                      </>
                    )}

                    {activeTab === "trade" && (
                      <>
                        <td>{p.trade?.trade_kills}</td>
                        <td>{p.trade?.deaths_traded}</td>
                        <td>{p.trade?.traded_entry_kills}</td>
                        <td>{p.trade?.traded_entry_deaths}</td>
                      </>
                    )}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      ))}
    </main>
  );
}