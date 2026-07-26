import Sidebar from "../components/Sidebar";
import Navbar from "../components/Navbar";
import UploadCard from "../components/UploadCard";
import SummaryCards from "../components/SummaryCards";
import ChartGallery from "../components/ChartGallery";
import AIInsights from "../components/AIInsights";
import ChatBox from "../components/ChatBox";
import AIChart from "../components/AIChart";
import QualityReport from "../components/QualityReport";
import DataCleaning from "../components/DataCleaning";

function Dashboard() {
  return (
    <div className="layout">
      <Sidebar />

      <div className="main">
        <Navbar />

        <div className="container">

          <section id="upload" className="section">
            <UploadCard />
          </section>
          
          <section id="dashboard" className="section">
            <SummaryCards />
            <QualityReport />
          </section>

          <section id="cleaning" className="section">
            <DataCleaning />
          </section>


          <section id="ai-chart" className="section">
            <AIChart />
          </section>

          <section id="charts" className="section">
            <ChartGallery />
          </section>

          <section id="insights" className="section">
            <AIInsights />
          </section>

          <section id="chat" className="section">
            <ChatBox />
          </section>

          <section id="about" className="section card">
            <h2>About</h2>

            <p>
              AI Data Analyst is an intelligent analytics dashboard built using
              React, FastAPI, Pandas, Matplotlib and Ollama. Upload a dataset,
              explore insights, generate visualizations, and interact with your
              data using natural language.
            </p>
          </section>

        </div>
      </div>
    </div>
  );
}

export default Dashboard;