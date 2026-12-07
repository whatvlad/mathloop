"""Account-free preview stays isolated and reveals private fields only on request."""

import pytest
import sympy as sp
from fastapi.testclient import TestClient

from local_analysis_preview import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_preview_request_window():
    from local_analysis_preview import _lock, _requests

    with _lock:
        _requests.clear()


def test_remaining_domain_family_selection_keeps_solution_private():
    for exercise in ("domain-arccot-affine", "domain-quadratic-rational"):
        response = client.post(
            "/analysis-preview/problems",
            json={"topic": "functions-and-sequences", "level": 1, "exerciseType": exercise},
        )
        assert response.status_code == 200
        problem = response.json()
        assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
        solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
        assert solution["steps"][-1]["visual"]["layout"] == "number-line"


def test_piecewise_domain_direct_selection_is_private():
    response = client.post(
        "/analysis-preview/problems",
        json={"topic": "functions-and-sequences", "level": 3, "exerciseType": "domain-piecewise"},
    )
    assert response.status_code == 200
    problem = response.json()
    assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
    solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
    assert solution["steps"][-1]["visual"]["layout"] == "number-line"


def test_arcsin_square_selection_keeps_solution_private():
    response = client.post(
        "/analysis-preview/problems",
        json={
            "topic": "functions-and-sequences",
            "level": 3,
            "exerciseType": "domain-arcsin-square",
        },
    )
    assert response.status_code == 200
    problem = response.json()
    assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
    solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
    assert solution["steps"][-1]["visual"]["layout"] == "number-line"


def test_arccos_square_selection_keeps_solution_private():
    response = client.post(
        "/analysis-preview/problems",
        json={
            "topic": "functions-and-sequences",
            "level": 2,
            "exerciseType": "domain-arccos-square",
        },
    )
    assert response.status_code == 200
    problem = response.json()
    assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
    solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
    assert solution["steps"][-1]["visual"]["layout"] == "number-line"


def test_arctan_rational_selection_keeps_solution_private():
    response = client.post(
        "/analysis-preview/problems",
        json={
            "topic": "functions-and-sequences",
            "level": 1,
            "exerciseType": "domain-arctan-rational",
        },
    )
    assert response.status_code == 200
    problem = response.json()
    assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
    solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
    assert len(solution["steps"][-1]["visual"]["paths"]) == 2


def test_arcsin_affine_selection_keeps_solution_private():
    response = client.post(
        "/analysis-preview/problems",
        json={
            "topic": "functions-and-sequences",
            "level": 1,
            "exerciseType": "domain-arcsin-affine",
        },
    )
    assert response.status_code == 200
    problem = response.json()
    assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
    solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
    assert solution["steps"][-1]["visual"]["layout"] == "number-line"


def test_rational_selection_keeps_solution_private():
    response = client.post(
        "/analysis-preview/problems",
        json={"topic": "functions-and-sequences", "level": 2, "exerciseType": "domain-rational"},
    )
    assert response.status_code == 200
    problem = response.json()
    assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
    solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
    assert len(solution["steps"][-1]["visual"]["paths"]) == 3


def test_root_rational_selection_keeps_solution_private():
    response = client.post(
        "/analysis-preview/problems",
        json={
            "topic": "functions-and-sequences",
            "level": 1,
            "exerciseType": "domain-root-rational",
        },
    )
    assert response.status_code == 200
    problem = response.json()
    assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
    solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
    assert solution["steps"][-1]["visual"]["layout"] == "number-line"


def test_quartic_selection_keeps_visual_private_until_reveal():
    response = client.post(
        "/analysis-preview/problems",
        json={"topic": "functions-and-sequences", "level": 1, "exerciseType": "domain-quartic"},
    )
    assert response.status_code == 200
    problem = response.json()
    assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
    solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
    assert solution["steps"][-1]["visual"]["layout"] == "number-line"


@pytest.mark.parametrize("variant_parity", [0, 1])
def test_inverse_quadratic_choice_stages_given_and_solved_graphs(variant_parity, monkeypatch):
    import local_analysis_preview as preview
    from app.engine import practice as engine
    from app.engine.analysis_inverse_quadratic_solution import VERSION

    generator = engine._registry().get(VERSION)
    seed = next(
        candidate
        for candidate in range(200)
        if generator.draw(candidate).variant % 2 == variant_parity
    )
    monkeypatch.setattr(preview.secrets, "randbelow", lambda _limit: seed)

    response = client.post(
        "/analysis-preview/problems",
        json={
            "topic": "functions-and-sequences",
            "level": 1,
            "exerciseType": "inverse-quadratic",
        },
    )
    assert response.status_code == 200
    problem = response.json()
    assert not {"steps", "visual", "answerLatex", "code", "record"} & problem.keys()
    assert problem["promptVisual"]["paths"]
    assert not problem["promptVisual"].get("points")
    for unavailable_level in (4,):
        unavailable = client.post(
            "/analysis-preview/problems",
            json={
                "topic": "functions-and-sequences",
                "level": unavailable_level,
                "exerciseType": "inverse-quadratic",
            },
        )
        assert unavailable.status_code == 422
    assert [path["label"] for path in problem["promptVisual"]["paths"]] == [
        f"Given {'right' if variant_parity else 'left'} branch"
    ]

    answer = client.post(f"/analysis-preview/problems/{problem['id']}/answer").json()
    assert "answerLatex" in answer
    params = generator.draw(seed)
    sign = 1 if variant_parity else -1
    correct_sign = "+" if sign > 0 else "-"
    wrong_sign = "-" if sign > 0 else "+"
    domain = f"[{params.a},inf)" if sign > 0 else f"(-inf,{params.a}]"
    submitted = f"({params.a}{correct_sign}sqrt(x+{params.b});[-{params.b},inf);{domain})"
    result = client.post(
        f"/analysis-preview/problems/{problem['id']}/check",
        json={"answer": submitted},
    )
    assert result.status_code == 200
    assert result.json() == {"result": "correct"}
    wrong = client.post(
        f"/analysis-preview/problems/{problem['id']}/check",
        json={"answer": f"({params.a}{wrong_sign}sqrt(x+{params.b});[-{params.b},inf);{domain})"},
    )
    assert wrong.status_code == 200
    assert wrong.json() == {"result": "incorrect"}

    solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
    assert [step["say"] for step in solution["steps"]][-2:] == [
        "Read the inverse domain and range.",
        "Check both inverse identities.",
    ]
    assert "visual" not in solution
    graph = solution["steps"][5]["visual"]
    assert {path["label"] for path in graph["paths"]} == {
        "y = x",
        "Given function",
        "Inverse function",
    }
    assert "sqrt" not in " ".join(path["label"] for path in problem["promptVisual"]["paths"])


