"use client";

import { useState, useEffect } from "react";
import { useAuth } from "@/context/AuthContext";
import { useRouter } from "next/navigation";

export default function UploadPage() {
  const { token } = useAuth();
  const router = useRouter();

  const [file, setFile] = useState<File | null>(null);
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");

  // Redirect if not logged in
  useEffect(() => {
    if (!token) {
      router.push("/login");
    }
  }, [token, router]);

  const handleUpload = async () => {
    if (!file || !token) return;

    setLoading(true);
    setMessage("");

    const formData = new FormData();
    formData.append("file", file);

    try {
      const res = await fetch(
        `${process.env.NEXT_PUBLIC_API_URL}/ingest/demo`,
        {
          method: "POST",
          headers: {
            Authorization: `Bearer ${token}`,
          },
          body: formData,
        }
      );

      const data = await res.json();

      if (!res.ok) {
        throw new Error(data.detail || "Upload failed");
      }

      setMessage("Upload successful 🚀 Redirecting...");
      setTimeout(() => {
        router.push("/dashboard");
      }, 1200);
    } catch (err: any) {
      setMessage(err.message || "Upload failed");
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="min-h-screen flex flex-col items-center justify-center space-y-6 p-6">
      <h1 className="text-3xl font-bold">Upload Demo</h1>

      <div className="bg-gray-900 p-6 rounded border w-full max-w-md space-y-4">
        <input
          type="file"
          accept=".dem"
          onChange={(e) => {
            if (e.target.files) {
              setFile(e.target.files[0]);
            }
          }}
          className="text-white"
        />

        <button
          onClick={handleUpload}
          disabled={!file || loading}
          className="w-full px-6 py-3 bg-blue-600 text-white rounded disabled:opacity-50"
        >
          {loading ? "Uploading..." : "Upload Demo"}
        </button>

        {message && (
          <p className="text-center text-sm text-white">
            {message}
          </p>
        )}
      </div>
    </main>
  );
}