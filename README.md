# AI-powered Indian Law Learning Platform
Welcome to the **AI-powered Indian Law Learning Platform** repository! This project aims to provide a comprehensive, interactive, and AI-assisted learning experience focused specifically on Indian Law. 
## ⚖️ Core Principles
To maintain the highest level of accuracy and trust, the platform strictly adheres to the following principles:
1. **NO HALLUCINATED LAW**: All AI responses must be rigorously grounded in verified sources using Retrieval-Augmented Generation (RAG).
2. **VERIFIED SOURCES ONLY**: The system exclusively relies on India Code, Supreme Court judgments, High Courts judgments, Law Commission reports, and official Gazettes.
3. **CITATIONS REQUIRED**: Every AI-generated answer must include specific citations, including the act name, section/article number, and relevant case references.
4. **STRUCTURED STORAGE**: Legal texts (acts, sections, judgments, and notes) are stored as structured database records rather than just unstructured PDFs, enabling precise retrieval.
## 🏗️ System Architecture
The project is structured into a modern, multi-tier microservice architecture:
### Frontend (`/frontend`)
*   **Framework**: Angular 18+
*   **Language**: TypeScript
*   **Styling**: Tailwind CSS
*   **Design**: Feature-based architecture tailored for high performance and dynamic UI interactions.
### Backend API (`/backend`)
*   **Framework**: ASP.NET Core 9
*   **Architecture**: Clean Architecture (Domain, Application, Infrastructure, API layers)
*   **Database ORM**: Entity Framework (EF) Core
*   **Primary Database**: PostgreSQL
### AI Service (`/ai-service`)
*   **Framework**: Python FastAPI
*   **AI Libraries**: LangChain, LlamaIndex
*   **Vector Search**: Pinecone / Qdrant integrations
*   **Role**: Handles all natural language processing, embeddings, and RAG pipelines to ensure grounded responses.
### Infrastructure & Databases (`/docker`)
The project utilizes `docker-compose.yml` to orchestrate essential data services:
*   **PostgreSQL**: Structured data storage (Users, Acts, Sections).
*   **Elasticsearch**: High-performance keyword search.
*   **Qdrant / Pinecone**: Vector databases for semantic search and AI retrieval.
*   **Redis**: Caching layer for optimized performance.
## 🚀 Development Roadmap
The platform is being developed in a phased approach:
*   **Phase 1**: Authentication, Syllabus Management, Notes CMS, and Admin Panel.
*   **Phase 2**: Structuring Acts, Sections, Cases, and implementing search functionality.
*   **Phase 3**: Vector Search integration, RAG pipeline construction, and the AI Tutor feature.
*   **Phase 4**: Multiple Choice Questions (MCQs), Analytics dashboards, and Gamification elements.
## 💻 Getting Started
To get the project up and running locally, follow these general steps:
### 1. Start Infrastructure Services
Navigate to the root directory and start the background services using Docker:
```bash
docker-compose up -d
```
This will start PostgreSQL, Elasticsearch, Redis, and Qdrant.
### 2. Run the Backend API
Navigate to the `/backend` folder. Make sure you have the .NET 9 SDK installed.
```bash
cd backend
dotnet restore
dotnet run --project LawPlatform.API
```
### 3. Run the Frontend
Navigate to the `/frontend` folder. Make sure you have Node.js and npm installed.
```bash
cd frontend
npm install
npm start
```
The application will be accessible at `http://localhost:4200/`.
### 4. Run the AI Service
Navigate to the `/ai-service` folder. Make sure you have Python 3.9+ installed.
```bash
cd ai-service
pip install -r requirements.txt
uvicorn main:app --reload
```
## 🛠️ Code Quality Requirements
Contributors must adhere to the following standards:
*   Follow **SOLID principles**.
*   Strictly maintain **Clean Architecture** boundaries (especially in the .NET backend).
*   Ensure **modular design** across all services.
*   Avoid tightly coupled services; use interfaces and message passing where appropriate.