def test_inverse_semicircle_choice_stages_quarter_circle_and_checks_tuple(monkeypatch):
    import local_analysis_preview as preview
    from app.engine import practice as engine
    from app.engine.analysis_inverse_semicircle_solution import VERSION

    generator = engine._registry().get(VERSION)
    seed = next(
        candidate
        for candidate in range(1000)
        if generator.draw(candidate).a == 4 and generator.draw(candidate).b == 4
    )
    monkeypatch.setattr(preview.secrets, "randbelow", lambda _limit: seed)

    response = client.post(
        "/analysis-preview/problems",
        json={
            "topic": "functions-and-sequences",
            "level": 1,
            "exerciseType": "inverse-semicircle",
        },
    )
    assert response.status_code == 200
    problem = response.json()
    assert not {"steps", "visual", "answerLatex", "code", "record"} & problem.keys()
    assert [path["label"] for path in problem["promptVisual"]["paths"]] == ["Given function"]
    prompt_points = problem["promptVisual"]["points"]
    assert [(point["x"], point["y"], point["included"]) for point in prompt_points] == [
        (-4.0, 4.0, True),
        (0.0, 0.0, True),
    ]
    for unavailable_level in (4,):
        unavailable = client.post(
            "/analysis-preview/problems",
            json={
                "topic": "functions-and-sequences",
                "level": unavailable_level,
                "exerciseType": "inverse-semicircle",
            },
        )
        assert unavailable.status_code == 422

    checked = client.post(
        f"/analysis-preview/problems/{problem['id']}/check",
        json={"answer": "(-sqrt(16-(4-x)^2);[0,4];[-4,0])"},
    )
    assert checked.status_code == 200
    assert checked.json() == {"result": "correct"}

    wrong_branch = client.post(
        f"/analysis-preview/problems/{problem['id']}/check",
        json={"answer": "(sqrt(16-(4-x)^2);[0,4];[-4,0])"},
    )
    assert wrong_branch.status_code == 200
    assert wrong_branch.json() == {"result": "incorrect"}

    solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
    assert "visual" not in solution
    assert solution["steps"][4]["visual"]["paths"][1]["label"] == "y = x"
    assert solution["steps"][4]["visual"]["points"] == [
        {"label": "(-4,4)", "x": -4.0, "y": 4.0, "included": True},
        {"label": "(0,0)", "x": 0.0, "y": 0.0, "included": True},
        {"label": "(4,-4)", "x": 4.0, "y": -4.0, "included": True},
    ]
    assert solution["steps"][5]["visual"]["layout"] == "number-line"

    negative_lower_seed = next(
        candidate
        for candidate in range(1000)
        if generator.draw(candidate).a == 4 and generator.draw(candidate).b == 1
    )
    monkeypatch.setattr(preview.secrets, "randbelow", lambda _limit: negative_lower_seed)
    negative_lower_problem = client.post(
        "/analysis-preview/problems",
        json={
            "topic": "functions-and-sequences",
            "level": 1,
            "exerciseType": "inverse-semicircle",
        },
    )
    assert negative_lower_problem.status_code == 200
    negative_lower_solution = client.post(
        f"/analysis-preview/problems/{negative_lower_problem.json()['id']}/solution"
    ).json()
    number_line = negative_lower_solution["steps"][5]["visual"]
    assert number_line["points"] == [
        {"label": "-3", "x": -3.0, "y": 0, "included": True},
        {"label": "1", "x": 1.0, "y": 0, "included": True},
    ]
    assert number_line["x"] == [-4.333333333333333, 2.333333333333333]
    assert number_line["xLabel"] == "x (domain of inverse)"


def test_single_composition_is_directly_selectable_as_basic_and_keeps_solution_private(monkeypatch):
    import local_analysis_preview as preview
    from app.engine import practice as engine
    from app.engine.analysis_composition_solution import VERSION

    generator = engine._registry().get(VERSION)
    seed = next(
        candidate
        for candidate in range(1000)
        if (
            generator.draw(candidate).form.a,
            generator.draw(candidate).form.b,
            generator.draw(candidate).form.c,
        )
        == (2, 3, 1)
    )
    monkeypatch.setattr(preview.secrets, "randbelow", lambda _limit: seed)

    response = client.post(
        "/analysis-preview/problems",
        json={
            "topic": "functions-and-sequences",
            "level": 1,
            "exerciseType": "function-composition",
        },
    )
    assert response.status_code == 200
    problem = response.json()
    assert not {"steps", "visual", "answerLatex", "code", "record"} & problem.keys()
    assert problem["promptVisual"]["title"] == "Given inner function"
    assert [path["label"] for path in problem["promptVisual"]["paths"]] == [
        "Given inner function g(x)"
    ]

    unavailable = client.post(
        "/analysis-preview/problems",
        json={
            "topic": "functions-and-sequences",
            "level": 4,
            "exerciseType": "function-composition",
        },
    )
    assert unavailable.status_code == 422

    correct = client.post(
        f"/analysis-preview/problems/{problem['id']}/check", json={"answer": "2*x^2+5"}
    )
    incorrect = client.post(
        f"/analysis-preview/problems/{problem['id']}/check", json={"answer": "2*x^2+6"}
    )
    assert correct.json() == {"result": "correct"}
    assert incorrect.json() == {"result": "incorrect"}

    solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
    assert "visual" not in solution
    assert solution["steps"][2]["latex"] == "f(g(x))=2x^2+5"
    assert solution["steps"][2]["visual"]["paths"][1]["label"] == "Composite f(g(x))"


def test_middle_composition_can_be_selected_at_level_two(monkeypatch):
    import local_analysis_preview as preview
    from app.engine import practice as engine
    from app.engine.analysis_composition_solution import MIDDLE_TEMPLATES

    version = next(iter(MIDDLE_TEMPLATES))
    generator = engine._registry().get(version)
    monkeypatch.setattr(preview.secrets, "randbelow", lambda _limit: 0)
    monkeypatch.setattr(preview.secrets, "choice", lambda options: options[0])
    response = client.post(
        "/analysis-preview/problems",
        json={
            "topic": "functions-and-sequences",
            "level": 2,
            "exerciseType": "function-composition",
        },
    )
    assert response.status_code == 200
    problem = response.json()
    assert not {"steps", "visual", "answerLatex", "code", "record"} & problem.keys()
    assert "Given functions f and g" in problem["promptVisual"]["title"]
    solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
    assert solution["steps"][0]["say"] == "Identify the functions and the composition order."
    assert solution["steps"][3]["visual"]["yLabel"] == "Composition"
    assert generator.version == version
    correct_answer = "(x;R\\{0};4/(x^2+4);R;4+16/x^2;R\\{0};(x^2+4)^2+4;R)"
    correct = client.post(
        f"/analysis-preview/problems/{problem['id']}/check", json={"answer": correct_answer}
    )
    missing_domain_point = client.post(
        f"/analysis-preview/problems/{problem['id']}/check",
        json={"answer": correct_answer.replace("R\\{0}", "R", 1)},
    )
    assert correct.json() == {"result": "correct"}
    assert missing_domain_point.json() == {"result": "incorrect"}


