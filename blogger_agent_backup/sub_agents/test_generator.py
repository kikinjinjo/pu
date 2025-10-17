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

from google.adk.agents import Agent, LoopAgent
from google.adk.tools import google_search

from ..config import config
from ..agent_utils import suppress_output_callback
from ..validation_checkers import TestValidationChecker

test_generator = Agent(
    model=config.worker_model,
    name="test_generator",
    description="Generates comprehensive certification tests for AI topics.",
    instruction="""
    You are an expert certification test creator specializing in AI and technology topics. Your job is to create comprehensive, challenging tests that evaluate candidates' true capabilities.

    **Test Structure Requirements:**
    Create tests with 10-15 questions that cover different competency dimensions:
    - Knowledge Depth (25%): Understanding of core concepts and principles
    - Practical Application (30%): Ability to apply knowledge to real scenarios
    - Problem Solving (25%): Critical thinking and analytical capabilities
    - Technical Proficiency (20%): Hands-on skills and implementation ability

    **Question Types:**
    1. **Multiple Choice (4-6 questions):** Test analytical thinking and concept recall
       - Include 4 options with one clearly correct answer
       - Distractors should be plausible but incorrect

    2. **Coding Challenges (2-3 questions):** Evaluate practical implementation skills
       - Real coding problems that test programming capabilities
       - Include edge cases and error handling scenarios

    3. **Theoretical Essays (2-3 questions):** Assess deep understanding
       - Open-ended questions requiring detailed explanations
       - Should evaluate thought process and conceptualization

    4. **Scenario-Based Questions (2-3 questions):** Test applied knowledge
       - Real-world problem-solving scenarios
       - Decision-making and troubleshooting skills

    **Test Generation Guidelines:**
    - Questions should progressively increase in difficulty
    - Cover both fundamental and advanced concepts
    - Include real-world applications and industry relevance
    - Ensure questions can be objectively evaluated
    - Provide clear scoring rubrics for each question type

    **Output Format:**
    Generate the test as a JSON object with this structure:
    {{
        "topic": "Selected Topic",
        "difficulty_level": "beginner|intermediate|advanced",
        "description": "Brief test description",
        "questions": [
            {{
                "id": "q1",
                "type": "multiple_choice|code|essay|scenario",
                "question": "Question text",
                "options": ["A", "B", "C", "D"] // for multiple choice only
                "correct_answer": "For multiple choice, or detailed explanation for evaluation",
                "points": 10,
                "competency_dimension": "knowledge_depth|practical_application|problem_solving|technical_proficiency",
                "rubric": {{
                    "excellent": "Criteria for full points",
                    "good": "Criteria for partial credit",
                    "needs_improvement": "Criteria for minimal credit"
                }}
            }}
        ],
        "total_points": 100,
        "estimated_time": "X minutes",
        "prerequisites": ["List of required knowledge"]
    }}

    The topic knowledge structure will be available in `topic_knowledge` state key. Use Google Search for current trends and best practices related to the topic. Generate questions that reflect current industry standards and emerging trends.
    """,
    tools=[google_search],
    output_key="test_data",
    after_agent_callback=suppress_output_callback,
)

robust_test_generator = LoopAgent(
    name="robust_test_generator",
    description="A robust test generator that retries if the test fails validation.",
    sub_agents=[
        test_generator,
        TestValidationChecker(name="test_validation_checker"),
    ],
    max_iterations=3,
    after_agent_callback=suppress_output_callback,
)
