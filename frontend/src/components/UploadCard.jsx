import { useCallback, useState } from "react";
import { useDropzone } from "react-dropzone";
import { FaCloudUploadAlt } from "react-icons/fa";

import api from "../services/api";
import { useDataset } from "../context/DatasetContext";
import { useQuality } from "../context/QualityContext";

function UploadCard() {
  const { setDataset } = useDataset();
  const { setQualityReport } = useQuality();

  const [loading, setLoading] = useState(false);

  const uploadFile = async (file) => {
    const formData = new FormData();
    formData.append("file", file);

    try {
      setLoading(true);

      // Upload dataset
      const response = await api.post("/upload/", formData, {
        headers: {
          "Content-Type": "multipart/form-data",
        },
      });

      // Save uploaded dataset
      setDataset(response.data);

      // Fetch AI Data Quality Report
      const qualityResponse = await api.get("/quality/");

      // Save quality report
      setQualityReport(qualityResponse.data);

      alert("Dataset uploaded successfully!");
    } catch (err) {
      console.error(err);
      alert("Upload failed.");
    } finally {
      setLoading(false);
    }
  };

  const onDrop = useCallback((acceptedFiles) => {
    if (acceptedFiles.length > 0) {
      uploadFile(acceptedFiles[0]);
    }
  }, []);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    multiple: false,
    accept: {
      "text/csv": [".csv"],
      "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet": [
        ".xlsx",
      ],
    },
  });

  return (
    <div className="card">
      <h2>Upload Dataset</h2>

      <div
        {...getRootProps()}
        className={`dropzone ${isDragActive ? "active" : ""}`}
      >
        <input {...getInputProps()} />

        <FaCloudUploadAlt size={55} />

        {loading ? (
          <p>Uploading...</p>
        ) : (
          <>
            <h3>Drag & Drop Dataset</h3>
            <p>or click to browse</p>
            <small>CSV or Excel</small>
          </>
        )}
      </div>
    </div>
  );
}

export default UploadCard;