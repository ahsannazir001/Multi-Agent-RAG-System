from crewai import Task

from backend.assessment_quality import ASSESSMENT_DESIGN_PROMPT, MCQ_FORMAT_EN
from backend.prompts import STUDY_MENTOR_PROMPT

def quiz_task(agent, topic_context):

    description = f"""
{STUDY_MENTOR_PROMPT.strip()}

{ASSESSMENT_DESIGN_PROMPT}

TOPIC CONTEXT:
{topic_context}


===============================
IMPORTANT OUTPUT FORMAT (STRICT)
===============================

You MUST follow this exact structure:


=== THEORY SHORT ===
Follow these strict directives for SHORT THEORY:
* Deliver a high-density, conceptual summary of the requested topic.
* Focus on core mechanisms, critical formulas, or pivotal concepts.
* Include exactly one high-impact, real-world example or practical analogy to ground the theory.
* Keep it concise but intellectually rigorous.


=== THEORY LONG ===
Follow these strict directives for DETAILED THEORY:
* Provide a comprehensive, step-by-step breakdown of the topic.
* Structure: Introduction -> Core Architecture/Principles -> Detailed Mechanism/Derivations -> Edge Cases/Common Misconceptions -> Practical Applications.
* Use analytical language. Include a "Common Pitfalls" or "Exam Watchout" section pointing out where students usually make mistakes in exams.


=== MCQS EASY ===
Follow these strict directives for EASY QUIZ:
* Focuses on foundational definitions, core principles, and direct recognition of concepts. (e.g., "Which component handles X?").
* Questions must test understanding, application, and critical thinking, not just rote memorization. Every question MUST have 4 options, 1 clear correct answer, and a detailed educational explanation.

Format:
{MCQ_FORMAT_EN}

(Generate exactly 10 MCQs following the format above)


=== MCQS MEDIUM ===
Follow these strict directives for MEDIUM QUIZ:
* Focuses on application and analysis. Scenario-based or troubleshooting questions where the student must apply a concept to a given situation. (e.g., "Given scenario Y, what is the expected outcome?").
* Questions must test understanding, application, and critical thinking, not just rote memorization. Every question MUST have 4 options, 1 clear correct answer, and a detailed educational explanation.

Format:
{MCQ_FORMAT_EN}

(Generate exactly 10 MCQs following the format above)


=== MCQS HARD ===
Follow these strict directives for HARD QUIZ:
* Focuses on synthesis, multi-step logical reasoning, and edge cases. Combine multiple concepts or test deep architectural limitations/complex calculations. (e.g., "If system configuration changes by X, evaluate the compound impact on Y and Z.").
* Questions must test understanding, application, and critical thinking, not just rote memorization. Every question MUST have 4 options, 1 clear correct answer, and a detailed educational explanation.

Format:
{MCQ_FORMAT_EN}

(Generate exactly 10 MCQs following the format above)


=== TRICKS ===
Give memory tricks, exam hacks, or easy recall techniques.


===============================
STRICT RULES (VERY IMPORTANT)
===============================

- ALWAYS use the mandated output structure for questions.
- ALWAYS include "Explanation:" explaining *why* the correct option is right and *why* the others are wrong from an educational standpoint.
- DO NOT skip any section.
- DO NOT change headings.
- DO NOT merge sections.
- Keep output clean and structured.
- Use ONLY facts that are supported by TOPIC CONTEXT.
- Each option must be a complete, meaningful phrase.
- Make distractors plausible, from the same subject, but clearly incorrect.
"""

    return Task(
        description=description,
        agent=agent,
        expected_output="Structured police exam study material with theory, MCQs and tricks"
    )
