import os
from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

SAMPLE_DIR = Path(__file__).resolve().parent / "sample_resumes"
SAMPLE_DIR.mkdir(parents=True, exist_ok=True)

def generate_resume_1():
    pdf_path = SAMPLE_DIR / "Rahul_Sharma_Software_Engineer.pdf"
    doc = SimpleDocTemplate(str(pdf_path), pagesize=letter, rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)
    styles = getSampleStyleSheet()

    title_style = ParagraphStyle('TitleStyle', parent=styles['Heading1'], fontSize=20, leading=24, textColor=colors.HexColor('#1e293b'))
    subtitle_style = ParagraphStyle('SubStyle', parent=styles['Normal'], fontSize=10, leading=14, textColor=colors.HexColor('#64748b'))
    section_style = ParagraphStyle('SecStyle', parent=styles['Heading2'], fontSize=12, leading=16, textColor=colors.HexColor('#2563eb'), spaceBefore=8, spaceAfter=4)
    body_style = ParagraphStyle('BodyStyle', parent=styles['Normal'], fontSize=9, leading=13, textColor=colors.HexColor('#334155'))
    bold_style = ParagraphStyle('BoldStyle', parent=styles['Normal'], fontSize=9, leading=13, textColor=colors.HexColor('#0f172a'), fontName="Helvetica-Bold")

    story = []

    story.append(Paragraph("RAHUL SHARMA", title_style))
    story.append(Paragraph("Email: student@placement.edu | Phone: +91 9876543210 | LinkedIn: linkedin.com/in/rahulsharma | GitHub: github.com/rahulsharma", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#cbd5e1'), spaceBefore=6, spaceAfter=8))

    story.append(Paragraph("CAREER OBJECTIVE", section_style))
    story.append(Paragraph("Passionate Final Year Computer Science student seeking a Software Development Engineer role. Proficient in full-stack web applications, RESTful microservices, database design, and cloud deployments.", body_style))

    story.append(Paragraph("EDUCATION", section_style))
    story.append(Paragraph("<b>Bachelor of Technology (B.Tech) in Computer Science and Engineering</b>", bold_style))
    story.append(Paragraph("University College of Engineering | 2022 - 2026 | <b>CGPA: 8.45 / 10.0</b>", body_style))
    story.append(Paragraph("<b>Intermediate (12th Standard)</b>: 89.2% | <b>Secondary School (10th Standard)</b>: 91.5%", body_style))

    story.append(Paragraph("TECHNICAL SKILLS", section_style))
    story.append(Paragraph("<b>Programming Languages</b>: Python, Java, JavaScript, C++, SQL, HTML, CSS", body_style))
    story.append(Paragraph("<b>Frameworks & Libraries</b>: React.js, Node.js, Express, FastAPI, Django, Tailwind CSS", body_style))
    story.append(Paragraph("<b>Databases & Tools</b>: MongoDB, MySQL, PostgreSQL, Git, GitHub, Docker, Linux, REST API", body_style))
    story.append(Paragraph("<b>Core CS Competencies</b>: Data Structures & Algorithms, Object Oriented Programming (OOP), DBMS, Operating Systems, Computer Networks", body_style))

    story.append(Paragraph("PROJECTS", section_style))
    story.append(Paragraph("<b>1. AI-Driven Campus Placement Portal</b> (React, Python FastAPI, MongoDB, Docker)", bold_style))
    story.append(Paragraph("&bull; Architected full-stack career readiness portal with automated resume parser and aptitude assessment simulator.<br/>&bull; Implemented JWT token authentication and role-based access control for Students, Admins, and Employers.<br/>&bull; Designed responsive dashboard with Recharts analytics displaying department-wise placement metrics.", body_style))
    story.append(Spacer(1, 4))
    story.append(Paragraph("<b>2. Distributed File Integrity Verification Engine</b> (Python, Hashlib, FastAPI)", bold_style))
    story.append(Paragraph("&bull; Built industrial file tampering detection engine using CRC32 and SHA-256 cryptographic hashes.<br/>&bull; Benchmarked 100MB+ logs processing in sub-second latency with detailed anomaly inspection reports.", body_style))

    story.append(Paragraph("INTERNSHIP EXPERIENCE", section_style))
    story.append(Paragraph("<b>Software Engineering Intern</b> | TechCorp Solutions (June 2025 - August 2025)", bold_style))
    story.append(Paragraph("&bull; Developed and consumed RESTful APIs in Node.js and MongoDB serving 5,000+ daily active users.<br/>&bull; Reduced query response latency by 35% using database indexing and caching strategies.<br/>&bull; Participated in daily Agile standups, code reviews, and Git CI/CD pipelines.", body_style))

    story.append(Paragraph("CERTIFICATIONS", section_style))
    story.append(Paragraph("&bull; <b>AWS Certified Cloud Practitioner</b> - Amazon Web Services (2025)", body_style))
    story.append(Paragraph("&bull; <b>Meta Front-End Developer Professional Certificate</b> - Coursera (2024)", body_style))

    doc.build(story)
    print(f"[OK] Generated {pdf_path}")

def generate_resume_2():
    pdf_path = SAMPLE_DIR / "Priya_Patel_Data_Scientist.pdf"
    doc = SimpleDocTemplate(str(pdf_path), pagesize=letter, rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)
    styles = getSampleStyleSheet()

    title_style = ParagraphStyle('TitleStyle', parent=styles['Heading1'], fontSize=20, leading=24, textColor=colors.HexColor('#1e293b'))
    subtitle_style = ParagraphStyle('SubStyle', parent=styles['Normal'], fontSize=10, leading=14, textColor=colors.HexColor('#64748b'))
    section_style = ParagraphStyle('SecStyle', parent=styles['Heading2'], fontSize=12, leading=16, textColor=colors.HexColor('#7c3aed'), spaceBefore=8, spaceAfter=4)
    body_style = ParagraphStyle('BodyStyle', parent=styles['Normal'], fontSize=9, leading=13, textColor=colors.HexColor('#334155'))
    bold_style = ParagraphStyle('BoldStyle', parent=styles['Normal'], fontSize=9, leading=13, textColor=colors.HexColor('#0f172a'), fontName="Helvetica-Bold")

    story = []

    story.append(Paragraph("PRIYA PATEL", title_style))
    story.append(Paragraph("Email: priya.patel@student.edu | Phone: +91 9876501234 | Bengaluru, India", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#cbd5e1'), spaceBefore=6, spaceAfter=8))

    story.append(Paragraph("CAREER OBJECTIVE", section_style))
    story.append(Paragraph("Results-oriented B.Tech Computer Science graduate specializing in Artificial Intelligence, Machine Learning, and Data Analytics.", body_style))

    story.append(Paragraph("EDUCATION", section_style))
    story.append(Paragraph("<b>Bachelor of Technology (B.Tech) in Computer Science</b>", bold_style))
    story.append(Paragraph("University College of Engineering | <b>CGPA: 8.80 / 10.0</b>", body_style))
    story.append(Paragraph("Secondary School (10th): 94.0% | Intermediate (12th): 92.5%", body_style))

    story.append(Paragraph("TECHNICAL SKILLS", section_style))
    story.append(Paragraph("<b>Languages</b>: Python, SQL, R, JavaScript, C++", body_style))
    story.append(Paragraph("<b>Machine Learning & Data</b>: TensorFlow, PyTorch, Scikit-Learn, Pandas, NumPy, NLP, Deep Learning", body_style))
    story.append(Paragraph("<b>Databases & Cloud</b>: MongoDB, PostgreSQL, Google Cloud, Docker, Git", body_style))

    story.append(Paragraph("PROJECTS", section_style))
    story.append(Paragraph("<b>1. Automated Customer Churn Prediction System</b> (Python, Scikit-Learn, Pandas)", bold_style))
    story.append(Paragraph("&bull; Trained XGBoost classifier achieving 89% accuracy on 50,000 historical telecom records.<br/>&bull; Deployed interactive Streamlit dashboard for real-time risk predictions.", body_style))

    story.append(Paragraph("<b>2. NLP Clinical Sentiment & Entity Classifier</b> (Python, PyTorch, Transformers)", bold_style))
    story.append(Paragraph("&bull; Fine-tuned DistilBERT transformer model for medical diagnosis classification with 92% F1-score.", body_style))

    story.append(Paragraph("CERTIFICATIONS", section_style))
    story.append(Paragraph("&bull; <b>Google Cloud Certified Associate Cloud Engineer</b> - Google Cloud (2025)", body_style))
    story.append(Paragraph("&bull; <b>Deep Learning Specialization</b> - DeepLearning.AI / Coursera (2024)", body_style))

    doc.build(story)
    print(f"[OK] Generated {pdf_path}")

if __name__ == "__main__":
    generate_resume_1()
    generate_resume_2()
