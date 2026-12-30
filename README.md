# IntelliDesk — AI-Powered Customer Support Intelligence

An intelligent customer feedback analysis platform that combines AI-powered classification, semantic search, analytics, and Retrieval-Augmented Generation (RAG) to help understand customer experiences and support better service decisions.

---

## Overview

IntelliDesk transforms unstructured customer feedback into meaningful insights.

The platform allows users to upload customer feedback PDFs, automatically classify customer experiences, explore feedback through semantic search, monitor trends through an analytics dashboard, and ask evidence-grounded questions using an AI chatbot.

It also includes an evaluation framework to measure classification performance and compare RAG-based predictions against a No-RAG baseline.

## Screenshots

### Home Page
![IntelliDesk Home](screenshots/01-home.png)

### AI-Powered Feedback Analysis
![Feedback Analysis](screenshots/02-feedback-analysis.png)

### Customer Analytics Dashboard
![Analytics Dashboard](screenshots/03-dashboard.png)

### Semantic Search
![Semantic Search](screenshots/04-semantic-search.png)

### AI Customer Support Chatbot
![AI Chatbot](screenshots/05-ai-chatbot.png)

---

## Key Features

### 1. AI-Powered Feedback Analysis
- Upload customer feedback in PDF format.
- Extract and process feedback content.
- Classify customer experiences into four categories:
  - Excellent
  - Good
  - Need Improvements
  - Poor
- Generate confidence scores.
- Present structured feedback analysis and recommendations.

### 2. Semantic Search
- Search customer feedback using natural-language queries.
- Retrieve semantically relevant feedback records.
- Display similarity scores and supporting evidence.
- Explore customer concerns beyond exact keyword matching.

### 3. Customer Analytics Dashboard
- Monitor total feedback records.
- Track average classification confidence.
- Visualise customer experience distributions.
- Explore category-level performance.
- Identify recurring feedback keywords.
- Monitor feedback trends and recent records.
- Filter analytics by category and date.

### 4. AI Customer Support Chatbot
- Ask questions about available customer feedback.
- Retrieve relevant evidence using RAG.
- Generate context-aware responses.
- Support follow-up questions.
- Avoid treating unsupported information as established facts.

### 5. Evaluation & Benchmarking
- Evaluate classification performance.
- Measure precision, recall, F1-score, and accuracy.
- Evaluate retrieval performance.
- Compare RAG and No-RAG approaches.
- View detailed evaluation reports.

### 6. System Monitoring
- Monitor backend API availability.
- Check analysis, upload, search, analytics, and evaluation services.
- Inspect development and final benchmark availability.
- View service diagnostics.

---

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | Streamlit |
| Backend | FastAPI |
| Programming Language | Python |
| AI / LLM | Google Gemini |
| AI Framework | LangChain |
| Retrieval Architecture | Retrieval-Augmented Generation (RAG) |
| Data Processing | Pandas |
| Document Processing | PDF processing libraries |
| API Communication | REST APIs |

---

## System Architecture

IntelliDesk follows a modular frontend-backend architecture.

```text
                  USER
                   |
                   v
          STREAMLIT FRONTEND
                   |
       +-----------+-----------+
       |           |           |
    Analysis    Dashboard   AI Chatbot
       |           |           |
       +-----------+-----------+
                   |
                   v
             FASTAPI BACKEND
                   |
       +-----------+-----------+
       |           |           |
   PDF Upload   Analytics   Evaluation
       |
       v
  TEXT EXTRACTION
       |
       v
  AI CLASSIFICATION
       |
       v
  FEEDBACK STORAGE
       |
       v
  EMBEDDINGS & RETRIEVAL
       |
       v
       RAG
       |
       v
  EVIDENCE-GROUNDED
      RESPONSES
```

---

## Evaluation Results

The final benchmark produced the following results:

| Metric | RAG | No-RAG |
|---|---:|---:|
| Accuracy | 89.47% | 57.89% |
| Macro Precision | 95.00% | 38.33% |
| Macro Recall | 89.58% | 37.50% |
| Macro F1 | 91.38% | 34.06% |
| Weighted F1 | 89.44% | 50.34% |

### Key Findings

- RAG achieved approximately 31.58 percentage points higher accuracy than the No-RAG baseline.
- RAG achieved stronger macro precision, recall, and F1-score.
- Retrieval success rate was 100% in the evaluated RAG cases.
- Reference-only retrieval rate was 100%.
- Gold-category retrieval rate was approximately 94.74%.

**Evaluation note:** The final benchmark contained 20 records, of which 19 were evaluated in the reported RAG and No-RAG comparison. Results should therefore be interpreted in the context of this limited evaluation sample.

---

## Project Structure

```text
IntelliDesk/
│
├── backend/
│   ├── routes/
│   ├── services/
│   ├── models/
│   ├── evaluation/
│   ├── config.py
│   └── main.py
│
├── frontend/
│   ├── pages/
│   │   ├── home.py
│   │   ├── dashboard.py
│   │   ├── analysis.py
│   │   ├── search.py
│   │   ├── chatbot.py
│   │   ├── evaluation.py
│   │   └── system_status.py
│   │
│   ├── services/
│   └── app.py
│
├── screenshots/
│   ├── 01-home.png
│   ├── 02-feedback-analysis.png
│   ├── 03-dashboard.png
│   ├── 04-semantic-search.png
│   └── 05-ai-chatbot.png
│
├── README.md
└── ...
```

---

## Running the Project Locally

### Prerequisites

- Python 3.10 or later
- A Google Gemini API key
- Required Python dependencies

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd IntelliDesk
```

### 2. Configure environment variables

Create the required environment configuration and add your Gemini API key using the variable name expected by the backend configuration.

Never commit API keys or other secrets to GitHub.

### 3. Start the backend

```bash
uvicorn backend.main:app --reload
```

The FastAPI backend will be available locally at:

```text
http://127.0.0.1:8000
```

### 4. Start the frontend

Open another terminal:

```bash
cd frontend
streamlit run app.py
```

Open the local Streamlit URL displayed in the terminal.

---

## Future Enhancements

- More extensive evaluation datasets.
- Improved classification and retrieval quality.
- Customer issue prioritisation.
- Advanced sentiment and trend analysis.
- Production deployment and monitoring.
- Expanded reporting and visualisation capabilities.

---

## Project Objective

The objective of IntelliDesk is to demonstrate how modern AI techniques can transform customer feedback into structured, searchable, and actionable information.

By combining classification, semantic retrieval, analytics, and evidence-grounded conversational AI, IntelliDesk provides an integrated approach to customer support intelligence.

---

**IntelliDesk — Turning Customer Feedback into Intelligence.