# 📊 AI Data Analyst

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.116-green?logo=fastapi)
![React](https://img.shields.io/badge/React-19-blue?logo=react)
![Gemini](https://img.shields.io/badge/Google-Gemini-orange)
![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-black)
![FAISS](https://img.shields.io/badge/FAISS-VectorDB-red)
![License](https://img.shields.io/badge/License-MIT-yellow)

An AI-powered data analysis platform that allows users to upload datasets, automatically analyze data quality, generate statistics, create visualizations, and interact with their data using natural language.

Built with **FastAPI**, **React**, **FAISS**, **Sentence Transformers**, **Google Gemini**, and **Ollama**, the application combines Retrieval-Augmented Generation (RAG) with traditional data analytics to deliver intelligent insights from tabular datasets.

The application supports **multiple LLM providers**, allowing users to switch seamlessly between **Google Gemini (Cloud)** and **Ollama (Local AI Models)**.

---
# 🚀 Features

## 📂 Dataset Management

- Upload CSV and Excel datasets
- Automatic dataset profiling
- Dataset preview
- Intelligent indexing using FAISS
- Fast semantic retrieval

---

## 📈 Data Quality Analysis

Automatically detects:

- Missing values
- Duplicate records
- Data types
- Null percentage
- Unique values
- Memory usage
- Dataset dimensions

---

## 🧹 Data Cleaning

One-click cleaning including:

- Remove duplicates
- Handle missing values
- Standardize data
- Export cleaned dataset

Supported exports:

- CSV
- Excel

---

## 📊 Statistics Engine

Automatically generates:

- Mean
- Median
- Mode
- Standard Deviation
- Min / Max
- Quartiles
- Distribution summary

---

## 📉 Visualization

Generate visualizations including:

- Histogram
- Scatter Plot
- Bar Chart
- Pie Chart
- Box Plot
- Heatmap
- Line Chart

---

## 🤖 AI Chat (RAG)

Ask questions in natural language such as:

> Which department has the highest salary?

> What is the average sales value?

> Which category generates maximum profit?

The system:

1. Converts the question into embeddings.
2. Searches relevant rows using FAISS.
3. Sends only the relevant context to the selected AI provider.
4. Generates an accurate response using **Google Gemini** or **Ollama**.

---

## 🧠 AI Dataset Insights

Automatically generates:

- Business insights
- Trends
- Patterns
- Outlier detection
- Recommendations
- Summary reports

---

## 🎨 AI Chart Generator

Generate charts using natural language.

Examples:

> Show sales distribution

> Compare department salaries

> Plot Age vs Salary

The AI selects the appropriate visualization automatically.

---

## 🤖 Multi-LLM Support

Choose your preferred AI provider:

- **Google Gemini**
  - Cloud-based AI
  - Fast responses
  - Advanced reasoning

- **Ollama**
  - Local AI inference
  - Privacy-friendly
  - Offline support
  - Supports multiple open-source models

Supported Ollama models include:

- Llama 3
- Llama 3.1
- Gemma
- Mistral
- Phi
- DeepSeek
- Any Ollama-compatible model

---

# 🏗️ System Architecture

```
                      React Frontend
                           │
                           │ REST API
                           ▼
                    FastAPI Backend
                           │
        ┌──────────────────┼────────────────────┐
        │                  │                    │
        ▼                  ▼                    ▼
 Dataset Processing    FAISS Search       AI Router
        │                  │                    │
        ▼                  ▼            ┌───────────────┐
 SentenceTransformer Context Retrieval  │               │
        │                               ▼               ▼
        ▼                         Google Gemini      Ollama
   Vector Embeddings                    │               │
        └───────────────────────────────┴───────────────┘
                           │
                           ▼
                    Intelligent Response
```

---

# 🧠 AI Workflow

```
Dataset Upload
      │
      ▼
Sentence Transformer Embeddings
      │
      ▼
FAISS Vector Index
      │
      ▼
User Question
      │
      ▼
Embedding Search
      │
      ▼
Relevant Dataset Context
      │
      ▼
AI Router
      │
 ┌────┴─────┐
 ▼          ▼
Gemini    Ollama
 │          │
 └────┬─────┘
      ▼
Final Answer
```

---

# 💻 Tech Stack

## Frontend

- React
- Vite
- Axios
- CSS

## Backend

- FastAPI
- Pandas
- NumPy
- Matplotlib
- OpenPyXL

## AI

- Google Gemini
- Ollama
- Sentence Transformers
- FAISS

## Deployment

- Render (Backend)
- Vercel (Frontend)

---

# 📁 Project Structure

```
AI-DATA-ANALYST
│
├── backend
│   ├── ai
│   ├── api
│   ├── services
│   ├── uploads
│   ├── charts
│   ├── indexes
│   ├── main.py
│   └── requirements.txt
│
├── frontend
│   ├── src
│   ├── public
│   └── package.json
│
├── datasets
├── docs
├── reports
├── models
│
└── README.md
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/AI-DATA-ANALYST.git

cd AI-DATA-ANALYST
```

---

## Backend

```bash
cd backend

python -m venv .venv

source .venv/bin/activate
```

Windows

```bash
.venv\Scripts\activate
```

Install packages

```bash
pip install -r requirements.txt
```

Create `.env`

```env
AI_PROVIDER=gemini

# Google Gemini
GEMINI_API_KEY=YOUR_API_KEY
GEMINI_MODEL=gemini-2.5-flash

# Ollama
OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2:3b

# Frontend
FRONTEND_URL=http://localhost:5173
```

Run

```bash
uvicorn main:app --reload
```

---

## Frontend

```bash
cd frontend

npm install

npm run dev
```

Create

```
frontend/.env.local
```

```env
VITE_API_URL=http://127.0.0.1:8000
```

---

# 🚀 Deployment

## Backend

Deploy using **Render**

Environment Variables

```
AI_PROVIDER
GEMINI_API_KEY
GEMINI_MODEL
FRONTEND_URL
```

---

## Frontend

Deploy using **Vercel**

Environment Variable

```
VITE_API_URL=https://your-render-url.onrender.com
```

---

# 🔐 Environment Variables

Backend

```env
AI_PROVIDER

GEMINI_API_KEY
GEMINI_MODEL

OLLAMA_URL
OLLAMA_MODEL

FRONTEND_URL
```

Frontend

```env
VITE_API_URL=
```

---


# 🔮 Future Improvements

- Multiple dataset support
- User authentication
- Conversation history
- PDF report generation
- Dashboard customization
- SQL database connectivity
- Cloud storage integration
- Advanced analytics
- Time-series forecasting
- Role-based access control

---

# 🤝 Contributing

Contributions, feature requests, and bug reports are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Submit a pull request.

---

# 📄 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

**Rahul S Math**

AI & Machine Learning Engineer

GitHub: https://github.com/rahul-math

Portfolio: https://rahul-s-math-portfolio.vercel.app

LinkedIn: https://www.linkedin.com/in/rahul-s-math

---

⭐ If you found this project useful, consider giving it a star.