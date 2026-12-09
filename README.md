# AI-Driven Placement Preparation & Career Recommendation Portal

**An End-to-End Intelligent Campus Recruitment & Career Guidance Platform**  
*Developed for the B.Tech Computer Science and Engineering curriculum under the AI-Assisted Coding course.*

---

## 1. Executive Summary & Problem Statement

### 1.1 Problem Statement
In higher education institutions, campus placement drives are the cornerstone of student career transition. However, undergraduate engineering students face significant challenges:
1. **Uninformed Career Choices**: Students apply indiscriminately to software roles without analyzing their specific aptitude, programming languages, and strengths.
2. **Sub-optimal Resumes**: Resumes often omit key industry keywords, lack structured metrics, and fail applicant tracking system (ATS) filters.
3. **Skill Gaps**: Students are unaware of the delta between their university coursework and modern corporate engineering requirements (e.g., Docker, REST APIs, Microservices, Cloud).
4. **Scattered Preparation**: Aptitude practice, mock technical interviews, and job vacancy applications are fragmented across disjoint platforms.
5. **Placement Cell Overhead**: Institutional placement officers lack real-time predictive analytics to identify students needing intervention before companies visit campus.

### 1.2 Proposed Solution
The **AI-Driven Placement Preparation and Career Recommendation Portal** is a unified, full-stack, AI-integrated web platform that analyzes academic achievements, technical skills, certifications, PDF resumes, and timed aptitude evaluations to provide intelligent career guidance and improve campus placement conversion rates.

---

## 2. Technology Stack

| Layer | Technologies Used | Description |
| :--- | :--- | :--- |
| **Frontend** | React 18, Vite, JavaScript (ES6+), HTML5, CSS3 | Single Page Application (SPA) architecture |
| **Styling & UI** | Tailwind CSS, Lucide React Icons | Modern navy/purple dashboard aesthetics |
| **Analytics & Charts**| Recharts | Interactive radar charts, bar charts, and pie charts |
| **Backend** | Python 3.11+, FastAPI, Uvicorn | High-performance asynchronous REST API framework |
| **Database** | MongoDB (v7.0+ / v9.0+), PyMongo | Document-oriented NoSQL database with indexing |
| **AI / NLP Engine** | Google Gemini 2.5 Flash, PyPDF, Custom Heuristic NLP | Resume parsing, skill gap mapping, answer evaluation |
| **Security** | JWT (JSON Web Tokens), Passlib / Bcrypt | Stateless authentication & Role-Based Access Control |
| **DevOps & Container**| Docker, Docker Compose, Nginx | Multi-stage containerized deployment support |

---

## 3. System Architecture

```mermaid
flowchart TD
    subgraph Client ["Frontend (React + Vite + Tailwind)"]
        UI_Student["Student Workspace\n(Dashboard, Resume AI, Aptitude, Mock Interview, Job Drives)"]
        UI_Admin["Admin Placement Cell\n(Batch Analytics, Readiness Tiers, Student Directory)"]
        UI_Employer["Employer Portal\n(Drive Posting, Candidate Filtering by CGPA & Skills)"]
    end

    subgraph Security ["Security & Gateways"]
        JWT["JWT Bearer Authentication & RBAC Middleware"]
    end

    subgraph Backend ["Backend API (Python FastAPI)"]
        API_Auth["/api/auth (Login, Register, Session)"]
        API_Student["/api/student (Profile, Dashboard, Readiness)"]
        API_Resume["/api/resume (PDF Text Extraction & Scoring)"]
        API_Career["/api/career (Recommendation Engine)"]
        API_SkillGap["/api/skill-gap (Prerequisite Comparison)"]
        API_Aptitude["/api/aptitude (Question Bank & Evaluation)"]
        API_Interview["/api/interview (AI Answer Evaluator)"]
        API_Company["/api/companies (Job Matching & Applications)"]
        API_Admin["/api/admin (Metrics & Department Stats)"]
    end

    subgraph Intelligence ["AI & Scoring Engine"]
        Gemini["Google Gemini AI API\n(gemini-2.5-flash)"]
        NLP_Fallback["Deterministic Heuristic NLP Engine\n(Semantic Keyword Match, Word Density)"]
        Resume_Parser["Rule-Based Resume Scoring Engine (100 Pts Rubric)"]
    end

    subgraph Database ["MongoDB Database (ai_placement_portal)"]
        Col_Users[("users")]
        Col_Profiles[("student_profiles")]
        Col_Resumes[("resumes & resume_analyses")]
        Col_Aptitude[("aptitude_questions & results")]
        Col_Interview[("interview_sessions")]
        Col_Jobs[("companies & job_opportunities")]
        Col_Apps[("applications")]
    end

    Client --> JWT --> Backend
    Backend --> Intelligence
    Backend --> Database
```