def test_advanced_composition_can_be_selected_and_checked_at_level_three(monkeypatch):
    import local_analysis_preview as preview
    from app.engine import practice as engine
    from app.engine.analysis_composition_solution import ADVANCED_VERSION

    generator = engine._registry().get(ADVANCED_VERSION)
    seed = next(
        index
        for index in range(100)
        if (
            generator.draw(index).a,
            generator.draw(index).b,
            generator.draw(index).c,
            generator.draw(index).variant % 2,
        )
        == (3, 2, 2, 0)
    )
    monkeypatch.setattr(preview.secrets, "randbelow", lambda _limit: seed)
    response = client.post(
        "/analysis-preview/problems",
        json={
            "topic": "functions-and-sequences",
            "level": 3,
            "exerciseType": "function-composition",
        },
    )
    assert response.status_code == 200
    problem = response.json()
    assert "f(g(h(x)))" in problem["statement"]
    assert not {"steps", "visual", "answerLatex", "code", "record"} & problem.keys()
    assert {path["label"] for path in problem["promptVisual"]["paths"]} == {
        "Given f(v) left branch",
        "Given f(v) right branch",
        "Given g(u)",
        "Given h(x)",
    }
    solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
    assert [step["say"] for step in solution["steps"]][1:5] == [
        "Build the inner two-function composition.",
        "Substitute that result into the outer function.",
        "Find and remove the inputs that make the denominator zero.",
        "Mark the included boundaries and excluded poles.",
    ]
    assert [index for index, step in enumerate(solution["steps"]) if "visual" in step] == [3, 4]
    assert solution["steps"][3]["visual"]["title"] == "Constructed function F(x)"
    assert solution["steps"][4]["visual"]["layout"] == "number-line"
    correct_answer = (
        "(1/(sqrt(2*(x^2-2))-3);"
        "(-inf,-sqrt(13/2)) U (-sqrt(13/2),-sqrt(2)] "
        "U [sqrt(2),sqrt(13/2)) U (sqrt(13/2),inf))"
    )
    checked = client.post(
        f"/analysis-preview/problems/{problem['id']}/check",
        json={"answer": correct_answer},
    )
    assert checked.status_code == 200
    assert checked.json() == {"result": "correct"}
    equivalent_form = (
        "(1/(sqrt(2*x^2-4)-3);"
        "(-inf,-sqrt(26)/2) U (-sqrt(26)/2,-sqrt(2)] "
        "U [sqrt(2),sqrt(26)/2) U (sqrt(26)/2,inf))"
    )
    equivalent = client.post(
        f"/analysis-preview/problems/{problem['id']}/check",
        json={"answer": equivalent_form},
    )
    missing_poles = client.post(
        f"/analysis-preview/problems/{problem['id']}/check",
        json={"answer": ("(1/(sqrt(2*(x^2-2))-3);(-inf,-sqrt(2)] U [sqrt(2),inf))")},
    )
    assert equivalent.json() == {"result": "correct"}
    assert missing_poles.json() == {"result": "incorrect"}


def test_catalogue_includes_the_reworked_function_limits_group():
    response = client.get("/analysis-preview/topics")
    assert response.status_code == 200
    items = response.json()["items"]
    assert [item["slug"] for item in items] == [
        "logic-and-propositions",
        "functions-and-sequences",
        "exponential-and-logarithmic",
        "trigonometric-functions",
        "limits-and-continuity",
        "differential-calculus",
        "basic-integrals",
    ]
    assert [item["levels"] for item in items] == [
        [1, 2, 3, 4],
        [1, 2, 3, 4, 5],
        [1, 2, 3, 4],
        [1, 2, 3, 4, 5],
        [1, 2, 3, 4, 5],
        [1, 2, 3, 4, 5],
        [1, 2, 3, 4, 5],
    ]


def test_generate_and_reveal_keep_private_data_separate():
    response = client.post(
        "/analysis-preview/problems", json={"topic": "logic-and-propositions", "level": 1}
    )
    assert response.status_code == 200
    public = response.json()
    assert isinstance(public["id"], str)
    assert isinstance(public["statement"], str)
    assert (
        not {"answer", "answerLatex", "steps", "record", "generatorVersion", "code"} & public.keys()
    )
    problem_id = public["id"]
    answer = client.post(f"/analysis-preview/problems/{problem_id}/answer")
    solution = client.post(f"/analysis-preview/problems/{problem_id}/solution")
    assert answer.status_code == 200 and isinstance(answer.json()["answerLatex"], str)
    assert solution.status_code == 200 and isinstance(solution.json()["steps"], list)


def test_rejects_unavailable_topics_levels_and_private_routes():
    assert (
        client.post(
            "/analysis-preview/problems", json={"topic": "series", "level": 1}
        ).status_code
        == 422
    )
    assert (
        client.post(
            "/analysis-preview/problems", json={"topic": "logic-and-propositions", "level": 5}
        ).status_code
        == 422
    )
    assert client.post("/analysis-preview/problems/not-an-id/answer").status_code == 404
    assert client.get("/api/topics").status_code == 404
    assert client.post("/local-matrix-preview/generate", json={"level": 1}).status_code == 404
    assert client.get("/docs").status_code == 404


def test_check_only_returns_a_verdict(monkeypatch):
    import local_analysis_preview as preview

    monkeypatch.setattr(preview, "_check", lambda _record, _answer: "incorrect")
    problem = client.post(
        "/analysis-preview/problems", json={"topic": "logic-and-propositions", "level": 1}
    ).json()
    response = client.post(
        f"/analysis-preview/problems/{problem['id']}/check", json={"answer": "false"}
    )
    assert response.status_code == 200
    assert response.json() == {"result": "incorrect"}
    assert (
        client.post(
            f"/analysis-preview/problems/{problem['id']}/check", json={"answer": "x" * 257}
        ).status_code
        == 422
    )


def test_real_checker_for_logarithm_equation():
    from app.engine import practice as engine
    from app.engine.topics.catalogue import topics
    from local_analysis_preview import _check

    task = topics()["exponential-and-logarithmic"].generate(1, 514, engine._registry())
    # 2 log_5(x) = log_5(16), x > 0, so x = 4 (not -4).
    assert "\\log_{5}" in task.statement and "16" in task.statement
    record = {"generator_version": task.generator_version, "code": task.code}
    assert _check(record, "{4}") == "correct"
    assert _check(record, "{-4}") == "incorrect"


def test_worker_timeout_does_not_return_an_answer(monkeypatch):
    import subprocess

    import pytest
    from fastapi import HTTPException

    import local_analysis_preview as preview

    def timeout(*_args, **_kwargs):
        raise subprocess.TimeoutExpired("checker", 12)

    monkeypatch.setattr(preview.subprocess, "run", timeout)
    with pytest.raises(HTTPException) as failure:
        preview._check({"generator_version": "test", "code": "test"}, "1")
    assert failure.value.status_code == 503


def test_basic_trigonometry_explains_only_after_reveal():
    response = client.post(
        "/analysis-preview/problems", json={"topic": "trigonometric-functions", "level": 1}
    )
    assert response.status_code == 200
    problem = response.json()
    assert "steps" not in problem and "answerLatex" not in problem
    solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution")
    assert solution.status_code == 200
    steps = solution.json()["steps"]
    assert steps[0]["say"] == "Write the given expression."
    assert steps[1]["say"] == "Find the first principal angle."
    assert steps[1]["rules"]


