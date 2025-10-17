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

import os
from dataclasses import dataclass
import os
from typing import Dict, Any

import google.auth

# To use AI Studio credentials:
# 1. Create a .env file in the /app directory with:
#    GOOGLE_GENAI_USE_VERTEXAI=FALSE
#    GOOGLE_API_KEY=PASTE_YOUR_ACTUAL_API_KEY_HERE
# 2. This will override the default Vertex AI configuration
_, project_id = google.auth.default()
os.environ.setdefault("GOOGLE_CLOUD_PROJECT", project_id)
os.environ.setdefault("GOOGLE_CLOUD_LOCATION", "global")
os.environ.setdefault("GOOGLE_GENAI_USE_VERTEXAI", "True")


@dataclass
class CertificationConfiguration:
    """Configuration for certification testing system.

    Attributes:
        critic_model (str): Model for evaluation and grading tasks.
        worker_model (str): Model for generation and planning tasks.
        qdrant_url (str): Qdrant server URL for vector database.
        qdrant_collection (str): Name of the Qdrant collection for tests.
        certificate_templates (Dict[str, str]): Certificate template configurations.
        grading_criteria (Dict[str, Any]): Grading criteria and weights.
        max_search_iterations (int): Maximum search iterations for research.
        test_topics (List[str]): List of available certification topics.
    """

    critic_model: str = "gemini-2.5-pro"
    worker_model: str = "gemini-2.5-flash"
    qdrant_url: str = "http://localhost:6333"
    qdrant_collection: str = "certification_tests"
    max_search_iterations: int = 5

    # Available certification topics
    test_topics: list = [
        "MCP Protocol",
        "Large Language Models (LLMs)",
        "Vector Databases",
        "Machine Learning Operations (MLOps)",
        "Prompt Engineering",
        "RAG Systems",
        "AI Ethics",
        "Neural Networks",
        "Natural Language Processing",
        "Generative AI"
    ]

    # Grading criteria weights
    grading_criteria: Dict[str, float] = {
        "knowledge_depth": 0.25,
        "practical_application": 0.30,
        "problem_solving": 0.25,
        "technical_proficiency": 0.20
    }

    # Certificate templates
    certificate_templates: Dict[str, Dict[str, Any]] = {
        "beginner": {
            "min_score": 0.60,
            "title": "Certified Beginner",
            "color": "#4CAF50"
        },
        "intermediate": {
            "min_score": 0.75,
            "title": "Certified Intermediate",
            "color": "#FF9800"
        },
        "advanced": {
            "min_score": 0.90,
            "title": "Certified Advanced",
            "color": "#9C27B0"
        }
    }


config = CertificationConfiguration()
