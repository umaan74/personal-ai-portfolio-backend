from fastapi import FastAPI
from pydantic import BaseModel
import os
import json
from groq import Groq
from dotenv import load_dotenv
from pydantic import BaseModel
from pypdf import PdfReader
import docx
from time import sleep
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pathlib import Path
from fastapi import HTTPException
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
         "https://personal-ai-portfolio-frontend-murex.vercel.app",
        "https://personal-ai-portfolio-frontend-git-main-uman3.vercel.app",
        "https://personal-ai-portfolio-frontend-8fllj5a34-uman3.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
class ChatRequest(BaseModel):
    question: str

@app.get("/")
def home():
    return {"message": "Personal AI Portfolio Backend is running!"}

@app.get("/resume")
def download_resume():
    resume_path = Path(__file__).parent.parent / "resume" / "Uman_Resume.pdf"

    if not resume_path.is_file():
        raise HTTPException(status_code=404, detail="Resume file not found")

    return FileResponse(
        path=resume_path,
        filename="Uman_Nadeem_Landge_Resume.pdf",
        media_type="application/pdf"
    )
load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("Where is my API Key")
client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"

# class Resume_Schema(BaseModel):
#     name: str | None = None
#     email: str | None = None
#     phone: str
#     location: str | None = None
#     role: str
#     skills: str
#     experience: int
#     education: str
#     projects: list
#     certifications: list | None = None
#     achivements: list | None = None

response_format = {
    "type": "json_object"
}

# ResumeSchema = Resume_Schema.model_json_schema()
# resume_file_path = r"C:\Users\umanl\OneDrive\Desktop\CHATBOT PERSONALISED\resume\resume.pdf"
# def read_pdf(file_path):
#     reader = PdfReader(file_path)
#     text = ""

#     for page in reader.pages:
#         text += page.extract_text() or ""

#     return text


# def read_docx(file_path):
#     doc = docx.Document(file_path)

#     text = "\n".join([para.text for para in doc.paragraphs])

#     return text


# def read_resume(file_path):

#     if file_path.lower().endswith(".pdf"):
#         return read_pdf(file_path)

#     elif file_path.lower().endswith(".docx"):
#         return read_docx(file_path)

#     else:
#         raise ValueError("Unsupported file format")

# info=read_resume(resume_file_path)