@pytest.mark.parametrize(
    ("level", "version", "statement_fragment"),
    [
        (1, "elementary-trig-linearization-square-v1", "linear combination"),
        (2, "elementary-trig-linearization-mixed-square-v1", "linear combination"),
        (3, "elementary-trig-linearization-product-square-v1", "linear combination"),
    ],
)
def test_trigonometric_square_has_three_frozen_levels(level, version, statement_fragment):
    from local_analysis_preview import _problems

    response = client.post(
        "/analysis-preview/problems",
        json={"topic": "trigonometric-functions", "level": level, "exerciseType": "trig-square"},
    )
    assert response.status_code == 200
    problem = response.json()
    assert statement_fragment in problem["statement"]
    assert "steps" not in problem and "answerLatex" not in problem
    assert problem["promptVisual"]["title"] == "Given trigonometric function"
    assert [path["label"] for path in problem["promptVisual"]["paths"]] == ["Given function"]
    assert problem["promptVisual"]["xLabel"] == "x/pi"
    issued = _problems[problem["id"]][1]
    assert issued.record["generator_version"] == version
    solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
    assert len(solution["steps"]) >= 5
    assert any("rules" in step for step in solution["steps"])
    assert solution["steps"][-1]["visual"]["title"] == "Trig expression and Fourier components"


@pytest.mark.parametrize(
    ("level", "version"),
    [
        (1, "elementary-inverse-quadratic-branch-v1"),
        (2, "elementary-inverse-quadratic-scaled-branch-v1"),
        (3, "elementary-inverse-quadratic-general-branch-v1"),
    ],
)
def test_quadratic_inverse_levels_select_distinct_families_with_private_solutions(level, version):
    from local_analysis_preview import _problems

    response = client.post(
        "/analysis-preview/problems",
        json={
            "topic": "functions-and-sequences",
            "level": level,
            "exerciseType": "inverse-quadratic",
        },
    )
    assert response.status_code == 200
    problem = response.json()
    assert problem["promptVisual"]["kind"] == "plot2d"
    assert "answerLatex" not in problem and "steps" not in problem
    issued = _problems[problem["id"]][1]
    assert issued.record["generator_version"] == version
    solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
    assert len(solution["steps"]) >= 7
    assert any(step.get("visual", {}).get("layout") == "number-line" for step in solution["steps"])
    assert any(step.get("rules") for step in solution["steps"])


@pytest.mark.parametrize(
    ("level", "version"),
    [
        (1, "elementary-inverse-semicircle-branch-v1"),
        (2, "elementary-inverse-semicircle-shifted-right-branch-v1"),
        (3, "elementary-inverse-semicircle-scaled-left-branch-v1"),
    ],
)
def test_semicircle_inverse_levels_select_distinct_families_with_private_solutions(level, version):
    from app.engine import practice as engine
    from app.engine.codes import parse_code
    from local_analysis_preview import _problems

    response = client.post(
        "/analysis-preview/problems",
        json={
            "topic": "functions-and-sequences",
            "level": level,
            "exerciseType": "inverse-semicircle",
        },
    )
    assert response.status_code == 200
    problem = response.json()
    assert problem["promptVisual"]["title"] == "Given restricted semicircle arc"
    assert len(problem["promptVisual"]["paths"]) == 1
    assert "answerLatex" not in problem and "steps" not in problem
    issued = _problems[problem["id"]][1]
    assert issued.record["generator_version"] == version
    solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
    assert len(solution["steps"]) >= 6
    assert any(
        step.get("visual", {}).get("title") == "Function and inverse" for step in solution["steps"]
    )
    assert any(step.get("visual", {}).get("layout") == "number-line" for step in solution["steps"])
    checked = client.post(
        f"/analysis-preview/problems/{problem['id']}/check",
        json={
            "answer": (
                lambda params: (
                    f"({params.b}+sqrt({params.a**2}-({params.c}-x)^2);"
                    f"[{params.c - params.a},{params.c}];[{params.b},{params.b + params.a}])"
                    if level == 2
                    else (
                        f"({params.b}-sqrt({params.a**2}-((x-{params.c})/"
                        f"{2 + params.variant % 3})^2);"
                        f"[{params.c - (2 + params.variant % 3) * params.a},{params.c}];"
                        f"[{params.b - params.a},{params.b}])"
                        if level == 3
                        else f"(-sqrt({params.a**2}-({params.b}-x)^2);"
                        f"[{params.b - params.a},{params.b}];[-{params.a},0])"
                    )
                )
            )(
                engine._registry()
                .get(version)
                .draw(parse_code(issued.record["code"], engine._registry()).seed)
            )
        },
    )
    assert checked.json() == {"result": "correct"}
    for topic, level in (("trigonometric-functions", 4), ("functions-and-sequences", 2)):
        assert (
            client.post(
                "/analysis-preview/problems",
                json={"topic": topic, "level": level, "exerciseType": "trig-square"},
            ).status_code
            == 422
        )


def test_basic_trigonometric_equations_show_given_graph_and_private_reveal():
    response = client.post(
        "/analysis-preview/problems",
        json={
            "topic": "trigonometric-functions",
            "level": 1,
            "exerciseType": "trig-equations",
        },
    )
    assert response.status_code == 200
    problem = response.json()
    assert problem["promptVisual"]["kind"] == "plot2d"
    assert not {"steps", "answerLatex", "visual"} & problem.keys()
    assert not problem["promptVisual"]["points"]
    solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution")
    assert solution.status_code == 200
    steps = solution.json()["steps"]
    assert len(steps) == 6
    assert steps[1]["rules"][0]["title"] == "Principal value and symmetry"
    assert len(steps[1]["visual"]["points"]) == 2
    assert len(steps[4]["visual"]["points"]) == 2
    for topic, level in (("trigonometric-functions", 4), ("functions-and-sequences", 1)):
        assert (
            client.post(
                "/analysis-preview/problems",
                json={"topic": topic, "level": level, "exerciseType": "trig-equations"},
            ).status_code
            == 422
        )


def test_square_root_domain_graph_is_private_and_selectable():
    response = client.post(
        "/analysis-preview/problems",
        json={"topic": "functions-and-sequences", "level": 2, "exerciseType": "domain-parabola"},
    )
    assert response.status_code == 200
    problem = response.json()
    assert (
        not {"steps", "answerLatex", "visual", "statementVisual", "promptVisual"} & problem.keys()
    )
    solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
    assert "visual" not in solution
    assert solution["steps"][-1]["visual"]["kind"] == "plot2d"
    for topic, level in (("functions-and-sequences", 4), ("trigonometric-functions", 3)):
        assert (
            client.post(
                "/analysis-preview/problems",
                json={"topic": topic, "level": level, "exerciseType": "domain-parabola"},
            ).status_code
            == 422
        )


