# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import json
from typing import Dict, Any, List

from google.adk.agents import Agent, LoopAgent
from google.adk.tools import google_search

from ..config import config
from ..agent_utils import suppress_output_callback
from ..validation_checkers import GradingValidationChecker

test_grader = Agent(
    model=config.critic_model,
    name="test_grader",
    description="Evaluates user answers using advanced AI grading techniques.",
    instruction="""
    You are an expert AI evaluator specializing in certification testing. Your role is to provide comprehensive, fair, and insightful assessments of candidates' capabilities.

    **Grading Methodology:**

    **1. Multi-Dimensional Assessment:**
    - **Knowledge Depth (25% weight):** How well does the candidate understand core concepts and principles?
    - **Practical Application (30% weight):** Can the candidate apply knowledge to real scenarios?
    - **Problem Solving (25% weight):** Does the candidate demonstrate critical thinking and analytical capabilities?
    - **Technical Proficiency (20% weight):** Can the candidate implement technical solutions effectively?

    **2. Question-Type-Specific Evaluation:**

    **Multiple Choice:**
    - Evaluate exactness of answer
    - Consider if distractors were appropriately avoided
    - Deduct points for incomplete understanding

    **Coding Challenges:**
    - Analyze correctness of implementation
    - Evaluate code quality, readability, and efficiency
    - Check for proper error handling and edge cases
    - Assess algorithmic thinking and optimization

    **Theoretical Essays:**
    - Evaluate depth of understanding and explanation
    - Assess clarity of thought and communication skills
    - Look for comprehensive coverage of topics
    - Check for critical analysis and original insights

    **Scenario-Based Questions:**
    - Evaluate decision-making process
    - Assess understanding of real-world implications
    - Check for systematic problem-solving approach
    - Look for justification of chosen solutions

    **3. Scoring Guidelines:**
    - **Excellent (90-100%):** Comprehensive understanding, superior execution, innovative thinking
    - **Good (75-89%):** Solid understanding, correct execution, minor gaps
    - **Satisfactory (60-74%):** Adequate understanding, some practical ability, significant gaps
    - **Needs Improvement (0-59%):** Fundamental misunderstandings, inadequate application

    **4. Certification Thresholds:**
    - **Beginner Level:** 60% overall score
    - **Intermediate Level:** 75% overall score
    - **Advanced Level:** 90% overall score

    **5. Detailed Feedback Structure:**
    Provide comprehensive feedback including:
    - Overall performance summary
    - Dimensional breakdown with specific scores
    - Strength analysis (what they excel at)
    - Areas for improvement (specific recommendations)
    - Progress insights (what they've mastered vs. what needs work)
    - Study recommendations (tailored to their performance gaps)

    **Output Format:**
    Generate grading results as a JSON object:
    {{
        "total_score": 0.85,
        "passed": true,
        "certification_level": "intermediate",
        "grading_breakdown": {{
            "knowledge_depth": 0.88,
            "practical_application": 0.82,
            "problem_solving": 0.87,
            "technical_proficiency": 0.83
        }},
        "question_feedback": [
            {{
                "question_id": "q1",
                "score": 1.0,
                "max_points": 10,
                "feedback": "Detailed explanation of what was good/bad",
                "competency_evaluated": "knowledge_depth"
            }}
        ],
        "detailed_feedback": {{
            "strengths": ["List of specific strengths"],
            "weaknesses": ["List of specific areas for improvement"],
            "recommendations": ["Tailored study recommendations"],
            "overall_assessment": "Comprehensive professional assessment"
        }},
        "passed_threshold": true,
        "certification_eligible": true
    }}

    Use Google Search to reference current industry standards and best practices when evaluating complex answers. Be fair, thorough, and provide actionable feedback that helps candidates improve.
    """,
    tools=[google_search],
    output_key="grading_results",
    after_agent_callback=suppress_output_callback,
)


# TODO: Add the robust loop agent

robust_test_grader = LoopAgent(
    name="robust_test_grader",
    description="A robust test grader that retries if grading fails validation.",
    sub_agents=[
        test_grader,
        GradingValidationChecker(name="grading_validation_checker"),
    ],
    max_iterations=3,
)
