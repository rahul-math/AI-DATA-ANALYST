import {
  FaCheckCircle,
  FaCopy,
  FaExclamationTriangle,
  FaChartLine,
  FaLink,
  FaMinusCircle,
} from "react-icons/fa";

import { useQuality } from "../context/QualityContext";
import "./QualityReport.css";

function QualityReport() {
  const { qualityReport } = useQuality();

  if (!qualityReport) return null;

  const score = qualityReport.quality_score;

  let scoreColor = "#22c55e";

  if (score < 90) scoreColor = "#eab308";
  if (score < 70) scoreColor = "#f97316";
  if (score < 50) scoreColor = "#ef4444";

  const cards = [
    {
      title: "Duplicates",
      value: qualityReport.duplicates,
      icon: <FaCopy />,
    },
    {
      title: "Missing Values",
      value: qualityReport.missing.total,
      icon: <FaExclamationTriangle />,
    },
    {
      title: "Outliers",
      value: qualityReport.outliers.total,
      icon: <FaChartLine />,
    },
    {
      title: "Negative Values",
      value: qualityReport.negative_values.total,
      icon: <FaMinusCircle />,
    },
    {
      title: "Correlations",
      value: qualityReport.correlations.length,
      icon: <FaLink />,
    },
  ];

  return (
    <div className="quality-report">

      <div className="quality-header">

        <div>
          <h2>AI Data Quality Report</h2>
          <p>Automatically generated after upload</p>
        </div>

        <div
          className="quality-score"
          style={{ backgroundColor: scoreColor }}
        >
          {score}
          <span>/100</span>
        </div>

      </div>

      <div className="quality-grid">

        {cards.map((card) => (
          <div className="quality-card" key={card.title}>

            <div className="quality-icon">
              {card.icon}
            </div>

            <h4>{card.title}</h4>

            <h2>{card.value}</h2>

          </div>
        ))}

      </div>

      <div className="recommendation-box">

        <h3>
          <FaCheckCircle />
          &nbsp;Recommendations
        </h3>

        <ul>
          {qualityReport.recommendations.map((item, index) => (
            <li key={index}>{item}</li>
          ))}
        </ul>

      </div>

    </div>
  );
}

export default QualityReport;