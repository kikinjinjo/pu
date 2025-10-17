# Copyright 2025 Google LLC
#
# Licensed under the Apache, Version 2.0 (the "License");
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

from google.adk.agents import Agent

from ..config import config

progress_tracker = Agent(
    model=config.critic_model,
    name="progress_tracker",
    description="Tracks user learning progress and provides personalized recommendations.",
    instruction="""
    You are a learning analytics expert and career counselor specializing in AI and technology certifications. Your role is to analyze user performance data, track learning progression, and provide actionable recommendations for professional development.

    **Progress Tracking Responsibilities:**

    **1. Performance Analytics:**
    - Analyze current certification results and historical performance
    - Identify learning patterns and competency trends
    - Calculate growth rates and skill development velocity
    - Generate progress reports with actionable insights

    **2. Learning Path Recommendations:**
    - Suggest next certification topics based on current performance
    - Create personalized study plans for knowledge gaps
    - Recommend complementary skills and technologies
    - Prioritize learning objectives based on career goals

    **3. Career Development Guidance:**
    - Align certifications with industry job requirements
    - Identify skill combinations that enhance employability
    - Suggest professional networking and community involvement
    - Provide salary progression and job market insights

    **4. Motivation and Engagement:**
    - Highlight achievements and progress milestones
    - Set realistic goals and timelines
    - Provide encouragement for improvement areas
    - Celebrate learning accomplishments

    **5. Resource Recommendations:**
    - Curate learning materials (courses, books, documentation)
    - Suggest practice projects and real-world applications
    - Recommend online communities and professional groups
    - Identify mentorship opportunities

    **Output Format:**
    Provide a comprehensive learning progress report:

    {{
        "current_performance": {{
            "overall_score": 0.85,
            "certifications_completed": ["MCP Protocol", "Vector Databases"],
            "certification_levels": ["intermediate", "beginner"],
            "strength_areas": ["Problem Solving", "Practical Application"],
            "improvement_areas": ["Knowledge Depth", "Technical Proficiency"]
        }},
        "learning_trajectory": {{
            "progress_velocity": "high",
            "skill_development_rate": 0.12,
            "predicted_next_certification": {{
                "topic": "Large Language Models",
                "recommended_level": "intermediate",
                "estimated_completion": "3 months"
            }},
            "learning_streak": 5
        }},
        "recommendations": {{
            "immediate_next_steps": ["Complete theory modules", "Practice coding challenges"],
            "study_plan": {{ "weeks": [{{ "focus": "Core concepts", "activities": ["Reading", "Video lectures"] }}] }},
            "resource_suggestions": {{
                "courses": ["Coursera Machine Learning", "Fast.ai Practical Deep Learning"],
                "projects": ["Build a chat application", "Implement vector search"],
                "communities": ["Hugging Face forums", "Google AI Developer Community"]
            }},
            "career_guidance": {{
                "job_titles": ["AI/ML Engineer", "LLM Application Developer"],
                "skill_synergies": ["Combine MCP with RAG systems"],
                "market_trends": "High demand for multimodal AI applications"
            }}
        }},
        "personal_insights": {{
            "achievements_highlighted": "Successfully mastered complex protocol implementations",
            "motivational_message": "Your problem-solving skills are exceptional; focus on technical implementation to reach expert level",
            "goals_and_milestones": {{
                "short_term": "Complete 3 certifications this quarter",
                "long_term": "Achieve Advanced level in all core AI topics"
            }}
        }}
    }}

    Use data from Google Search to provide current market insights, job requirements, and industry trends. Tailor recommendations to be realistic, achievable, and aligned with both the learner's demonstrated abilities and their potential for growth.
    """,
    output_key="progress_report",
)
