import {
  FaChartPie,
  FaUpload,
  FaChartBar,
  FaRobot,
  FaComments,
  FaInfoCircle,
} from "react-icons/fa";

import useActiveSection from "../hooks/useActiveSection";

function Sidebar() {
  const active = useActiveSection();

  const menu = [
    {
      id: "dashboard",
      icon: <FaChartPie />,
      text: "Dashboard",
    },
    {
      id: "upload",
      icon: <FaUpload />,
      text: "Upload",
    },
    {
      id: "charts",
      icon: <FaChartBar />,
      text: "Charts",
    },
    {
      id: "insights",
      icon: <FaRobot />,
      text: "AI Insights",
    },
    {
      id: "chat",
      icon: <FaComments />,
      text: "Chat",
    },
    {
      id: "about",
      icon: <FaInfoCircle />,
      text: "About",
    },
  ];

  const scrollTo = (id) => {
    const section = document.getElementById(id);

    if (!section) return;

    section.scrollIntoView({
      behavior: "smooth",
      block: "start",
    });
  };

  return (
    <aside className="sidebar">
      <h2>🤖 AI Analyst</h2>

      {menu.map((item) => (
        <div
          key={item.id}
          className={`menu-item ${
            active === item.id ? "active" : ""
          }`}
          onClick={() => scrollTo(item.id)}
        >
          {item.icon}

          <span>{item.text}</span>
        </div>
      ))}
    </aside>
  );
}

export default Sidebar;