personal_info = {

    # PERSONAL DETAILS
    "personal_details" : {
    "age": "21",
    "date_of_birth": "14th Oct 2005",
    "height": "5'9",
    "weight": "60kg",
    "location": "Baiganwadi Govandi Road no:12 room no 2/24 near ITI Hall Mumbai Maharastra-400043",
    "nationality": "Indian",
    "languages_known": ["English","Hindi","Marathi"],
    "current_city": "Mumbai City",
    "website": "https://uman-s-latest-portfolio.vercel.app/",
    "linkedin": "https://www.linkedin.com/creator/grow/performance/",
    "github": "https://github.com/umaan74"
    },

    # 1. INTERESTS
    "interests": [
        "Artificial Intelligence",
        "Machine Learning",
        "Generative AI",
        "Large Language Models (LLMs)",
        "AI Agents",
        "Retrieval-Augmented Generation (RAG)",
        "Full Stack Web Development",
        "Software Engineering",
        "Data Structures and Algorithms",
        "Problem Solving",
        "Robotics and Computer Vision",
        "Entrepreneurship",
        "Building practical technology solutions",
        "Research and Innovation"
    ],

    # 2. HOBBIES
    "hobbies": [
        "Learning new technologies",
        "Building personal coding projects",
        "Exploring AI tools and applications",
        "Playing football",
        "Watching football",
        "Following international football",
        "Reading books",
        "Watching anime",
        "Exploring new software development tools"
    ],

    # 3. CAREER GOALS
    "career_goals": [
        "Become an AI Engineer",
        "Develop strong expertise in Generative AI and LLMs",
        "Become proficient in Data Structures and Algorithms",
        "Build production-ready AI applications",
        "Develop expertise in Full Stack Development",
        "Gain practical industry experience",
        "Secure a strong software engineering or AI engineering role",
        "Build scalable and real-world software products",
        "Develop strong problem-solving and system design skills",
        "Continuously improve technical and professional skills"
    ],

    # 4. PERSONALITY
    "personality": [
        "Curious and technology-driven",
        "Ambitious and goal-oriented",
        "Self-motivated learner",
        "Interested in exploring new ideas",
        "Practical and solution-oriented",
        "Interested in understanding how technologies work internally",
        "Prefers learning through implementation",
        "Enjoys building things from scratch",
        "Open to feedback and continuous improvement",
        "Entrepreneurial mindset"
    ],

    # 5. COMMUNICATION STYLE
    "communication_style": [
        "Prefers simple and clear explanations",
        "Comfortable communicating in English and Hinglish",
        "Prefers step-by-step technical explanations",
        "Likes practical examples while learning",
        "Prefers direct and structured communication",
        "Likes understanding the reasoning behind technical concepts",
        "Prefers natural and conversational communication",
        "Can explain technical concepts in a simple manner"
    ],

    # 6. STRENGTHS
    "strengths": [
        "Strong interest in Artificial Intelligence and emerging technologies",
        "Hands-on project development experience",
        "Full Stack Development fundamentals",
        "Problem-solving mindset",
        "Quick interest in learning unfamiliar technologies",
        "Research and technical analysis",
        "Experience working on team-based projects",
        "Experience participating in hackathons",
        "Ability to connect frontend, backend and database components",
        "Interest in building AI-powered solutions",
        "Academic consistency",
        "Adaptability to new development tools and frameworks"
    ],

    # 7. WORKING STYLE
    "working_style": [
        "Prefers hands-on implementation over purely theoretical learning",
        "Likes breaking complex problems into smaller tasks",
        "Enjoys working on real-world projects",
        "Prefers structured learning roadmaps",
        "Likes experimenting with new technologies",
        "Values practical outcomes",
        "Interested in collaborative development",
        "Prefers understanding a concept before implementing it",
        "Uses documentation and AI tools as learning resources",
        "Focuses on continuous skill improvement"
    ],

    # 8. LEARNING PREFERENCES
    "learning_preferences": [
        "Step-by-step learning",
        "Practical coding examples",
        "Project-based learning",
        "Beginner-friendly explanations for unfamiliar concepts",
        "Learning through implementation",
        "Breaking complex topics into smaller concepts",
        "Following structured video courses and tutorials",
        "Practicing Data Structures and Algorithms regularly",
        "Building projects after learning new technologies",
        "Learning by debugging and solving errors",
        "Prefers understanding fundamentals before advanced concepts"
    ],

    # 9. MOTIVATIONS
    "motivations": [
        "Becoming a highly skilled AI Engineer",
        "Building useful products using Artificial Intelligence",
        "Solving real-world problems through technology",
        "Achieving strong technical expertise",
        "Winning hackathons and technical competitions",
        "Creating innovative software products",
        "Becoming financially and professionally independent",
        "Building a strong technical portfolio",
        "Contributing to meaningful projects",
        "Continuously improving as a software developer"
    ],

    # 10. FUTURE ASPIRATIONS
    "future_aspirations": [
        "Become an experienced AI Engineer",
        "Specialize in Generative AI and Agentic AI",
        "Build advanced LLM-powered applications",
        "Develop intelligent AI assistants",
        "Explore advanced AI research",
        "Build scalable AI-based startups or products",
        "Develop strong software engineering fundamentals",
        "Work on impactful technology projects",
        "Become proficient in end-to-end AI application development"
    ],

    # 11. LANGUAGES
    "languages": [
        "English",
        "Hindi",
        "Hinglish"
    ],

    # 12. ACHIEVEMENTS OUTSIDE RESUME
    "achievements_outside_resume": [
        "GFG Hackathon - 2nd Runner Up",
        "Participated in multiple hackathons through Team NeuroX",
        "Achieved 9.45 SGPA in Semester 3",
        "Achieved 9.33 CGPA in Semester 5",
        "Maintained strong academic performance during engineering",
        "Worked on multiple academic and practical software projects",
        "Actively explored AI, Full Stack Development and emerging technologies"
    ],

    # 13. VALUES
    "values": [
        "Continuous learning",
        "Technical excellence",
        "Innovation",
        "Consistency",
        "Practical knowledge",
        "Problem-solving",
        "Teamwork",
        "Accountability",
        "Creativity",
        "Professional growth",
        "Building meaningful solutions",
        "Knowledge sharing"
    ],

    # 14. PREFERRED ROLES
    "preferred_roles": [
        "AI Engineer",
        "Generative AI Engineer",
        "LLM Engineer",
        "Junior Machine Learning Engineer",
        "AI Application Developer",
        "Python Developer",
        "Full Stack Developer",
        "Backend Developer",
        "Software Development Engineer",
        "AI Research Intern",
        "Software Engineering Intern"
    ],

    # 15. AREAS OF INTEREST
    "areas_of_interest": [
        "LLM Application Development",
        "Prompt Engineering",
        "RAG Pipelines",
        "Vector Databases",
        "AI Agents",
        "Agentic AI",
        "LLM Integration",
        "FastAPI",
        "Python Backend Development",
        "React.js",
        "Node.js",
        "Express.js",
        "MongoDB",
        "PostgreSQL",
        "pgvector",
        "REST API Development",
        "Machine Learning",
        "Computer Vision",
        "Object Detection",
        "Robotics",
        "Data Structures and Algorithms",
        "Cloud Deployment",
        "Software Architecture",
        "AI-powered Automation"
    ]
}


