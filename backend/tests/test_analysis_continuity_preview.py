"""Local preview flow for Analysis Section 04 exercises."""

import pytest
from fastapi.testclient import TestClient

from local_analysis_preview import app

client = TestClient(app)


@pytest.mark.parametrize(
    ("exercise", "level"),
    [
        ("continuity-classification", 1),
        ("continuity-classification", 2),
        ("continuity-classification", 3),
        ("straight-line-asymptotes", 1),
        ("straight-line-asymptotes", 2),
        ("straight-line-asymptotes", 3),
        ("root-approximation", 1),
        ("root-approximation", 2),
        ("root-approximation", 3),
    ],
)
def test_section_04_exercise_can_be_generated_and_revealed(exercise: str, level: int) -> None:
    response = client.post(
        "/analysis-preview/problems",
        json={"topic": "limits-and-continuity", "level": level, "exerciseType": exercise},
    )
    assert response.status_code == 200
    problem = response.json()
    assert problem["topic"] == "limits-and-continuity"
    assert problem["level"] == level
    assert isinstance(problem["statement"], str)
    assert (
        not {"answer", "answerLatex", "steps", "record", "generatorVersion", "code"}
        & problem.keys()
    )

    answer = client.post(f"/analysis-preview/problems/{problem['id']}/answer")
    solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution")
    assert answer.status_code == 200 and isinstance(answer.json()["answerLatex"], str)
    assert solution.status_code == 200 and len(solution.json()["steps"]) >= 2
