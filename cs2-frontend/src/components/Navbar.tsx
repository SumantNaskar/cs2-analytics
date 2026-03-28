"use client";

import { useRouter } from "next/navigation";
import { useAuth } from "@/context/AuthContext";

export default function Navbar() {
  const router = useRouter();
  const { token, logout } = useAuth();

  return (
    <nav className="flex justify-between items-center px-6 py-4 border-b border-gray-800 bg-black">
      <h1
        onClick={() => router.push("/")}
        className="text-xl font-bold cursor-pointer"
      >
        CS2 Analytics
      </h1>

      {token && (
        <div className="flex gap-4">
          <button
            onClick={() => router.push("/dashboard")}
            className="px-3 py-1 bg-gray-800 rounded hover:bg-gray-700"
          >
            Dashboard
          </button>

          <button
            onClick={() => router.push("/upload")}
            className="px-3 py-1 bg-blue-600 rounded hover:bg-blue-700"
          >
            Upload
          </button>

          <button
            onClick={logout}
            className="px-3 py-1 bg-red-600 rounded hover:bg-red-700"
          >
            Logout
          </button>
        </div>
      )}
    </nav>
  );
}