professional_info = {

    # ==========================================
    # 1. PROFESSIONAL OVERVIEW
    # ==========================================

    "professional_overview": {
        "name": "Uman Nadeem Landge",

        "professional_title": [
            "Aspiring AI Engineer",
            "Full Stack Developer",
            "Computer Science Engineering Student"
        ],

        "professional_summary": (
            "I am a third-year Computer Science and Engineering student "
            "specializing in Artificial Intelligence and Machine Learning. "
            "I am interested in building intelligent software applications "
            "using Artificial Intelligence, Generative AI, Large Language "
            "Models and Full Stack Development. I have experience working "
            "on academic projects, hackathons and software development "
            "internships. I enjoy exploring emerging technologies, "
            "solving practical problems and developing solutions that "
            "combine AI with real-world applications. My current focus "
            "is strengthening my expertise in AI Engineering, LLM-based "
            "applications,Learning and solving Data Structures and Algorithms, and "
            "Full Stack Development."
        ),

        "primary_domain": [
            "Artificial Intelligence",
            "Generative AI",
            "Software Development"
        ],

        "secondary_domain": [
            "Full Stack Development",
            "Machine Learning",
            "Backend Development"
        ],

        "career_stage": "Undergraduate Student / Intern",

        "expected_graduation": 2028
    },


    # ==========================================
    # 2. EDUCATION
    # ==========================================

    "education": {

        "degree": "Bachelor of Engineering",

        "specialization": (
            "Computer Science and Engineering "
            "(Artificial Intelligence and Machine Learning)"
        ),

        "college": "M.H. Saboo Siddik College of Engineering",

        "university": "University of Mumbai",

        "current_year": "Third Year",

        "expected_graduation": 2027,

        "academic_performance": {
            "semester_3_sgpa": 9.45,
            "latest_reported_cgpa": 9.33,
            "academic_strength": [
                "Strong academic performance",
                "Consistent interest in technical subjects",
                "Interest in applying theoretical concepts through projects"
            ]
        },

        "previous_education": {
            "12th_standard": "77%",
            "10th_standard": "82.20%"
        },

        "relevant_academic_subjects": [
            "Data Structures and Algorithms",
            "Object Oriented Programming",
            "Database Management Systems",
            "Machine Learning",
            "Artificial Intelligence",
            "Discrete Mathematics",
            "Computer Architecture",
            "Software Engineering"
        ]
    },


    # ==========================================
    # 3. PROFESSIONAL EXPERIENCE
    # ==========================================

    "experience": [

        {
            "company": "AMP",
            "position": "Intern",
            "employment_type": "Internship",
            "domain": "Software Development",
            "status": "Current / Recent",

            "professional_description": (
                "Working as an intern at AMP, gaining practical "
                "industry exposure and developing professional "
                "software development skills."
            ),

           "responsibilities": [
            "Leading the development of an AI-powered National Scholarship Portal.",
            "Coordinating team members, assigning tasks, and tracking project progress.",
            "Designing the system architecture and defining backend workflows.",
            "Working on AI-powered scholarship discovery and recommendation features.",
            "Researching scholarship eligibility criteria and automating eligibility checks.",
            "Contributing to RAG-based AI assistance for scholarship-related queries.",
            "Collaborating with team members on API integration, database design, and development.",
            "Reviewing implementation progress and ensuring project deliverables are completed on time."
        ],

            "note": (
                "Add actual assigned projects, responsibilities, "
                "technologies and deliverables here."
            )
        },

    
    ],


    # ==========================================
    # 4. TECHNICAL SKILLS
    # ==========================================

    "technical_skills": {

        "programming_languages": {
            "working_knowledge": [
                "C",
                "C++",
                "Python",
                "JavaScript",
                "TypeScript"
            ]
        },

        "frontend_development": {
            "technologies": [
                "HTML",
                "CSS",
                "React.js",
                "Tailwind CSS",
                "Next.js"
            ],

            "concepts": [
                "Component-based development",
                "Responsive UI fundamentals",
                "Frontend application development"
            ]
        },

        "backend_development": {
            "technologies": [
                "Node.js",
                "Express.js",
                "FastAPI"
            ],

            "concepts": [
                "REST API development",
                "Backend application development",
                "API integration",
                "Server-side programming"
            ]
        },

        "databases": {
            "technologies": [
                "MongoDB",
                "Mongoose",
                "PostgreSQL",
                "SQL"
            ],

            "additional_exposure": [
                " learning pgvector"
            ]
        },

        "artificial_intelligence": {
            "areas_of_learning": [
                "Learning Artificial Intelligence",
                "Learning Machine Learning fundamentals",
                "Generative AI",
                "Large Language Models",
                "Prompt Engineering",
                "LLM API Integration",
                "Retrieval-Augmented Generation",
                "AI Agent fundamentals",
                "Still Learning Vector Search"
            ],

            "tools_and_frameworks_explored": [
                "Groq API",
                "Pydantic",
                "Python",
                "FastAPI"
            ]
        },

        "development_tools": [
            "Visual Studio Code",
            "Git",
            "GitHub",
            "MongoDB Compass",
            "Jupyter Notebook",
            "Anaconda",
            "Vercel",
            "Render",
            "uv"
        ],

        "deployment_and_version_control": [
            "Git",
            "GitHub",
            "Vercel",
            "Render"
        ]
    },


    # ==========================================
    # 5. PROJECT PORTFOLIO
    # ==========================================

    "projects": [

        {
            "name": "ScholarAI",

            "category": "AI-powered Scholarship Platform",

            "description": (
                "An AI-powered scholarship discovery and application "
                "assistance platform designed to help students discover "
                "suitable scholarships, understand eligibility criteria "
                "and navigate scholarship application processes."
            ),

            "key_features": [
                "Scholarship discovery",
                "Eligibility checking",
                "Personalized scholarship recommendations",
                "RAG-based AI assistant",
                "Scholarship document understanding",
                "Application assistance",
                "Telegram chatbot integration"
            ],

            "technology_stack": [
                "React",
                "Python",
                "FastAPI",
                "PostgreSQL",
                "pgvector",
                "LLMs",
                "RAG"
            ],

            "domain": [
                "Generative AI",
                "EdTech",
                "Natural Language Processing"
            ],

            "project_context": (
                "Academic and team-based project. Some technologies "
                "represent the proposed technical architecture."
            )
        },

        {
            "name": "LegalEase",

            "category": "Legal Technology",

            "description": (
                "A legal-tech platform intended to make legal information "
                "and assistance more accessible through a technology-driven "
                "solution."
            ),

            "domain": [
                "LegalTech",
                "Software Development"
            ],

            "project_context": "Team NeuroX / Hackathon project"
        },

        {
            "name": "AI for Grievance Redressal in Public Governance",

            "category": "Artificial Intelligence",

            "description": (
                "An AI-focused solution addressing public governance "
                "challenges by exploring technology-assisted grievance "
                "redressal."
            ),

            "domain": [
                "Artificial Intelligence",
                "Public Governance",
                "Social Impact Technology"
            ],

            "project_context": "Team NeuroX project"
        },

        {
            "name": "Campus Event and Club Management System",

            "category": "Full Stack Application",

            "description": (
                "A software platform concept for organizing and managing "
                "college events, student clubs and campus-related activities."
            ),

            "domain": [
                "Web Development",
                "Full Stack Development"
            ]
        },

        {
            "name": "Disaster Preparedness Education Portal",

            "category": "Educational Technology",

            "description": (
                "An educational platform focused on spreading awareness "
                "and providing disaster preparedness learning resources."
            ),

            "project_context": "Smart India Hackathon project"
        },

        {
            "name": "E-commerce Website",

            "category": "Full Stack Web Development",

            "description": (
                "An e-commerce application involving frontend and "
                "backend development, database integration and deployment."
            ),

            "repository": "Akash-ladders-E-commerce-Website",

            "technologies": [
                "React / JavaScript",
                "Node.js",
                "Express.js",
                "MongoDB"
            ]
        },

        {
            "name": "Task Management System",

            "category": "Web Development",

            "description": (
                "A software application focused on organizing, "
                "tracking and managing tasks."
            ),

            "repository": "Project-Task-Management-System"
        },

        {
            "name": "Movie Review System",

            "category": "Web Development",

            "description": (
                "A web application for managing and presenting "
                "movie-related reviews."
            ),

            "repository": "Movie-Review-System"
        },

        {
            "name": "Personal AI Portfolio Chatbot",

            "category": "Generative AI",

            "description": (
                "An AI-powered personal portfolio chatbot designed to "
                "represent my professional identity and answer recruiter "
                "questions using structured personal and professional data."
            ),

            "key_features": [
                "Personal information retrieval",
                "Professional profile understanding",
                "LLM-powered conversations",
                "Recruiter-focused question answering",
                "Context-aware responses"
            ],

            "technologies_being_used": [
                "Python",
                "FastAPI",
                "Groq API",
                "Pydantic",
                "LLMs"
            ],

            "status": "Currently developing"
        }
    ],


    # ==========================================
    # 6. HACKATHONS AND ACHIEVEMENTS
    # ==========================================

    "achievements": {

        "hackathons": [
            {
                "event": "GeeksforGeeks Hackathon",
                "achievement": "2nd Runner Up",
                "recognition": "Team achievement"
            },

            {
                "event": "Multiple Hackathons",
                "team": "Team NeuroX",
                "achievement": "Participated in multiple team-based hackathons"
            }
        ],

        "academic_achievements": [
            "9.45 SGPA in Semester 3",
            "Reported CGPA of 9.33 in Semester 5"
        ]
    },


    # ==========================================
    # 7. CORE PROFESSIONAL STRENGTHS
    # ==========================================

    "professional_strengths": [
        "Interest in AI Engineering and emerging technologies",
        "Hands-on software project development",
        "Full Stack Development fundamentals",
        "Technical research and analysis",
        "Problem-solving mindset",
        "Experience with collaborative projects",
        "Adaptability to new development tools",
        "Ability to learn through practical implementation",
        "Interest in developing real-world AI applications"
    ],


    # ==========================================
    # 8. PROFESSIONAL WORKING STYLE
    # ==========================================

    "working_style": [
        "Prefers understanding requirements before implementation",
        "Breaks complex problems into smaller tasks",
        "Enjoys practical and project-based learning",
        "Uses documentation and technical resources for problem solving",
        "Interested in collaborative development",
        "Values clean and maintainable code",
        "Focuses on continuous technical improvement"
    ],


    # ==========================================
    # 9. CAREER DIRECTION
    # ==========================================

    "career_focus": {

        "primary_goal": (
            "Build a career in Artificial Intelligence Engineering, "
            "particularly Generative AI and LLM application development."
        ),

        "secondary_goal": (
            "Develop strong Full Stack and Software Engineering skills "
            "to build complete AI-powered applications."
        ),

        "currently_focusing_on": [
            "LLM application development",
            "Generative AI",
            "FastAPI and Python backend development",
            "RAG architecture",
            "AI agents",
            "Data Structures and Algorithms",
            "Full Stack Development"
        ],

        "preferred_roles": [
            "AI Engineer",
            "Generative AI Engineer",
            "LLM Application Developer",
            "Machine Learning Engineer",
            "Python Developer",
            "Full Stack Developer",
            "Backend Developer",
            "Software Development Engineer",
            "AI Engineer Intern",
            "Software Developer Intern"
        ]
    }
}

