import ollama

print("Analyzer loaded successfully")


def analyze_resume(resume_text, job_role):

    prompt = f"""
You are an Expert ATS Resume Reviewer, Technical Interview Coach, and Hiring Manager.

Analyze the following resume for the role of {job_role}.

=========================
ATS ANALYSIS SECTION
=========================

Provide:

ATS Score: <0-100>

Strengths:
- 3 points

Weaknesses:
- 3 points

Missing Skills:
- 3 points

Improvement Suggestions:
- 3 points

=========================
INTERVIEW QUESTIONS
=========================

IMPORTANT RULES:

1. Generate EXACTLY 10 QUESTIONS for EACH category.
2. NEVER write only category names.
3. Under every category, write all 10 questions.
4. Number every question.
5. Make questions relevant to the resume and target role.
6. Do NOT skip any category.
7. Do NOT write placeholders.
8. Do NOT write (8/10) or (6/10).
9. Every category MUST contain 10 complete interview questions.

Example:

Technical & Coding Questions

1. Explain Python decorators.
2. What is multithreading?
3. ...
10. ...

Generate the following categories:

1. Technical & Coding Questions

2. Data Structures & Algorithms (DSA)

3. Core Computer Science Fundamentals

4. System Design (High-Level & Low-Level)

5. Language-Specific Trivia

6. Behavioral & Situational Questions

7. Conflict Resolution

8. Handling Failure & Pressure

9. Teamwork & Leadership

10. Adaptability

11. Resume & Project Deep-Dives

12. Architecture & Decisions

13. Technical Challenges

14. Scope & Scale

15. HR, Cultural Fit & Behavioral Questions

16. Self-Introduction & Background

17. Motivation & Alignment

18. Strengths & Weaknesses

19. Logistics & Compensation

20. Quantitative Aptitude

Resume:

{resume_text}
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        options={
            "num_predict": 12000,
            "temperature": 0.3
        }
    )

    return response["message"]["content"]