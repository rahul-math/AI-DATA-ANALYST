import { useState } from "react";
import api from "../services/api";
import { useDataset } from "../context/DatasetContext";

function AIInsights() {
  const { dataset } = useDataset();

  const [loading, setLoading] = useState(false);
  const [insights, setInsights] = useState("");

  const generateInsights = async () => {
    if (!dataset) {
      alert("Please upload a dataset first.");
      return;
    }

    try {
      setLoading(true);

      const response = await api.post(`/ai/${dataset.filename}`);

      setInsights(response.data.analysis);

    } catch (error) {
      console.error(error);
      alert("Failed to generate AI insights.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="card">

      <h2>🤖 AI Business Insights</h2>

      {!dataset ? (
        <p>Upload a dataset first.</p>
      ) : (
        <>
          <button
            onClick={generateInsights}
            disabled={loading}
          >
            {loading
              ? "Generating..."
              : "Generate AI Insights"}
          </button>

          {insights && (
            <div className="ai-output">
              <pre>{insights}</pre>
            </div>
          )}
        </>
      )}

    </div>
  );
}

export default AIInsights;