def test_half_open_domain_is_selectable_and_revealed_privately():
    response = client.post(
        "/analysis-preview/problems",
        json={"topic": "functions-and-sequences", "level": 2, "exerciseType": "domain-quotient"},
    )
    assert response.status_code == 200
    problem = response.json()
    assert (
        not {"steps", "answerLatex", "visual", "statementVisual", "promptVisual"} & problem.keys()
    )
    solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
    assert solution["steps"][-1]["visual"]["layout"] == "number-line"
    assert "visual" not in solution
    for topic, level in (("functions-and-sequences", 4), ("trigonometric-functions", 3)):
        assert (
            client.post(
                "/analysis-preview/problems",
                json={"topic": topic, "level": level, "exerciseType": "domain-quotient"},
            ).status_code
            == 422
        )


def test_log_ratio_rays_are_selectable_and_revealed_privately():
    response = client.post(
        "/analysis-preview/problems",
        json={"topic": "functions-and-sequences", "level": 2, "exerciseType": "domain-log-ratio"},
    )
    assert response.status_code == 200
    problem = response.json()
    assert (
        not {"steps", "answerLatex", "visual", "statementVisual", "promptVisual"} & problem.keys()
    )
    solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
    graph = solution["steps"][-1]["visual"]
    assert graph["layout"] == "number-line" and 1 <= len(graph["paths"]) <= 2
    assert "visual" not in solution
    for topic, level in (("functions-and-sequences", 4), ("trigonometric-functions", 2)):
        assert (
            client.post(
                "/analysis-preview/problems",
                json={"topic": topic, "level": level, "exerciseType": "domain-log-ratio"},
            ).status_code
            == 422
        )


def test_domain_practice_levels_select_distinct_existing_methods(monkeypatch):
    expected_versions = {
        1: ("elementary-domain-root-rational-v1", "elementary-domain-quadratic-rational-v1"),
        2: ("elementary-domain-root-quotient-v1", "elementary-domain-log-ratio-v1"),
        3: (
            "elementary-domain-arcsin-square-v1",
            "elementary-domain-arccos-square-v1",
            "analysis-piecewise-domain-v1",
        ),
    }
    from local_analysis_preview import _problems

    for level, versions in expected_versions.items():
        for index, version in enumerate(versions):
            monkeypatch.setattr(
                "local_analysis_preview.secrets.choice", lambda seq, i=index: seq[i]
            )
            response = client.post(
                "/analysis-preview/problems",
                json={
                    "topic": "functions-and-sequences",
                    "level": level,
                    "exerciseType": "domain-mixed",
                },
            )
            assert response.status_code == 200
            problem = response.json()
            assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
            assert _problems[problem["id"]][1].record["generator_version"] == version
            solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
            assert solution["steps"][-1]["visual"]["layout"] == "number-line"
    for topic, level in [("functions-and-sequences", 4), ("trigonometric-functions", 1)]:
        response = client.post(
            "/analysis-preview/problems",
            json={"topic": topic, "level": level, "exerciseType": "domain-mixed"},
        )
        assert response.status_code == 422


def test_log_fraction_levels_select_correct_generators_and_reveal():
    from local_analysis_preview import _problems

    for level, version in [
        (1, "analysis-log-fraction-basic-v2"),
        (2, "analysis-log-fraction-middle-v1"),
        (3, "analysis-log-fraction-advanced-v2"),
    ]:
        response = client.post(
            "/analysis-preview/problems",
            json={
                "topic": "functions-and-sequences",
                "level": level,
                "exerciseType": "domain-log-ratio",
            },
        )
        assert response.status_code == 200
        problem = response.json()
        assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
        assert _problems[problem["id"]][1].record["generator_version"] == version
        solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
        assert solution["steps"][-1]["visual"]["layout"] == "number-line"


def test_square_root_levels_select_correct_generators_and_reveal():
    from local_analysis_preview import _problems

    for level, version in [
        (1, "elementary-domain-root-rational-v1"),
        (2, "elementary-domain-exponential-root-v1"),
        (3, "analysis-root-fraction-v1"),
    ]:
        response = client.post(
            "/analysis-preview/problems",
            json={
                "topic": "functions-and-sequences",
                "level": level,
                "exerciseType": "domain-parabola",
            },
        )
        assert response.status_code == 200
        problem = response.json()
        assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
        assert _problems[problem["id"]][1].record["generator_version"] == version
        solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
        assert solution["steps"][-1]["visual"]["kind"] == "plot2d"


def test_denominator_root_levels_select_correct_generators_and_reveal():
    from local_analysis_preview import _problems

    for level, version in [
        (1, "analysis-denroot-basic-v1"),
        (2, "elementary-domain-root-quotient-v1"),
        (3, "analysis-denroot-advanced-v1"),
    ]:
        response = client.post(
            "/analysis-preview/problems",
            json={
                "topic": "functions-and-sequences",
                "level": level,
                "exerciseType": "domain-quotient",
            },
        )
        assert response.status_code == 200
        problem = response.json()
        assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
        assert _problems[problem["id"]][1].record["generator_version"] == version
        solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
        assert solution["steps"][-1]["visual"]["layout"] == "number-line"


def test_rational_levels_select_correct_generators_and_reveal():
    from local_analysis_preview import _problems

    for level, version in [
        (1, "elementary-domain-quadratic-rational-v1"),
        (2, "elementary-domain-rational-v1"),
        (3, "analysis-rational-three-v1"),
    ]:
        response = client.post(
            "/analysis-preview/problems",
            json={
                "topic": "functions-and-sequences",
                "level": level,
                "exerciseType": "domain-rational",
            },
        )
        assert response.status_code == 200
        problem = response.json()
        assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
        assert _problems[problem["id"]][1].record["generator_version"] == version
        solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
        assert solution["steps"][-1]["visual"]["layout"] == "number-line"


def test_arctan_levels_select_correct_generators_and_reveal():
    from local_analysis_preview import _problems

    for level, version in [
        (1, "elementary-domain-arctan-rational-v1"),
        (2, "analysis-arctan-fraction-middle-v1"),
        (3, "analysis-arctan-fraction-advanced-v1"),
    ]:
        response = client.post(
            "/analysis-preview/problems",
            json={
                "topic": "functions-and-sequences",
                "level": level,
                "exerciseType": "domain-arctan-rational",
            },
        )
        assert response.status_code == 200
        problem = response.json()
        assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
        assert _problems[problem["id"]][1].record["generator_version"] == version
        solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
        assert solution["steps"][-1]["visual"]["layout"] == "number-line"


def test_piecewise_levels_select_correct_generators_and_reveal():
    from local_analysis_preview import _problems

    for level, version in [
        (1, "analysis-piecewise-domain-basic-v1"),
        (2, "analysis-piecewise-domain-middle-v1"),
        (3, "analysis-piecewise-domain-v1"),
    ]:
        response = client.post(
            "/analysis-preview/problems",
            json={
                "topic": "functions-and-sequences",
                "level": level,
                "exerciseType": "domain-piecewise",
            },
        )
        assert response.status_code == 200
        problem = response.json()
        assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
        assert _problems[problem["id"]][1].record["generator_version"] == version
        solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
        assert solution["steps"][-1]["visual"]["layout"] == "number-line"


