import { createContext, useContext, useState } from "react";

const QualityContext = createContext();

export function QualityProvider({ children }) {
  const [qualityReport, setQualityReport] = useState(null);

  return (
    <QualityContext.Provider
      value={{
        qualityReport,
        setQualityReport,
      }}
    >
      {children}
    </QualityContext.Provider>
  );
}

export function useQuality() {
  return useContext(QualityContext);
}