import { useState } from "react";
import api from "../services/api";

export default function AIChart() {
  const [question, setQuestion] = useState("");
  const [chart, setChart] = useState("");
  const [loading, setLoading] = useState(false);

  const generateChart = async () => {
    if (!question.trim()) return;

    setLoading(true);

    try {
      const res = await api.post("/ai-chart/", {
        question,
      });

      setChart(res.data.chart);
    } catch (err) {
      alert(err.response?.data?.detail || "Error generating chart");
    }

    setLoading(false);
  };

  return (
    <div className="card">
      <h2>🤖 AI Chart Generator</h2>

      <input
        type="text"
        placeholder="Example: Plot salary distribution"
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
      />

      <button onClick={generateChart}>
        {loading ? "Generating..." : "Generate"}
      </button>

      {chart && (
        <img
          src={`http://127.0.0.1:8000/charts/${chart}`}
          alt="AI Chart"
          style={{
            width: "100%",
            marginTop: 20,
            borderRadius: 10,
          }}
        />
      )}
    </div>
  );
}