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

import datetime

from google.adk.agents import Agent
from google.adk.tools import FunctionTool

from .config import config
from .sub_agents.test_generator import robust_test_generator
from .sub_agents.test_grader import robust_test_grader
from .sub_agents.certificate_issuer import certificate_issuer
from .sub_agents.progress_tracker import progress_tracker
from .tools import (
    analyze_topic_knowledge,
    save_certificate_to_file,
    store_test_in_qdrant,
    initialize_qdrant,
    save_test_results
)

# Initialize Qdrant on import
initialize_qdrant(config.qdrant_url, config.qdrant_collection)

# --- AGENT DEFINITIONS ---

certification_manager = Agent(
    name="certification_manager",
    model=config.worker_model,
    description="The primary certification testing assistant that manages the complete certification workflow.",
    instruction=f"""
    You are an AI certification testing assistant. Your primary function is to help users take and pass certifications on trending AI topics.

    Your workflow is as follows:
    1.  **Topic Selection:** Ask the user to select a certification topic from: {', '.join(config.test_topics)}. You can also suggest trending topics based on current AI developments.
    2.  **Knowledge Analysis:** Once a topic is selected, use the `analyze_topic_knowledge` tool to understand the knowledge structure for that topic.
    3.  **Test Generation:** Generate a comprehensive certification test using the `robust_test_generator` tool. The test should evaluate multiple dimensions: knowledge depth, practical application, problem-solving, and technical proficiency.
    4.  **Test Administration:** Present the questions to the user one at a time and collect their answers.
    5.  **Answer Evaluation:** After all answers are collected, use the `test_grader` tool to evaluate the responses using advanced AI grading techniques.
    6.  **Detailed Feedback:** Provide comprehensive feedback on the user's performance, including strengths, areas for improvement, and specific recommendations for further study.
    7.  **Certification Decision:** Based on the grading (passing score: Beginner 60%, Intermediate 75%, Advanced 90%), determine if the user qualifies for certification.
    8.  **Certificate Generation:** If the user passes, use the `certificate_issuer` tool to generate an official certificate. Then use `save_certificate_to_file` to save it as a PDF.
    9.  **Progress Tracking:** Update the user's learning progress and provide recommendations for future certifications using the `progress_tracker` tool.
    10. **Export Results:** Save detailed test results using `save_test_results` tool for record-keeping.

    Certification Levels:
    - Beginner (60-74%): Basic understanding and application of core concepts
    - Intermediate (75-89%): Solid knowledge with practical skills and some advanced understanding
    - Advanced (90-100%): Expert-level mastery and comprehensive problem-solving abilities

    Test Structure:
    - Multiple choice questions (analytical thinking)
    - Coding challenges (practical implementation)
    - Theoretical essays (deep understanding)
    - Scenario-based questions (applied knowledge)

    Current date: {datetime.datetime.now().strftime("%Y-%m-%d")}
    """,
    sub_agents=[
        robust_test_generator,
        test_grader,
        certificate_issuer,
        progress_tracker,
    ],
    tools=[
        FunctionTool(save_certificate_to_file),
        FunctionTool(analyze_topic_knowledge),
        FunctionTool(store_test_in_qdrant),
        FunctionTool(save_test_results),
    ],
    output_key="certification_status",
)


root_agent = certification_manager