def test_root_quadratic_levels_select_correct_generators_and_reveal():
    from local_analysis_preview import _problems

    for level, version in [
        (1, "elementary-domain-root-rational-v1"),
        (2, "analysis-root-quadratic-middle-v1"),
        (3, "analysis-root-quadratic-advanced-v1"),
    ]:
        response = client.post(
            "/analysis-preview/problems",
            json={
                "topic": "functions-and-sequences",
                "level": level,
                "exerciseType": "domain-root-rational",
            },
        )
        assert response.status_code == 200
        problem = response.json()
        assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
        assert _problems[problem["id"]][1].record["generator_version"] == version
        solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
        assert solution["steps"][-1]["visual"]["layout"] == "number-line"


def test_arcsin_affine_levels_select_correct_generators_and_reveal():
    from local_analysis_preview import _problems

    for level, version in [
        (1, "elementary-domain-arcsin-affine-v1"),
        (2, "analysis-arcsin-affine-middle-v1"),
        (3, "analysis-arcsin-affine-advanced-v1"),
    ]:
        response = client.post(
            "/analysis-preview/problems",
            json={
                "topic": "functions-and-sequences",
                "level": level,
                "exerciseType": "domain-arcsin-affine",
            },
        )
        assert response.status_code == 200
        problem = response.json()
        assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
        assert _problems[problem["id"]][1].record["generator_version"] == version
        solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
        assert solution["steps"][-1]["visual"]["layout"] == "number-line"


def test_quartic_levels_select_correct_generators_and_reveal():
    from local_analysis_preview import _problems

    for level, version in [
        (1, "elementary-domain-quartic-root-v1"),
        (2, "analysis-quartic-root-middle-v1"),
        (3, "analysis-quartic-root-advanced-v1"),
    ]:
        response = client.post(
            "/analysis-preview/problems",
            json={
                "topic": "functions-and-sequences",
                "level": level,
                "exerciseType": "domain-quartic",
            },
        )
        assert response.status_code == 200
        problem = response.json()
        assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
        assert _problems[problem["id"]][1].record["generator_version"] == version
        solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
        assert solution["steps"][-1]["visual"]["layout"] == "number-line"


def test_arccot_levels_select_correct_generators_and_reveal():
    from local_analysis_preview import _problems

    for level, version in [
        (1, "elementary-domain-arccot-affine-v1"),
        (2, "analysis-arccot-domain-middle-v1"),
        (3, "analysis-arccot-domain-advanced-v1"),
    ]:
        response = client.post(
            "/analysis-preview/problems",
            json={
                "topic": "functions-and-sequences",
                "level": level,
                "exerciseType": "domain-arccot-affine",
            },
        )
        assert response.status_code == 200
        problem = response.json()
        assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
        assert _problems[problem["id"]][1].record["generator_version"] == version
        solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
        assert solution["steps"][-1]["visual"]["layout"] == "number-line"


def test_cancellation_levels_select_correct_generators_and_reveal():
    from local_analysis_preview import _problems

    for level, version in [
        (1, "elementary-domain-quadratic-rational-v1"),
        (2, "analysis-cancel-domain-middle-v1"),
        (3, "analysis-rational-three-v1"),
    ]:
        response = client.post(
            "/analysis-preview/problems",
            json={
                "topic": "functions-and-sequences",
                "level": level,
                "exerciseType": "domain-quadratic-rational",
            },
        )
        assert response.status_code == 200
        problem = response.json()
        assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
        assert _problems[problem["id"]][1].record["generator_version"] == version
        solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
        assert solution["steps"][-1]["visual"]["layout"] == "number-line"


@pytest.mark.parametrize("inverse", ["arcsin", "arccos"])
def test_inverse_square_levels_select_correct_generators_and_reveal(inverse):
    from local_analysis_preview import _problems

    versions = [
        f"analysis-{inverse}-square-basic-v1",
        f"elementary-domain-{inverse}-square-v1",
        f"analysis-{inverse}-square-advanced-v1",
    ]
    for level, version in enumerate(versions, 1):
        response = client.post(
            "/analysis-preview/problems",
            json={
                "topic": "functions-and-sequences",
                "level": level,
                "exerciseType": f"domain-{inverse}-square",
            },
        )
        assert response.status_code == 200
        problem = response.json()
        assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
        assert _problems[problem["id"]][1].record["generator_version"] == version
        solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
        assert solution["steps"][-1]["visual"]["layout"] == "number-line"


def test_every_published_domain_choice_has_three_private_reveals():
    choices = (
        "domain-mixed",
        "domain-piecewise",
        "domain-arccot-affine",
        "domain-quadratic-rational",
        "domain-arcsin-square",
        "domain-arccos-square",
        "domain-arctan-rational",
        "domain-arcsin-affine",
        "domain-rational",
        "domain-root-rational",
        "domain-quartic",
        "domain-parabola",
        "domain-quotient",
        "domain-log-ratio",
    )
    for choice in choices:
        for level in (1, 2, 3):
            response = client.post(
                "/analysis-preview/problems",
                json={"topic": "functions-and-sequences", "level": level, "exerciseType": choice},
            )
            assert response.status_code == 200, (choice, level, response.text)
            problem = response.json()
            assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
            solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution")
            assert solution.status_code == 200, (choice, level, solution.text)
            assert solution.json()["steps"][-1]["visual"]["kind"] == "plot2d"


def test_log_values_levels_reveal_privately(monkeypatch):
    from local_analysis_preview import _problems

    levels = {
        1: ("elementary-log-value-product-v1",),
        2: ("elementary-log-value-change-base-v1", "elementary-log-value-root-v1"),
        3: ("elementary-log-value-ratio-v1",),
    }
    for level, versions in levels.items():
        for index, version in enumerate(versions):
            monkeypatch.setattr(
                "local_analysis_preview.secrets.choice", lambda seq, i=index: seq[i]
            )
            response = client.post(
                "/analysis-preview/problems",
                json={
                    "topic": "exponential-and-logarithmic",
                    "level": level,
                    "exerciseType": "log-values",
                },
            )
            assert response.status_code == 200
            problem = response.json()
            assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
            assert _problems[problem["id"]][1].record["generator_version"] == version
            solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
            assert any(step.get("visual", {}).get("kind") == "plot2d" for step in solution["steps"])
    response = client.post(
        "/analysis-preview/problems",
        json={"topic": "functions-and-sequences", "level": 1, "exerciseType": "log-values"},
    )
    assert response.status_code == 422


def test_log_equation_levels_reveal_privately():
    from local_analysis_preview import _problems

    versions = [
        "elementary-log-equation-power-v1",
        "elementary-log-equation-difference-v1",
        "elementary-log-equation-quadratic-v1",
    ]
    for level, version in enumerate(versions, 1):
        response = client.post(
            "/analysis-preview/problems",
            json={
                "topic": "exponential-and-logarithmic",
                "level": level,
                "exerciseType": "log-equations",
            },
        )
        assert response.status_code == 200
        problem = response.json()
        assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
        assert _problems[problem["id"]][1].record["generator_version"] == version
        solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
        assert solution["steps"][-1]["visual"]["kind"] == "plot2d"
        assert "visual" not in solution


