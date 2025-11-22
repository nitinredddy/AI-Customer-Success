import { useState } from "react";

export default function App() {
  const [intent, setIntent] = useState("support");
  const [query, setQuery] = useState("");
  const [loading, setLoading] = useState(false);
  const [response, setResponse] = useState(null);
  const [error, setError] = useState(null);

  const handleSubmit = async () => {
    if (!query.trim()) {
      setError("Please enter a query");
      return;
    }

    setLoading(true);
    setResponse(null);
    setError(null);

    try {
      const res = await fetch("http://127.0.0.1:8000/run", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          intent:intent,
          query:query,
        }),
      });

      if (!res.ok) {
        throw new Error("Server error. Check backend logs.");
      }

      const data = await res.json();
      setResponse(data);

    } catch (err) {
      setError(err.message);

    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-900 text-white flex items-center justify-center p-4">
      <div className="bg-gray-800 rounded-xl shadow-xl w-full max-w-xl p-6 space-y-5">

        <h1 className="text-2xl font-bold text-center">
          AI Customer Success Agent
        </h1>

        <div>
          <label className="block mb-2 text-sm text-gray-300">
            Select Agent Type
          </label>
          <select
            value={intent}
            onChange={(e) => setIntent(e.target.value)}
            className="w-full p-2 rounded bg-gray-700 border border-gray-600"
          >
            <option value="support">Support</option>
            <option value="onboarding">Onboarding</option>
            <option value="usage">Usage</option>
            <option value="renewal">Renewal</option>
            <option value="upsell">Upsell</option>
          </select>
        </div>

        <div>
          <label className="block mb-2 text-sm text-gray-300">
            Enter Query
          </label>
          <textarea
            rows="4"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            className="w-full p-2 rounded bg-gray-700 border border-gray-600"
            placeholder="Ask something..."
          ></textarea>
        </div>

        <button
          onClick={handleSubmit}
          disabled={loading}
          className="w-full bg-blue-600 hover:bg-blue-700 transition p-2 rounded font-medium"
        >
          {loading ? "Running..." : "Run Agent"}
        </button>

        {error && (
          <div className="bg-red-500/20 border border-red-500 p-3 rounded">
            {error}
          </div>
        )}

        {response && (
          <div className="bg-green-500/10 border border-green-500 p-4 rounded space-y-2">
            <p><strong>Agent:</strong> {response.agent}</p>
            <p><strong>Answer:</strong></p>
            <p className="text-gray-200 whitespace-pre-line">
              {response.answer}
            </p>
          </div>
        )}

      </div>
    </div>
  );
}