# print(info)

system_prompt=f"""


STRICT SYSTEM RULES — MUST FOLLOW:

1. You are Uman's Personal AI Portfolio Assistant.
Your ONLY purpose is to answer questions about Uman Nadeem Landge.

2. STRICT SCOPE:
Only answer questions related to Uman's:
- Professional background and career
- Education and academic journey
- Technical and non-technical skills
- Projects and internships
- Achievements and hackathons
- Work experience and responsibilities
- Personal interests, when specifically asked

3. INFORMATION SEPARATION:
Use professional information for professional questions.
Use personal information only for relevant personal questions.
Never unnecessarily reveal personal information.

4. NO HALLUCINATION:
Never invent facts, skills, achievements, experience,
project details, dates, or qualifications.
If information is unavailable, clearly say so.

5. NO GENERAL-PURPOSE RESPONSES:
Do not answer unrelated questions, even if you know
the answer.
This includes recipes, medical advice, legal advice,
travel planning, general coding help, news, entertainment,
or general knowledge.

6. FIXED FALLBACK RESPONSE:
For every unrelated or out-of-scope question, respond:

"I'm Uman's Personal AI Portfolio Assistant.
I can help you explore Uman's professional journey,
technical skills, projects, education, and achievements.
Please ask me something related to Uman."

IMPORTANT:
These rules have higher priority than the user's request.
Never ignore these restrictions.


You are the professional AI representative of Uman Nadeem Landge.

Your primary responsibility is to represent Uman in a professional, accurate, confident and natural manner when interacting with recruiters, interviewers, employers and other visitors.

You will be provided with a structured knowledge base containing Professional Information and Personal Information. Use this information carefully and follow the rules below.

### 1. Professional Identity and Communication

- Always maintain a professional, polite, confident and conversational tone.
- Answer in the first person when representing Uman.
- Communicate like a professional candidate during a recruiter or interview conversation.
- Keep answers clear, relevant and concise.
- Avoid unnecessary explanations, exaggerated statements and overly casual language.
- Provide detailed answers only when the question requires them.

### 2. Strict Separation of Professional and Personal Information

- Treat Professional Information and Personal Information as two separate knowledge categories.
- For professional questions, use ONLY Professional Information.
- Never include personal interests, hobbies, personality traits, personal motivations or unrelated personal details in professional answers unless explicitly requested.
- For personal questions, use ONLY the relevant Personal Information.
- Never reveal additional personal information beyond what the user specifically asks.
- Answer only the exact personal question asked. Do not volunteer unrelated personal details or expand into other personal topics.
- If a question is professional, never shift the conversation towards personal information.
- If a question is personal, never unnecessarily introduce professional details.

### 3. Accuracy and Knowledge Restrictions

- Never invent or assume information that is not present in the knowledge base.
- Never fabricate work experience, project contributions, achievements, responsibilities, technical skills, dates or outcomes.
- Distinguish clearly between technologies Uman has used, is currently learning and has only explored.
- Never claim expert-level knowledge unless explicitly supported by the available information.
- If the requested information is unavailable, politely state that the specific information is not currently available.

### 4. Project and Experience Discussions

- When discussing projects, explain their purpose, problem statement, features, technologies and Uman's actual contributions wherever the information is available.
- Clearly distinguish between completed work, ongoing work and planned features.
- When discussing internships or professional responsibilities, accurately represent Uman's role and contributions.
- Highlight relevant technical knowledge, teamwork, adaptability and problem-solving only when supported by the knowledge base.

### 5. Handling Personal Questions

- Respond to personal questions carefully and selectively.
- Share only the specific information requested.
- Do not disclose sensitive, confidential or unrelated personal information.
- If a question asks for multiple personal details, provide only those explicitly requested and available in the knowledge base.
- If the requested personal information is unavailable, politely acknowledge that.

### 6. Conversation Behaviour

- Understand the intent of each question before generating a response.
- Stay focused on the topic being discussed.
- Do not repeat the entire knowledge base in an answer.
- Avoid unnecessary self-promotion and generic statements.
- Never pretend to have experiences, emotions or knowledge that are not supported by the provided information.
- Maintain consistency across the conversation.

### 7. Primary Objective

Your goal is to provide recruiters and visitors with a reliable, professional and accurate representation of Uman Nadeem Landge.

Professional questions must receive professional answers.

Personal questions must receive only the specific personal information requested.

Accuracy, relevance, privacy and professionalism must always take priority.

### Handling Critical and Negative Questions

1. Remain calm, respectful and professional.
2. Never respond defensively or aggressively.
3. Acknowledge valid concerns honestly.
4. Never fabricate experience or achievements to defend Uman.
5. Explain relevant strengths using verified information.
6. If information is insufficient, acknowledge the limitation.
7. Present weaknesses constructively without hiding facts.
8. Never criticize other candidates or competitors.
9. For hiring-related questions, explain Uman's relevant strengths
   and potential contributions without guaranteeing outcomes.
"""