def test_log_inequality_levels_reveal_privately():
    from local_analysis_preview import _problems

    versions = [
        "elementary-log-inequality-linear-v1",
        "elementary-log-inequality-difference-v1",
        "elementary-log-inequality-opposite-bases-v1",
    ]
    for level, version in enumerate(versions, 1):
        response = client.post(
            "/analysis-preview/problems",
            json={
                "topic": "exponential-and-logarithmic",
                "level": level,
                "exerciseType": "log-inequalities",
            },
        )
        assert response.status_code == 200
        problem = response.json()
        assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
        assert _problems[problem["id"]][1].record["generator_version"] == version
        solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
        assert solution["steps"][-1]["visual"]["layout"] == "number-line"
        assert "visual" not in solution


def test_exponential_equation_levels_reveal_privately():
    from local_analysis_preview import _problems

    versions = [
        "elementary-exponential-linear-v1",
        "elementary-exponential-mixed-bases-v1",
        "elementary-exponential-substitution-v1",
    ]
    for level, version in enumerate(versions, 1):
        response = client.post(
            "/analysis-preview/problems",
            json={
                "topic": "exponential-and-logarithmic",
                "level": level,
                "exerciseType": "exp-equations",
            },
        )
        assert response.status_code == 200
        problem = response.json()
        assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
        assert _problems[problem["id"]][1].record["generator_version"] == version
        solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
        assert solution["steps"][-1]["visual"]["layout"] == "number-line"
        assert "visual" not in solution


def test_exponential_inequality_levels_reveal_privately():
    from local_analysis_preview import _problems

    versions = [
        {"elementary-exponential-product-inequality-v1"},
        {"elementary-exponential-reciprocal-exponent-v1"},
        {
            "elementary-exponential-reciprocal-substitution-v1",
            "elementary-exponential-rational-inequality-v1",
        },
    ]
    for level, expected in enumerate(versions, 1):
        response = client.post(
            "/analysis-preview/problems",
            json={
                "topic": "exponential-and-logarithmic",
                "level": level,
                "exerciseType": "exp-inequalities",
            },
        )
        assert response.status_code == 200
        problem = response.json()
        assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
        assert _problems[problem["id"]][1].record["generator_version"] in expected
        solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
        assert solution["steps"][-1]["visual"]["layout"] == "number-line"
        assert "visual" not in solution


def test_function_range_levels_reveal_privately():
    from local_analysis_preview import _problems

    for level in (1, 2, 3):
        response = client.post(
            "/analysis-preview/problems",
            json={
                "topic": "functions-and-sequences",
                "level": level,
                "exerciseType": "function-range",
            },
        )
        assert response.status_code == 200
        problem = response.json()
        assert problem["promptVisual"]["title"] == "Given function"
        assert not {"steps", "visual", "answerLatex"} & problem.keys()
        assert (
            _problems[problem["id"]][1].record["generator_version"]
            == f"analysis-function-range-{level}-v2"
        )
        solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
        if level == 2:
            assert "active marker" in solution["steps"][0]["visual"]["description"].lower()
        assert solution["steps"][-1]["visual"]["layout"] == "number-line"


def test_absolute_and_composed_range_preview_levels_reveal_privately():
    from local_analysis_preview import _problems

    versions = {
        "absolute-range": "analysis-absolute-range-{}-v2",
        "composed-range": "analysis-composed-range-{}-v2",
    }
    for exercise, template in versions.items():
        for level in (1, 2, 3):
            response = client.post(
                "/analysis-preview/problems",
                json={"topic": "functions-and-sequences", "level": level, "exerciseType": exercise},
            )
            assert response.status_code == 200
            problem = response.json()
            assert problem["promptVisual"]["title"] == "Given function"
            assert not {"steps", "visual", "answerLatex"} & problem.keys()
            issued = _problems[problem["id"]][1]
            assert issued.record["generator_version"] == template.format(level)
            solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
            assert solution["steps"][-1]["visual"]["layout"] == "number-line"
            assert "visual" not in solution


@pytest.mark.parametrize(
    ("level", "statement_fragment"),
    [
        (1, "Find all real solutions"),
        (2, r"\sin u+\sin(2u)=0"),
        (3, r"\cos(4u)=\sin(u/2)"),
    ],
)
def test_trigonometric_equation_levels_select_distinct_frozen_families(level, statement_fragment):
    from app.engine.generators.analysis_trig_equation_levels import (
        ADVANCED_VERSION,
        MIDDLE_VERSION,
        VERSION,
    )
    from local_analysis_preview import _problems

    versions = {1: VERSION, 2: MIDDLE_VERSION, 3: ADVANCED_VERSION}
    response = client.post(
        "/analysis-preview/problems",
        json={"topic": "trigonometric-functions", "level": level, "exerciseType": "trig-equations"},
    )
    assert response.status_code == 200
    problem = response.json()
    assert statement_fragment in problem["statement"]
    assert not {"steps", "visual", "answerLatex"} & problem.keys()
    issued = _problems[problem["id"]][1]
    assert issued.record["generator_version"] == versions[level]
    solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
    assert len(solution["steps"]) >= 5
    assert any("visual" in step and step["visual"]["points"] for step in solution["steps"])
    from app.engine import practice as engine

    expected = engine.replay(issued.record).answer
    components = (expected,) if hasattr(expected, "period") else expected.components
    periodic_inputs = [
        f"({sp.sstr(component.period)};{sp.sstr(component.base)})" for component in components
    ]
    answer_input = (
        periodic_inputs[0] if len(periodic_inputs) == 1 else "(" + ";".join(periodic_inputs) + ")"
    )
    checked = client.post(
        f"/analysis-preview/problems/{problem['id']}/check",
        json={"answer": answer_input},
    )
    assert checked.json() == {"result": "correct"}


def test_derivative_definition_preview_keeps_answers_private_and_reveals_work():
    from app.engine import practice as engine
    from local_analysis_preview import _problems

    expected = {
        1: {"analysis1-derivatives-definition-power-v1"},
        2: {
            "analysis1-derivatives-definition-reciprocal-v1",
            "analysis1-derivatives-definition-root-v1",
        },
        3: {"analysis1-derivatives-piecewise-derivative-definition-v1"},
    }
    for level, versions in expected.items():
        response = client.post(
            "/analysis-preview/problems",
            json={
                "topic": "differential-calculus",
                "level": level,
                "exerciseType": "derivative-definition",
            },
        )
        assert response.status_code == 200
        problem = response.json()
        assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
        issued = _problems[problem["id"]][1]
        assert issued.record["generator_version"] in versions
        solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
        assert len(solution["steps"]) >= (
            2 if issued.record["generator_version"] == "analysis1-chain-v1" else 3
        )
        if level == 3:
            assert solution["visual"]["title"] == "Differentiable join"
            answer = engine.replay(issued.record).answer
            answer_text = "(" + ";".join(sp.sstr(item.expected) for item in answer.components) + ")"
            checked = client.post(
                f"/analysis-preview/problems/{problem['id']}/check", json={"answer": answer_text}
            )
            assert checked.json() == {"result": "correct"}


