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
import json
import uuid
from typing import Dict, Any, List, Optional
from datetime import datetime
from pathlib import Path
import hashlib

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from sentence_transformers import SentenceTransformer
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch


# Initialize Qdrant client and embedding model
qdrant_client = None
embedding_model = None

def initialize_qdrant(url: str, collection_name: str):
    """Initialize Qdrant client and create collection if it doesn't exist."""
    global qdrant_client, embedding_model
    if qdrant_client is None:
        qdrant_client = QdrantClient(url=url)
        embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

        # Create collection if it doesn't exist
        try:
            qdrant_client.get_collection(collection_name)
        except Exception:
            qdrant_client.create_collection(
                collection_name=collection_name,
                vectors_config=VectorParams(size=384, distance=Distance.COSINE)
            )


def generate_test_id() -> str:
    """Generate a unique test ID."""
    return str(uuid.uuid4())


def save_certificate_to_file(certificate_data: Dict[str, Any], filename: str = None) -> Dict[str, Any]:
    """Generate and save a certification PDF."""
    if filename is None:
        filename = f"certificate_{certificate_data['certification_id']}.pdf"

    doc = SimpleDocTemplate(filename, pagesize=letter)

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'Title',
        parent=styles['Title'],
        fontSize=24,
        textColor=colors.blue,
        alignment=1,  # Center
    )

    content = []

    # Title
    content.append(Paragraph("CERTIFICATION AWARD", title_style))
    content.append(Spacer(1, 0.5 * inch))

    # Recipient name
    content.append(Paragraph(f"This certifies that", styles['Normal']))
    content.append(Spacer(1, 0.2 * inch))
    content.append(Paragraph(
        f"<b>{certificate_data['recipient_name']}</b>",
        ParagraphStyle('Name', parent=styles['Normal'], fontSize=16, alignment=1)
    ))
    content.append(Spacer(1, 0.2 * inch))

    # Certification details
    content.append(Paragraph("has successfully completed the certification in", styles['Normal']))
    content.append(Spacer(1, 0.2 * inch))
    content.append(Paragraph(
        f"<b>{certificate_data['topic']}</b>",
        ParagraphStyle('Topic', parent=styles['Normal'], fontSize=14)
    ))
    content.append(Spacer(1, 0.2 * inch))

    # Level and date
    content.append(Paragraph(f"Level: <b>{certificate_data['level']}</b>", styles['Normal']))
    content.append(Paragraph(f"Date: {certificate_data['date_awarded']}", styles['Normal']))
    content.append(Paragraph(f"Certification ID: {certificate_data['certification_id']}", styles['Normal']))

    # Score
    content.append(Spacer(1, 0.2 * inch))
    content.append(Paragraph(f"Score: {certificate_data['score']:.1%}", styles['Normal']))

    doc.build(content)

    return {
        "status": "success",
        "filename": filename,
        "certification_id": certificate_data['certification_id']
    }


def store_test_in_qdrant(test_data: Dict[str, Any], collection_name: str) -> Dict[str, Any]:
    """Store test data in Qdrant vector database."""
    if qdrant_client is None:
        return {"status": "error", "message": "Qdrant client not initialized"}

    # Create embedding for the test content
    test_content = f"{test_data.get('topic', '')} {test_data.get('description', '')}"
    try:
        embedding = embedding_model.encode([test_content])[0].tolist()

        test_id = generate_test_id()
        point = PointStruct(
            id=hashlib.md5(test_id.encode()).hexdigest()[:16],
            vector=embedding,
            payload={**test_data, "test_id": test_id}
        )

        qdrant_client.upsert(collection_name=collection_name, points=[point])
        return {"status": "success", "test_id": test_id}

    except Exception as e:
        return {"status": "error", "message": str(e)}


def retrieve_tests_from_qdrant(query: str, collection_name: str, limit: int = 5) -> Dict[str, Any]:
    """Retrieve similar tests from Qdrant based on semantic search."""
    if qdrant_client is None:
        return {"status": "error", "message": "Qdrant client not initialized"}

    try:
        query_embedding = embedding_model.encode([query])[0].tolist()

        search_results = qdrant_client.search(
            collection_name=collection_name,
            query_vector=query_embedding,
            limit=limit
        )

        tests = [result.payload for result in search_results]
        return {"status": "success", "tests": tests}

    except Exception as e:
        return {"status": "error", "message": str(e)}


def analyze_topic_knowledge(topic: str) -> Dict[str, Any]:
    """Analyze topic knowledge structure for test generation."""
    # This would normally integrate with Google Search or reference knowledge bases
    # For now, return a basic structure

    topic_structures = {
        "MCP Protocol": {
            "core_concepts": ["JSON-RPC", "Tool calling", "Resources", "Servers", "Clients"],
            "advanced_topics": ["Error handling", "Sampling", "Progress tracking"],
            "practical_skills": ["Server implementation", "Client integration", "Tool development"]
        },
        "Large Language Models (LLMs)": {
            "core_concepts": ["Transformers", "Attention mechanism", "Tokenization"],
            "advanced_topics": ["Fine-tuning", "Prompt engineering", "Hallucination"],
            "practical_skills": ["API integration", "Model deployment", "Evaluation"]
        },
        "Vector Databases": {
            "core_concepts": ["Embedding vectors", "Similarity search", "Indexing"],
            "advanced_topics": ["ANN algorithms", "Metadata filtering", "Scalability"],
            "practical_skills": ["Vector operations", "Database management", "Performance tuning"]
        }
    }

    return {
        "topic": topic,
        "knowledge_structure": topic_structures.get(topic, {
            "core_concepts": [],
            "advanced_topics": [],
            "practical_skills": []
        }),
        "analysis_complete": True
    }


def save_test_results(test_results: Dict[str, Any], filename: str = None) -> Dict[str, Any]:
    """Save detailed test results to a file."""
    if filename is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"test_results_{timestamp}.json"

    with open(filename, "w") as f:
        json.dump(test_results, f, indent=2, default=str)

    return {
        "status": "success",
        "filename": filename,
        "results_summary": {
            "total_score": test_results.get("total_score", 0),
            "passed": test_results.get("passed", False),
            "topic": test_results.get("topic", ""),
            "timestamp": test_results.get("timestamp", "")
        }
    }
