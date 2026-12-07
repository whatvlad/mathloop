"""The practice API accepts every selectable Analysis exercise type."""

from fastapi.testclient import TestClient

from app.api.practice import GenerateBody
from app.engine.topics import analysis_exercises
from local_analysis_preview import Generate as PreviewGenerate
from local_analysis_preview import app as preview_app


def test_all_analysis_exercise_modes_are_accepted_by_the_practice_api() -> None:
    for topic, exercises in analysis_exercises.EXERCISES.items():
        for exercise, levels in exercises.items():
            for level in levels:
                GenerateBody(topic=topic, difficulty=level, exerciseMode=exercise)
                PreviewGenerate(topic=topic, level=level, exerciseType=exercise)


def test_basic_integrals_topic_is_listed_in_local_preview() -> None:
    response = TestClient(preview_app).get("/analysis-preview/topics")
    assert response.status_code == 200
    assert "basic-integrals" in {item["slug"] for item in response.json()["items"]}
