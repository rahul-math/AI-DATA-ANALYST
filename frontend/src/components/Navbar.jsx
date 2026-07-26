import { FaRobot } from "react-icons/fa";

function Navbar() {
  return (
    <nav className="navbar">
      <div className="logo">
        <FaRobot />
        <span>AI Data Analyst Dashboard</span>
      </div>
    </nav>
  );
}

export default Navbar;