import { FaTable, FaColumns, FaExclamationTriangle, FaClone } from "react-icons/fa";
import { useDataset } from "../context/DatasetContext";

function SummaryCards() {
  const { dataset } = useDataset();

  const profile = dataset?.profile;

  const totalMissing = profile
    ? Object.values(profile.missing_values).reduce(
        (sum, value) => sum + value,
        0
      )
    : 0;

  const cards = [
    {
      title: "Rows",
      value: profile?.rows ?? "--",
      icon: <FaTable />,
    },
    {
      title: "Columns",
      value: profile?.columns ?? "--",
      icon: <FaColumns />,
    },
    {
      title: "Missing",
      value: totalMissing,
      icon: <FaExclamationTriangle />,
    },
    {
      title: "Duplicates",
      value: profile?.duplicates ?? "--",
      icon: <FaClone />,
    },
  ];

  return (
    <div className="summary-grid">
      {cards.map((card) => (
        <div className="summary-card" key={card.title}>
          <div className="summary-icon">{card.icon}</div>

          <h3>{card.title}</h3>

          <h1>{card.value}</h1>
        </div>
      ))}
    </div>
  );
}

export default SummaryCards;