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

from typing import AsyncGenerator
import json

from google.adk.agents import BaseAgent
from google.adk.agents.invocation_context import InvocationContext
from google.adk.events import Event, EventActions


class TestValidationChecker(BaseAgent):
    """Checks if the generated test is valid."""

    async def _run_async_impl(
        self, context: InvocationContext
    ) -> AsyncGenerator[Event, None]:
        test_data = context.session.state.get("test_data")
        if test_data and isinstance(test_data, dict):
            # Validate test structure
            required_fields = ["topic", "questions", "difficulty_level"]
            if all(field in test_data for field in required_fields):
                # Check if questions list is not empty
                if test_data.get("questions") and len(test_data["questions"]) > 0:
                    yield Event(
                        author=self.name,
                        actions=EventActions(escalate=True),
                    )
                    return
        yield Event(author=self.name)


class AnswerValidationChecker(BaseAgent):
    """Checks if the user answers are complete."""

    async def _run_async_impl(
        self, context: InvocationContext
    ) -> AsyncGenerator[Event, None]:
        user_answers = context.session.state.get("user_answers")
        test_data = context.session.state.get("test_data")

        if user_answers and test_data:
            # Check if all questions have been answered
            total_questions = len(test_data.get("questions", []))
            answered_questions = len(user_answers) if isinstance(user_answers, dict) else 0

            if answered_questions >= total_questions:
                yield Event(
                    author=self.name,
                    actions=EventActions(escalate=True),
                )
                return
        yield Event(author=self.name)


class GradingValidationChecker(BaseAgent):
    """Checks if the grading evaluation is complete."""

    async def _run_async_impl(
        self, context: InvocationContext
    ) -> AsyncGenerator[Event, None]:
        grading_results = context.session.state.get("grading_results")
        if grading_results and isinstance(grading_results, dict):
            # Check for required grading fields
            required_fields = ["total_score", "passed", "detailed_feedback"]
            if all(field in grading_results for field in required_fields):
                yield Event(
                    author=self.name,
                    actions=EventActions(escalate=True),
                )
                return
        yield Event(author=self.name)


class CertificateValidationChecker(BaseAgent):
    """Checks if certificate data is ready for generation."""

    async def _run_async_impl(
        self, context: InvocationContext
    ) -> AsyncGenerator[Event, None]:
        certificate_data = context.session.state.get("certificate_data")
        if certificate_data and isinstance(certificate_data, dict):
            # Check for required certificate fields
            required_fields = ["recipient_name", "topic", "score", "certification_id", "date_awarded"]
            if all(field in certificate_data for field in required_fields):
                yield Event(
                    author=self.name,
                    actions=EventActions(escalate=True),
                )
                return
        yield Event(author=self.name)
