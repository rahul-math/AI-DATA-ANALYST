import { useState } from "react";
import api from "../services/api";
import { useDataset } from "../context/DatasetContext";
import { useQuality } from "../context/QualityContext";
import "./DataCleaning.css";

function DataCleaning() {
  const { dataset } = useDataset();
  const { setQualityReport } = useQuality();

  const [loading, setLoading] = useState(false);
  const [summary, setSummary] = useState(null);

  const filename = dataset?.filename;

  const cleanDataset = async () => {
    if (!filename) {
      alert("Please upload a dataset first.");
      return;
    }

    try {
      setLoading(true);

      const response = await api.post(`/clean/${filename}`);

      setSummary(response.data);

      // Refresh quality report
      const quality = await api.get("/quality/");
      setQualityReport(quality.data);

      alert("Dataset cleaned successfully!");
    } catch (err) {
      console.error(err);
      alert("Cleaning failed.");
    } finally {
      setLoading(false);
    }
  };

  const downloadCSV = () => {
    window.open("http://localhost:8000/clean/download/csv", "_blank");
  };

  const downloadExcel = () => {
    window.open("http://localhost:8000/clean/download/excel", "_blank");
  };

  return (
    <div className="clean-card">

      <div className="clean-header">
        <div>
          <h2>🧹 Data Cleaning</h2>
          <p>Automatically clean your uploaded dataset.</p>
        </div>

        <button
          className="clean-btn"
          onClick={cleanDataset}
          disabled={loading}
        >
          {loading ? "Cleaning..." : "Clean Dataset"}
        </button>
      </div>

      {summary && (
        <>
          <div className="clean-grid">

            <div className="clean-box">
              <h3>{summary.original_rows}</h3>
              <span>Original Rows</span>
            </div>

            <div className="clean-box">
              <h3>{summary.cleaned_rows}</h3>
              <span>Rows After Cleaning</span>
            </div>

            <div className="clean-box">
              <h3>{summary.duplicates_removed}</h3>
              <span>Duplicates Removed</span>
            </div>

            <div className="clean-box">
              <h3>{summary.missing_before}</h3>
              <span>Missing Before</span>
            </div>

            <div className="clean-box">
              <h3>{summary.missing_after}</h3>
              <span>Missing After</span>
            </div>

          </div>

          <div className="download-section">

            <button
              className="download-btn"
              onClick={downloadCSV}
            >
              ⬇ Download CSV
            </button>

            <button
              className="download-btn excel"
              onClick={downloadExcel}
            >
              ⬇ Download Excel
            </button>

          </div>
        </>
      )}

    </div>
  );
}

export default DataCleaning;