---

## 4. Key Modules & Functional Specifications

### 4.1 Role-Based Access Control (RBAC)
- **Student**: Access to profile, resume upload, aptitude tests, interview coaching, career recommendations, and campus drive applications.
- **Admin**: Complete institutional dashboard showing cohort readiness %, average resume and aptitude scores, department analytics, and company relationship management.
- **Employer**: Post campus job opportunities, configure branch & CGPA cutoffs, and search candidate profiles matching required technical stacks.

### 4.2 AI Resume Analysis & Scoring (100-Point Rubric)
- Uploads and extracts raw text from PDF resumes using `pypdf`.
- Scans for 50+ programming languages, frameworks, databases, and DevOps tools.
- Evaluates educational degrees, detected CGPA/percentages, and recognized certifications.
- Computes an objective, transparent score out of 100:
  - **Technical Skills**: Up to 30 points.
  - **Projects & Work Experience**: Up to 25 points.
  - **Education & Academic Record**: Up to 20 points.
  - **Certifications**: Up to 15 points.
  - **Resume Structure & Contact Details**: Up to 10 points.
- Automatically merges newly detected skills into the student's profile and updates the student's **Placement Readiness Index**.

### 4.3 AI Career Recommendation Engine
- Synthesizes 6 distinct student signals:
  1. Academic CGPA & branch
  2. Detected technical skills and programming languages
  3. Validated certifications
  4. Software project experience
  5. Performance in aptitude tests
  6. Personal career interests
- Generates personalized recommendations for 10 roles: *Full Stack Developer, Software Developer, Data Scientist, Data Analyst, AI/ML Engineer, Cloud Engineer, DevOps Engineer, Cybersecurity Analyst, Network Engineer, Business Analyst*.
- Displays Career Match %, Required Skills, Missing Skills, and step-by-step Learning Roadmaps.

### 4.4 Skill Gap Analysis
- Interactive selector for target industry profiles.
- Generates visual comparison bar charts comparing possessed vs missing skills.
- Produces prioritized learning roadmaps to bridge critical technical gaps.

### 4.5 Aptitude Assessment Simulator
- Four assessment tracks:
  1. Quantitative Aptitude
  2. Logical Reasoning
  3. Verbal Ability
  4. Technical Aptitude (Core CS, DBMS, OS, DSA)
- Anti-cheating: Correct answers and explanations are **never exposed** in test requests.
- Live countdown timer with auto-submit or manual submit.
- Post-test review with complete solution explanations and score computation.

### 4.6 AI Interview Preparation Simulator
- **Technical Interview**: Questions covering Python, Java, Data Structures, DBMS, SQL, Operating Systems, Computer Networks, Web Development, and Artificial Intelligence.
- **HR Behavioral Interview**: Situational questions (*Tell me about yourself*, *Strengths & Weaknesses*, *Why hire you?*, *Conflict resolution*, *5-Year Plan*).
- Real-time evaluation powered by **Gemini AI** with an automatic **Heuristic NLP Fallback** when running offline.
- Generates:
  - Score out of 10
  - Clarity Score, Technical Depth Score, Confidence Score
  - Strengths & Actionable Areas for Improvement
  - Benchmark model answers for reference.

### 4.7 Campus Company & Job Matching
- Pre-seeded with leading campus hiring partners (TCS, Infosys, Google, Microsoft, AWS, Capgemini, Accenture, Wipro).
- Real-time eligibility checking against student's CGPA and branch.
- Computes Skill Match % against company requirements.
- 1-Click "Apply Now" button and application tracking desk.

---

## 5. Pre-Seeded Academic Demo Accounts

For immediate evaluation and live demonstration, the database includes pre-configured accounts:

| Role | Email Address | Password | Profile Description |
| :--- | :--- | :--- | :--- |
| **Student** | `student@placement.edu` | `Student@123` | **Rahul Sharma** (Final Year CSE, CGPA 8.45, Full Stack Profile) |
| **Admin** | `admin@placement.edu` | `Admin@123` | **Placement Director** (Full Placement Cell Telemetry Access) |
| **Employer**| `recruiter@tcs.com` | `Employer@123` | **TCS Campus Hiring Team** (Post Drives & Candidate Search) |
| **Student 2**| `priya.patel@student.edu` | `Student@123` | **Priya Patel** (Final Year CSE, CGPA 8.80, AI/ML Focus) |

> **Tip**: Click the **"Demo Accounts"** button in the portal navigation bar to log in with 1-click without typing!

---

## 6. Installation & Execution Guide (Windows / VS Code)

### Prerequisites
- **Python**: Version 3.11+ (Python 3.14 compatible)
- **Node.js**: Version 18+ (Node.js v24 compatible)
- **MongoDB**: Local MongoDB Server running on `mongodb://localhost:27017` OR MongoDB Atlas URI.

---

### Step 1: Clone or Open Project in VS Code
Open VS Code in the project root directory:
```bash
cd C:\Users\AKSHAYA\.gemini\antigravity\scratch\ai-placement-portal
```

---

### Step 2: Configure Environment Variables
Copy `.env.example` to `backend/.env`:
```powershell
copy .env.example backend\.env
```
*(Optional)* To enable Gemini AI for interview coaching, add your free API key in `backend/.env`:
```ini
GEMINI_API_KEY=your_gemini_api_key_here
```
> **Note**: If `GEMINI_API_KEY` is left blank, the portal automatically activates its intelligent heuristic NLP engine. No external API keys or paid accounts are required!

---

### Step 3: Run Database Seed Script
Populate MongoDB with demo users, question banks, companies, and jobs:
```powershell
cd backend
python app/seed.py
cd ..
```

---

### Step 4: Run the Application
You can run both servers simultaneously using any of the following methods:

#### Method A: 1-Click Batch Starter (Recommended for Windows)
Double-click `start_all.bat` or run:
```powershell
.\start_all.bat
```
This automatically launches the FastAPI backend on port 8000 and the React frontend on port 5173 in two separate terminal windows.

#### Method B: Separate VS Code Terminals

**Terminal 1 (Backend):**
```powershell
cd backend
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```
*Backend API Docs will be available at: `http://127.0.0.1:8000/docs`*

**Terminal 2 (Frontend):**
```powershell
cd frontend
npm run dev
```
*Frontend Portal will be available at: `http://localhost:5173`*

---

## 7. Running Backend Automated Tests

The backend includes a comprehensive 12-module test suite:
```powershell
cd backend
python tests/test_backend_api.py
```

### Verified Test Suite Results:
- `test_health_check` &bull; **PASS**
- `test_login_student` &bull; **PASS**
- `test_login_admin` &bull; **PASS**
- `test_login_employer` &bull; **PASS**
- `test_student_dashboard` &bull; **PASS**
- `test_career_recommendations` &bull; **PASS**
- `test_skill_gap_analysis` &bull; **PASS**
- `test_aptitude_questions_and_submission` &bull; **PASS**
- `test_interview_evaluation` &bull; **PASS**
- `test_company_matching` &bull; **PASS**
- `test_admin_metrics` &bull; **PASS**
- `test_resume_upload_and_analysis` &bull; **PASS**

---

## 8. Sample PDF Resumes for Live Demonstration

Two pre-generated, realistic resumes are included in `sample_resumes/` for testing the Resume Analyzer:
1. `sample_resumes/Rahul_Sharma_Software_Engineer.pdf`
2. `sample_resumes/Priya_Patel_Data_Scientist.pdf`

To test:
1. Log in as Student (`student@placement.edu`).
2. Navigate to **AI Resume Analyzer**.
3. Upload `Rahul_Sharma_Software_Engineer.pdf`.
4. Observe real-time PDF text extraction, 100-point rubric score breakdown, detected skill badges, and personalized improvement suggestions!

---

## 9. Academic Project Submission Details

- **Project Title**: AI-Driven Placement Preparation and Career Recommendation Portal
- **Course**: B.Tech Computer Science and Engineering
- **Subject**: AI-Assisted Coding
- **Architecture**: Modular Client-Server (REST API + SPA + NoSQL)
- **Evaluation Criteria Met**:
  - Full-stack CRUD with role-based access control.
  - Deterministic + AI-powered NLP scoring algorithms.
  - Complete integration of all 10 specified portal modules.
  - 100% verified test suite with 0 missing endpoints or broken links.
