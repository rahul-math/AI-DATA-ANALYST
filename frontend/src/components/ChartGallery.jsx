import { useState } from "react";
import { FaChartBar } from "react-icons/fa";

import api from "../services/api";
import { useDataset } from "../context/DatasetContext";

function ChartGallery() {
  const { dataset } = useDataset();

  const [charts, setCharts] = useState([]);
  const [loading, setLoading] = useState(false);

  const generateCharts = async () => {
    if (!dataset) {
      alert("Upload dataset first.");
      return;
    }

    try {
      setLoading(true);

      const response = await api.post(`/visualize/${dataset.filename}`);

      setCharts(response.data.generated_charts);
    } catch (err) {
      console.error(err);
      alert("Unable to generate charts.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="card">
      <h2>
        <FaChartBar /> Charts
      </h2>

      {!dataset ? (
        <p>Please upload a dataset first.</p>
      ) : (
        <>
          <button onClick={generateCharts} disabled={loading}>
            {loading ? "Generating Charts..." : "Generate Charts"}
          </button>

          {charts.length > 0 && (
            <p style={{ marginTop: "15px" }}>
              Generated {charts.length} chart(s)
            </p>
          )}

          <div className="chart-grid">
            {charts.map((chart) => (
              <div className="chart-card" key={chart}>
                <img
                  src={`http://127.0.0.1:8000/charts/${chart}`}
                  alt={chart}
                />

                <p>
                  {chart
                    .replace(".png", "")
                    .replaceAll("_", " ")}
                </p>
              </div>
            ))}
          </div>
        </>
      )}
    </div>
  );
}

export default ChartGallery;