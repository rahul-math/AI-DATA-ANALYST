import React from "react";
import ReactDOM from "react-dom/client";
import App from "./App";
import "./index.css";

import { DatasetProvider } from "./context/DatasetContext";
import { QualityProvider } from "./context/QualityContext";

ReactDOM.createRoot(document.getElementById("root")).render(
  <React.StrictMode>
    <QualityProvider>
      <DatasetProvider>
        <App />
      </DatasetProvider>
    </QualityProvider>
  </React.StrictMode>
);