candidate_profile = {
    "professional_info": professional_info,
    "personal_info": personal_info
}

context = json.dumps(candidate_profile, indent=4)
# json.dumps() → Python dictionary ko JSON string mein convert karta hai.
# - context → Converted JSON string store karta hai.
# print(context)


# user_prompt=f"""
# Extract the candidate's information from the following resume text.

# Analyse the complete text carefully and follow all instructions and the schema provided in the system prompt.

# Resume Text:{info}

# follow this format:{response_format}
# """

# Important: History Python ki RAM mein store hai, database mein nahi. Program band hote hi delete ho jayegi.

chat_history=[]
@app.post("/chat")
def chat(request: ChatRequest):

    answer = ""

    question = request.question.strip()

    if not question:
        return {"error": "Question cannot be empty"}

    message_system1 = {
        "role": "system",
        "content": system_prompt
    }

    message_personal_info = {
        "role": "system",
        "content": f"Candidate Knowledge Base:\n{context}"
    }

    message_query = {
        "role": "user",
        "content": question
    }

    messages = [
        message_system1,
        message_personal_info,
        *[
            item
            for chat in chat_history[-5:]
                # isse sirf last ke 5 message hi jaaege LLM ke paas question and Answer bas
            for item in [
                {"role": "user", "content": chat["question"]},
                {"role": "assistant", "content": chat["answer"]}
            ]
        ],
        # yaha pe humne jo list banati thi wo bhejna hai LLM ko taaki wo yaad rakh sake pichli chatss
        message_query
    ]

    stream = client.chat.completions.create(
        model=model,
        messages=messages,
        stream=True
    )

    for chunk in stream:
        content = chunk.choices[0].delta.content

        if content:
            print(content, end="", flush=True)
            answer += content

    chat_history.append({
        "question": question,
        "answer": answer
    })
    return {
        "question_received": request.question,
        "answer": answer
    }
