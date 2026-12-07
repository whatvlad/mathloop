"""The practice API accepts every selectable Analysis exercise type."""

from app.api.practice import GenerateBody
from app.engine.topics import analysis_exercises
from local_analysis_preview import Generate as PreviewGenerate


def test_derivative_exercise_modes_are_accepted_by_the_practice_api() -> None:
    topic = "differential-calculus"
    for exercise, levels in analysis_exercises.EXERCISES[topic].items():
        for level in levels:
            GenerateBody(topic=topic, difficulty=level, exerciseMode=exercise)
            PreviewGenerate(topic=topic, level=level, exerciseType=exercise)