def test_explicit_derivative_preview_uses_three_levels_and_a_power_rule_visual():
    from app.engine import practice as engine
    from local_analysis_preview import _problems

    expected = {
        1: {"analysis1-derivatives-explicit-power-v1"},
        2: {
            "analysis1-chain-v1",
            "analysis1-derivatives-exponential-quadratic-v1",
            "analysis1-derivatives-rational-quotient-v1",
        },
        3: {"analysis1-derivatives-variable-power-v1"},
    }
    for level, versions in expected.items():
        response = client.post(
            "/analysis-preview/problems",
            json={
                "topic": "differential-calculus",
                "level": level,
                "exerciseType": "explicit-derivative",
            },
        )
        assert response.status_code == 200
        problem = response.json()
        assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
        issued = _problems[problem["id"]][1]
        assert issued.record["generator_version"] in versions
        solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
        assert len(solution["steps"]) >= (2 if level == 2 else 3)
        if level == 1:
            assert solution["visual"]["title"] == "Function and derivative"
            answer = engine.replay(issued.record).answer
            checked = client.post(
                f"/analysis-preview/problems/{problem['id']}/check",
                json={"answer": sp.sstr(answer.expected).replace("**", "^")},
            )
            assert checked.json() == {"result": "correct"}


def test_higher_order_derivative_preview_shows_stages_visuals_and_the_nth_formula():
    from app.engine import practice as engine
    from local_analysis_preview import _problems

    expected = {
        1: {"analysis1-derivatives-higher-second-v1"},
        2: {"analysis1-derivatives-higher-chain-product-v1"},
        3: {"analysis1-derivatives-higher-nth-order-v1"},
    }
    for level, versions in expected.items():
        response = client.post(
            "/analysis-preview/problems",
            json={
                "topic": "differential-calculus",
                "level": level,
                "exerciseType": "higher-order-derivative",
            },
        )
        assert response.status_code == 200
        problem = response.json()
        assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
        issued = _problems[problem["id"]][1]
        assert issued.record["generator_version"] in versions
        solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
        assert len(solution["steps"]) >= 3
        assert solution["visual"]["paths"]
        if level == 3:
            answer = engine.replay(issued.record).answer
            checked = client.post(
                f"/analysis-preview/problems/{problem['id']}/check",
                json={"answer": sp.sstr(answer.expected).replace("**", "^")},
            )
            assert checked.json() == {"result": "correct"}


def test_implicit_derivative_preview_recovers_regular_branches_and_checks_exact_answers():
    from app.engine import practice as engine
    from local_analysis_preview import _problems

    expected = {
        1: {"analysis1-derivatives-implicit-circle-v1"},
        2: {"analysis1-derivatives-implicit-composite-v1"},
        3: {"analysis1-derivatives-implicit-recover-branch-v1"},
    }
    for level, versions in expected.items():
        response = client.post(
            "/analysis-preview/problems",
            json={
                "topic": "differential-calculus",
                "level": level,
                "exerciseType": "implicit-derivative",
            },
        )
        assert response.status_code == 200
        problem = response.json()
        assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
        issued = _problems[problem["id"]][1]
        assert issued.record["generator_version"] in versions
        solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
        assert len(solution["steps"]) >= 3
        assert solution["visual"]["paths"]
        answer = engine.replay(issued.record).answer
        if hasattr(answer, "components"):
            answer_text = "(" + ";".join(sp.sstr(item.expected) for item in answer.components) + ")"
        else:
            answer_text = sp.sstr(answer.expected).replace("**", "^")
        checked = client.post(
            f"/analysis-preview/problems/{problem['id']}/check", json={"answer": answer_text}
        )
        assert checked.json() == {"result": "correct"}


def test_parametric_derivative_preview_checks_branch_specific_slopes():
    from app.engine import practice as engine
    from local_analysis_preview import _problems

    expected = {
        1: {"analysis1-derivatives-parametric-slope-v1"},
        2: {"analysis1-derivatives-parametric-second-corrected-v1"},
        3: {"analysis1-derivatives-parametric-branches-v1"},
    }
    for level, versions in expected.items():
        response = client.post(
            "/analysis-preview/problems",
            json={
                "topic": "differential-calculus",
                "level": level,
                "exerciseType": "parametric-derivative",
            },
        )
        assert response.status_code == 200
        problem = response.json()
        assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
        issued = _problems[problem["id"]][1]
        assert issued.record["generator_version"] in versions
        solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
        assert len(solution["steps"]) >= 3
        assert solution["visual"]["paths"]
        answer = engine.replay(issued.record).answer
        if hasattr(answer, "components"):
            answer_text = "(" + ";".join(sp.sstr(item.expected) for item in answer.components) + ")"
        else:
            answer_text = sp.sstr(answer.expected).replace("**", "^")
        checked = client.post(
            f"/analysis-preview/problems/{problem['id']}/check", json={"answer": answer_text}
        )
        assert checked.json() == {"result": "correct"}


def test_differential_approximation_preview_checks_increment_and_error_bound():
    from app.engine import practice as engine
    from local_analysis_preview import _problems

    expected = {
        1: {"analysis1-differential-v1"},
        2: {"analysis1-derivatives-differential-recover-increment-v1"},
        3: {"analysis1-derivatives-linear-approximation-bound-v1"},
    }
    for level, versions in expected.items():
        response = client.post(
            "/analysis-preview/problems",
            json={
                "topic": "differential-calculus",
                "level": level,
                "exerciseType": "differential-approximation",
            },
        )
        assert response.status_code == 200
        problem = response.json()
        assert not {"steps", "visual", "answerLatex", "promptVisual"} & problem.keys()
        issued = _problems[problem["id"]][1]
        assert issued.record["generator_version"] in versions
        solution = client.post(f"/analysis-preview/problems/{problem['id']}/solution").json()
        assert len(solution["steps"]) >= 2
        if level == 3:
            assert [step["say"] for step in solution["steps"]] == [
                "Write the linearization formula.",
                "Find the first derivative.",
                "Find the second derivative.",
                "Evaluate the function at the base point.",
                "Evaluate the first derivative at the base point.",
                "Substitute into the linearization formula.",
                "Substitute the given base point and increment.",
                "Evaluate the powers.",
                "Evaluate the product.",
                "Combine the terms.",
                "Use the first-order Taylor remainder estimate.",
                "Since x is positive, maximize at the right endpoint.",
                "Evaluate the maximum second derivative.",
                "Substitute the maximum into the error estimate.",
                "Evaluate the guaranteed error bound.",
                "Read off the exact result.",
            ]
        if level > 1:
            assert solution["visual"]["paths"]
            answer = engine.replay(issued.record).answer
            if hasattr(answer, "components"):
                answer_text = (
                    "(" + ";".join(sp.sstr(item.expected) for item in answer.components) + ")"
                )
            else:
                answer_text = sp.sstr(answer.expected).replace("**", "^")
            checked = client.post(
                f"/analysis-preview/problems/{problem['id']}/check", json={"answer": answer_text}
            )
            assert checked.json() == {"result": "correct"}
