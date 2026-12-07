"""Local Analysis preview for localhost/Tailscale only. Never mount in the real app."""

import json
import os
import secrets
import subprocess
import sys
import time
from collections import OrderedDict, deque
from collections.abc import Awaitable, Callable
from pathlib import Path
from threading import BoundedSemaphore, Lock
from typing import Literal

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel, ConfigDict, Field
from starlette.responses import Response

from app.engine import practice as engine
from app.engine.analysis_composition_solution import (
    ADVANCED_VERSION as COMPOSITION_ADVANCED_VERSION,
)
from app.engine.analysis_composition_solution import (
    MIDDLE_TEMPLATES as COMPOSITION_MIDDLE_VERSIONS,
)
from app.engine.analysis_composition_solution import (
    VERSION as COMPOSITION_VERSION,
)
from app.engine.analysis_composition_solution import (
    composition_prompt_visual,
    composition_steps,
)
from app.engine.analysis_domain_solution import (
    ARCCOS_SQUARE_ADVANCED_VERSION,
    ARCCOS_SQUARE_BASIC_VERSION,
    ARCCOS_VERSION,
    ARCCOT_ADVANCED_VERSION,
    ARCCOT_MIDDLE_VERSION,
    ARCCOT_VERSION,
    ARCSIN_AFFINE_ADVANCED_VERSION,
    ARCSIN_AFFINE_MIDDLE_VERSION,
    ARCSIN_SQUARE_ADVANCED_VERSION,
    ARCSIN_SQUARE_BASIC_VERSION,
    ARCSIN_SQUARE_VERSION,
    ARCSIN_VERSION,
    ARCTAN_ADVANCED_VERSION,
    ARCTAN_MIDDLE_VERSION,
    ARCTAN_VERSION,
    CANCEL_MIDDLE_VERSION,
    DENROOT_ADVANCED_VERSION,
    DENROOT_BASIC_VERSION,
    LOG_ADVANCED_V2_VERSION,
    LOG_BASIC_V2_VERSION,
    LOG_MIDDLE_VERSION,
    LOG_RATIO_VERSION,
    PIECEWISE_BASIC_VERSION,
    PIECEWISE_DOMAIN_VERSION,
    PIECEWISE_MIDDLE_VERSION,
    QUADRATIC_RATIONAL_VERSION,
    QUARTIC_ADVANCED_VERSION,
    QUARTIC_MIDDLE_VERSION,
    QUARTIC_VERSION,
    QUOTIENT_VERSION,
    RATIONAL_THREE_VERSION,
    RATIONAL_VERSION,
    ROOT_FRACTION_VERSION,
    ROOT_QUADRATIC_ADVANCED_VERSION,
    ROOT_QUADRATIC_MIDDLE_VERSION,
    ROOT_RATIONAL_VERSION,
    domain_steps,
)
from app.engine.analysis_domain_solution import VERSION as DOMAIN_VERSION
from app.engine.analysis_domain_solution import VERSIONS as DOMAIN_VERSIONS
from app.engine.analysis_exponential_equations_solution import LINEAR as EXP_LINEAR_VERSION
from app.engine.analysis_exponential_equations_solution import MIXED as EXP_MIXED_VERSION
from app.engine.analysis_exponential_equations_solution import (
    SUBSTITUTION as EXP_SUBSTITUTION_VERSION,
)
from app.engine.analysis_exponential_equations_solution import VERSIONS as EXP_EQUATION_VERSIONS
from app.engine.analysis_exponential_equations_solution import exponential_equation_steps
from app.engine.analysis_exponential_inequalities_solution import PRODUCT as EXP_PRODUCT_VERSION
from app.engine.analysis_exponential_inequalities_solution import RATIONAL as EXP_RATIONAL_VERSION
from app.engine.analysis_exponential_inequalities_solution import (
    RECIPROCAL as EXP_RECIPROCAL_VERSION,
)
from app.engine.analysis_exponential_inequalities_solution import (
    SUBSTITUTION as EXP_RECIP_SUB_VERSION,
)
from app.engine.analysis_exponential_inequalities_solution import (
    VERSIONS as EXP_INEQUALITY_VERSIONS,
)
from app.engine.analysis_exponential_inequalities_solution import exponential_inequality_steps
from app.engine.analysis_inverse_quadratic_solution import (
    ADVANCED_VERSION as INVERSE_QUADRATIC_ADVANCED_VERSION,
)
from app.engine.analysis_inverse_quadratic_solution import (
    MIDDLE_VERSION as INVERSE_QUADRATIC_MIDDLE_VERSION,
)
from app.engine.analysis_inverse_quadratic_solution import (
    VERSION as INVERSE_QUADRATIC_VERSION,
)
from app.engine.analysis_inverse_quadratic_solution import (
    inverse_quadratic_steps,
)
from app.engine.analysis_inverse_quadratic_solution import (
    prompt_visual as inverse_quadratic_prompt_visual,
)
from app.engine.analysis_inverse_semicircle_solution import (
    ADVANCED_VERSION as INVERSE_SEMICIRCLE_ADVANCED_VERSION,
)
from app.engine.analysis_inverse_semicircle_solution import (
    MIDDLE_VERSION as INVERSE_SEMICIRCLE_MIDDLE_VERSION,
)
from app.engine.analysis_inverse_semicircle_solution import (
    VERSION as INVERSE_SEMICIRCLE_VERSION,
)
from app.engine.analysis_inverse_semicircle_solution import (
    inverse_semicircle_steps,
)
from app.engine.analysis_inverse_semicircle_solution import (
    prompt_visual as inverse_semicircle_prompt_visual,
)
from app.engine.analysis_inverse_trig_solution import inverse_trig_steps
from app.engine.analysis_log_equations_solution import DIFFERENCE as LOG_EQUATION_DIFFERENCE_VERSION
from app.engine.analysis_log_equations_solution import POWER as LOG_EQUATION_POWER_VERSION
from app.engine.analysis_log_equations_solution import QUADRATIC as LOG_EQUATION_QUADRATIC_VERSION
from app.engine.analysis_log_equations_solution import VERSIONS as LOG_EQUATION_VERSIONS
from app.engine.analysis_log_equations_solution import log_equation_steps
from app.engine.analysis_log_inequalities_solution import (
    DIFFERENCE as LOG_INEQUALITY_DIFFERENCE_VERSION,
)
from app.engine.analysis_log_inequalities_solution import LINEAR as LOG_INEQUALITY_LINEAR_VERSION
from app.engine.analysis_log_inequalities_solution import (
    OPPOSITE as LOG_INEQUALITY_OPPOSITE_VERSION,
)
from app.engine.analysis_log_inequalities_solution import VERSIONS as LOG_INEQUALITY_VERSIONS
from app.engine.analysis_log_inequalities_solution import log_inequality_steps
from app.engine.analysis_log_values_solution import CHANGE as LOG_VALUE_CHANGE_VERSION
from app.engine.analysis_log_values_solution import PRODUCT as LOG_VALUE_PRODUCT_VERSION
from app.engine.analysis_log_values_solution import RATIO as LOG_VALUE_RATIO_VERSION
from app.engine.analysis_log_values_solution import ROOT as LOG_VALUE_ROOT_VERSION
from app.engine.analysis_log_values_solution import log_value_steps
from app.engine.analysis_range_compose_solution import compose_prompt, compose_steps
from app.engine.analysis_range_levels_solution import (
    leveled_range_prompt,
    leveled_range_steps,
)
from app.engine.analysis_range_solution import (
    family_graph,
    family_params,
    range_graph,
    range_params,
    range_steps,
)
from app.engine.analysis_sequence_solution import (
    BOUND_L1,
    BOUND_L2,
    BOUND_L3,
    E_L1,
    E_L2,
    E_L3,
    LIMIT_L1,
    LIMIT_L2,
    LIMIT_L3,
    MONOTONE_L1,
    MONOTONE_L2,
    MONOTONE_L3,
    sequence_steps,
)
from app.engine.analysis_trig_equation_solution import prompt_visual as trig_equation_prompt_visual
from app.engine.analysis_trig_equation_solution import trig_equation_steps
from app.engine.analysis_trig_square_solution import (
    ADVANCED_VERSION as TRIG_SQUARE_ADVANCED_VERSION,
)
from app.engine.analysis_trig_square_solution import MIDDLE_VERSION as TRIG_SQUARE_MIDDLE_VERSION
from app.engine.analysis_trig_square_solution import VERSION as TRIG_SQUARE_VERSION
from app.engine.analysis_trig_square_solution import prompt_visual as trig_square_prompt_visual
from app.engine.analysis_trig_square_solution import trig_square_steps
from app.engine.generators.analysis_trig_equation_levels import (
    ADVANCED_VERSION as TRIG_EQUATION_ADVANCED_VERSION,
)
from app.engine.generators.analysis_trig_equation_levels import (
    MIDDLE_VERSION as TRIG_EQUATION_MIDDLE_VERSION,
)
from app.engine.generators.analysis_trig_equation_levels import (
    VERSION as TRIG_EQUATION_VERSION,
)
from app.engine.rendering import Issued, render
from app.engine.topics import analysis_exercises
from app.engine.topics.catalogue import topics

TOPICS = (
    "logic-and-propositions",
    "functions-and-sequences",
    "exponential-and-logarithmic",
    "trigonometric-functions",
    "limits-and-continuity",
    "differential-calculus",
    "basic-integrals",
)
LIMIT_EXERCISES = frozenset(
    {
        "limit-finite-point",
        "limit-infinity",
        "limit-standard",
        "limit-one-sided",
        "limit-parameters",
        "continuity-classification",
        "straight-line-asymptotes",
        "root-approximation",
    }
)
DERIVATIVE_EXERCISES = frozenset(
    {
        "derivative-definition",
        "explicit-derivative",
        "higher-order-derivative",
        "implicit-derivative",
        "parametric-derivative",
        "differential-approximation",
        "tangent-normal-line",
        "monotonicity-intervals",
        "local-extrema",
        "global-extrema",
        "convexity-inflections",
        "mean-value-theorem",
        "lhopital-limits",
        "applied-optimization",
        "related-rates",
    }
)
ANTIDERIVATIVE_EXERCISES = frozenset(
    {
        "table-antiderivative",
        "integral-substitution",
        "integral-by-parts",
        "rational-function-integral",
        "trigonometric-integral",
        "integration-method-choice",
    }
)
# Section 02 numeric sequences: type -> level -> versions, in the type list's order.
SEQUENCE_EXERCISES = {
    "sequence-limits": {1: LIMIT_L1, 2: LIMIT_L2, 3: LIMIT_L3},
    "sequence-monotonicity": {1: MONOTONE_L1, 2: MONOTONE_L2, 3: MONOTONE_L3},
    "sequence-bounds": {1: BOUND_L1, 2: BOUND_L2, 3: BOUND_L3},
    "sequence-e-limits": {1: E_L1, 2: E_L2, 3: E_L3},
}
app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
_lock = Lock()
_check_slot = BoundedSemaphore(1)
_requests: deque[float] = deque()
_problems: OrderedDict[str, tuple[float, Issued]] = OrderedDict()
_dist = Path(os.environ.get("MATHLOOP_ANALYSIS_PREVIEW_DIST", "__no_preview_build__")).resolve()


class Generate(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    topic: Literal[
        "logic-and-propositions",
        "functions-and-sequences",
        "exponential-and-logarithmic",
        "trigonometric-functions",
        "limits-and-continuity",
        "differential-calculus",
        "basic-integrals",
    ]
    level: int = Field(ge=1, le=5)
    exerciseType: (
        Literal[
            "trig-square",
            "trig-equations",
            "log-values",
            "log-equations",
            "log-inequalities",
            "exp-equations",
            "exp-inequalities",
            "function-range",
            "absolute-range",
            "composed-range",
            "function-composition",
            "inverse-quadratic",
            "inverse-semicircle",
            "domain-parabola",
            "domain-quotient",
            "domain-log-ratio",
            "domain-quartic",
            "domain-root-rational",
            "domain-rational",
            "domain-arcsin-affine",
            "domain-arctan-rational",
            "domain-arccos-square",
            "domain-arcsin-square",
            "domain-arccot-affine",
            "domain-quadratic-rational",
            "domain-mixed",
            "domain-piecewise",
            "sequence-limits",
            "sequence-monotonicity",
            "sequence-bounds",
            "sequence-e-limits",
            "limit-finite-point",
            "limit-infinity",
            "limit-standard",
            "limit-one-sided",
            "limit-parameters",
            "continuity-classification",
            "straight-line-asymptotes",
            "root-approximation",
            "derivative-definition",
            "explicit-derivative",
            "higher-order-derivative",
            "implicit-derivative",
            "parametric-derivative",
            "differential-approximation",
            "tangent-normal-line",
            "monotonicity-intervals",
            "local-extrema",
            "global-extrema",
            "convexity-inflections",
            "mean-value-theorem",
            "lhopital-limits",
            "applied-optimization",
            "related-rates",
            "table-antiderivative",
            "integral-substitution",
            "integral-by-parts",
            "rational-function-integral",
            "trigonometric-integral",
            "integration-method-choice",
        ]
        | None
    ) = None


class Answer(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    answer: str = Field(max_length=256)


@app.middleware("http")
async def local_limits(
    request: Request, call_next: Callable[[Request], Awaitable[Response]]
) -> Response:
    if request.url.path.startswith("/analysis-preview/"):
        length = request.headers.get("content-length", "0")
        if not length.isdecimal() or int(length) > 4096:
            return JSONResponse({"detail": "request_too_large"}, status_code=413)
        now = time.monotonic()
        with _lock:
            while _requests and _requests[0] <= now - 60:
                _requests.popleft()
            if len(_requests) >= 120:
                return JSONResponse({"detail": "rate_limited"}, status_code=429)
            _requests.append(now)
    response = await call_next(request)
    response.headers["Cache-Control"] = "no-store"
    response.headers["X-Content-Type-Options"] = "nosniff"
    return response


@app.get("/analysis-preview/topics")
def catalogue() -> dict[str, object]:
    current = topics()
    return {"items": [{"slug": slug, "levels": sorted(current[slug].levels)} for slug in TOPICS]}


@app.post("/analysis-preview/problems")
def generate(body: Generate) -> dict[str, object]:
    topic = topics()[body.topic]
    if body.level not in topic.levels:
        raise HTTPException(422, "unavailable_level")
    if body.exerciseType is not None:
        topic_slug: str
        level: int
        version: str
        if body.exerciseType == "trig-square":
            trig_square_versions = {
                1: TRIG_SQUARE_VERSION,
                2: TRIG_SQUARE_MIDDLE_VERSION,
                3: TRIG_SQUARE_ADVANCED_VERSION,
            }
            if body.topic != "trigonometric-functions" or body.level not in trig_square_versions:
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level = body.topic, body.level
            version = trig_square_versions[body.level]
        elif body.exerciseType == "inverse-quadratic":
            inverse_quadratic_versions = {
                1: INVERSE_QUADRATIC_VERSION,
                2: INVERSE_QUADRATIC_MIDDLE_VERSION,
                3: INVERSE_QUADRATIC_ADVANCED_VERSION,
            }
            if (
                body.topic != "functions-and-sequences"
                or body.level not in inverse_quadratic_versions
            ):
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level = body.topic, body.level
            version = inverse_quadratic_versions[body.level]
        elif body.exerciseType == "inverse-semicircle":
            inverse_semicircle_versions = {
                1: INVERSE_SEMICIRCLE_VERSION,
                2: INVERSE_SEMICIRCLE_MIDDLE_VERSION,
                3: INVERSE_SEMICIRCLE_ADVANCED_VERSION,
            }
            if (
                body.topic != "functions-and-sequences"
                or body.level not in inverse_semicircle_versions
            ):
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level = body.topic, body.level
            version = inverse_semicircle_versions[body.level]
        elif body.exerciseType == "function-composition":
            composition_versions = {
                1: (COMPOSITION_VERSION,),
                2: tuple(COMPOSITION_MIDDLE_VERSIONS),
                3: (COMPOSITION_ADVANCED_VERSION,),
            }
            if body.topic != "functions-and-sequences" or body.level not in composition_versions:
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level = body.topic, body.level
            version = secrets.choice(composition_versions[level])
        elif body.exerciseType in {"function-range", "absolute-range", "composed-range"}:
            if body.topic != "functions-and-sequences" or body.level not in (1, 2, 3):
                raise HTTPException(422, "unavailable_exercise_type")
            exercise = body.exerciseType.split("-")[0]
            version = f"analysis-{exercise}-range-{body.level}-v2"
            topic_slug, level = body.topic, body.level
        elif body.exerciseType == "exp-inequalities":
            choices_by_level = {
                1: (EXP_PRODUCT_VERSION,),
                2: (EXP_RECIPROCAL_VERSION,),
                3: (EXP_RECIP_SUB_VERSION, EXP_RATIONAL_VERSION),
            }
            if body.topic != "exponential-and-logarithmic" or body.level not in choices_by_level:
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level, version = (
                body.topic,
                body.level,
                secrets.choice(choices_by_level[body.level]),
            )
        elif body.exerciseType == "trig-equations":
            trig_equation_versions = {
                1: TRIG_EQUATION_VERSION,
                2: TRIG_EQUATION_MIDDLE_VERSION,
                3: TRIG_EQUATION_ADVANCED_VERSION,
            }
            if body.topic != "trigonometric-functions" or body.level not in trig_equation_versions:
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level = body.topic, body.level
            version = trig_equation_versions[body.level]
        elif body.exerciseType == "exp-equations":
            exp_equations = {
                1: EXP_LINEAR_VERSION,
                2: EXP_MIXED_VERSION,
                3: EXP_SUBSTITUTION_VERSION,
            }
            if body.topic != "exponential-and-logarithmic" or body.level not in exp_equations:
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level, version = body.topic, body.level, exp_equations[body.level]
        elif body.exerciseType == "log-inequalities":
            log_inequalities = {
                1: LOG_INEQUALITY_LINEAR_VERSION,
                2: LOG_INEQUALITY_DIFFERENCE_VERSION,
                3: LOG_INEQUALITY_OPPOSITE_VERSION,
            }
            if body.topic != "exponential-and-logarithmic" or body.level not in log_inequalities:
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level, version = body.topic, body.level, log_inequalities[body.level]
        elif body.exerciseType == "log-equations":
            log_equations = {
                1: LOG_EQUATION_POWER_VERSION,
                2: LOG_EQUATION_DIFFERENCE_VERSION,
                3: LOG_EQUATION_QUADRATIC_VERSION,
            }
            if body.topic != "exponential-and-logarithmic" or body.level not in log_equations:
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level, version = body.topic, body.level, log_equations[body.level]
        elif body.exerciseType == "log-values":
            log_values = {
                1: (LOG_VALUE_PRODUCT_VERSION,),
                2: (LOG_VALUE_CHANGE_VERSION, LOG_VALUE_ROOT_VERSION),
                3: (LOG_VALUE_RATIO_VERSION,),
            }
            if body.topic != "exponential-and-logarithmic" or body.level not in log_values:
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level, version = (
                body.topic,
                body.level,
                secrets.choice(log_values[body.level]),
            )
        elif body.exerciseType in {"domain-arcsin-square", "domain-arccos-square"}:
            inverse_square_versions = {
                "domain-arcsin-square": {
                    1: ARCSIN_SQUARE_BASIC_VERSION,
                    2: ARCSIN_SQUARE_VERSION,
                    3: ARCSIN_SQUARE_ADVANCED_VERSION,
                },
                "domain-arccos-square": {
                    1: ARCCOS_SQUARE_BASIC_VERSION,
                    2: ARCCOS_VERSION,
                    3: ARCCOS_SQUARE_ADVANCED_VERSION,
                },
            }
            inverse_level_versions = inverse_square_versions[body.exerciseType]
            if body.topic != "functions-and-sequences" or body.level not in inverse_level_versions:
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level, version = body.topic, body.level, inverse_level_versions[body.level]
        elif body.exerciseType == "domain-quadratic-rational":
            cancel_versions = {
                1: QUADRATIC_RATIONAL_VERSION,
                2: CANCEL_MIDDLE_VERSION,
                3: RATIONAL_THREE_VERSION,
            }
            if body.topic != "functions-and-sequences" or body.level not in cancel_versions:
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level, version = body.topic, body.level, cancel_versions[body.level]
        elif body.exerciseType == "domain-arccot-affine":
            arccot_versions = {
                1: ARCCOT_VERSION,
                2: ARCCOT_MIDDLE_VERSION,
                3: ARCCOT_ADVANCED_VERSION,
            }
            if body.topic != "functions-and-sequences" or body.level not in arccot_versions:
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level, version = body.topic, body.level, arccot_versions[body.level]
        elif body.exerciseType == "domain-quartic":
            quartic_versions = {
                1: QUARTIC_VERSION,
                2: QUARTIC_MIDDLE_VERSION,
                3: QUARTIC_ADVANCED_VERSION,
            }
            if body.topic != "functions-and-sequences" or body.level not in quartic_versions:
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level, version = body.topic, body.level, quartic_versions[body.level]
        elif body.exerciseType == "domain-arcsin-affine":
            arcsin_versions = {
                1: ARCSIN_VERSION,
                2: ARCSIN_AFFINE_MIDDLE_VERSION,
                3: ARCSIN_AFFINE_ADVANCED_VERSION,
            }
            if body.topic != "functions-and-sequences" or body.level not in arcsin_versions:
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level, version = body.topic, body.level, arcsin_versions[body.level]
        elif body.exerciseType == "domain-root-rational":
            rootquad_versions = {
                1: ROOT_RATIONAL_VERSION,
                2: ROOT_QUADRATIC_MIDDLE_VERSION,
                3: ROOT_QUADRATIC_ADVANCED_VERSION,
            }
            if body.topic != "functions-and-sequences" or body.level not in rootquad_versions:
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level, version = body.topic, body.level, rootquad_versions[body.level]
        elif body.exerciseType == "domain-piecewise":
            piecewise_versions = {
                1: PIECEWISE_BASIC_VERSION,
                2: PIECEWISE_MIDDLE_VERSION,
                3: PIECEWISE_DOMAIN_VERSION,
            }
            if body.topic != "functions-and-sequences" or body.level not in piecewise_versions:
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level, version = body.topic, body.level, piecewise_versions[body.level]
        elif body.exerciseType == "domain-arctan-rational":
            arctan_versions = {
                1: ARCTAN_VERSION,
                2: ARCTAN_MIDDLE_VERSION,
                3: ARCTAN_ADVANCED_VERSION,
            }
            if body.topic != "functions-and-sequences" or body.level not in arctan_versions:
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level, version = body.topic, body.level, arctan_versions[body.level]
        elif body.exerciseType == "domain-rational":
            rational_versions = {
                1: QUADRATIC_RATIONAL_VERSION,
                2: RATIONAL_VERSION,
                3: RATIONAL_THREE_VERSION,
            }
            if body.topic != "functions-and-sequences" or body.level not in rational_versions:
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level, version = body.topic, body.level, rational_versions[body.level]
        elif body.exerciseType == "domain-quotient":
            denroot_versions = {
                1: DENROOT_BASIC_VERSION,
                2: QUOTIENT_VERSION,
                3: DENROOT_ADVANCED_VERSION,
            }
            if body.topic != "functions-and-sequences" or body.level not in denroot_versions:
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level, version = body.topic, body.level, denroot_versions[body.level]
        elif body.exerciseType == "domain-parabola":
            root_versions = {1: ROOT_RATIONAL_VERSION, 2: DOMAIN_VERSION, 3: ROOT_FRACTION_VERSION}
            if body.topic != "functions-and-sequences" or body.level not in root_versions:
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level, version = body.topic, body.level, root_versions[body.level]
        elif body.exerciseType == "domain-log-ratio":
            log_versions = {
                1: LOG_BASIC_V2_VERSION,
                2: LOG_MIDDLE_VERSION,
                3: LOG_ADVANCED_V2_VERSION,
            }
            if body.topic != "functions-and-sequences" or body.level not in log_versions:
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level, version = body.topic, body.level, log_versions[body.level]
        elif body.exerciseType == "domain-mixed":
            versions = {
                1: (ROOT_RATIONAL_VERSION, QUADRATIC_RATIONAL_VERSION),
                2: (QUOTIENT_VERSION, LOG_RATIO_VERSION),
                3: (ARCSIN_SQUARE_VERSION, ARCCOS_VERSION, PIECEWISE_DOMAIN_VERSION),
            }
            if body.topic != "functions-and-sequences" or body.level not in versions:
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level, version = (
                body.topic,
                body.level,
                secrets.choice(versions[body.level]),
            )
        elif body.exerciseType in LIMIT_EXERCISES:
            versions = analysis_exercises.versions(body.topic, body.exerciseType, body.level)
            if not versions:
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level = body.topic, body.level
            version = secrets.choice(versions)
        elif body.exerciseType in DERIVATIVE_EXERCISES:
            versions = analysis_exercises.versions(body.topic, body.exerciseType, body.level)
            if body.topic != "differential-calculus" or not versions:
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level = body.topic, body.level
            version = secrets.choice(versions)
        elif body.exerciseType in ANTIDERIVATIVE_EXERCISES:
            versions = analysis_exercises.versions(body.topic, body.exerciseType, body.level)
            if body.topic != "basic-integrals" or not versions:
                raise HTTPException(422, "unavailable_exercise_type")
            topic_slug, level = body.topic, body.level
            version = secrets.choice(versions)
        elif body.exerciseType in SEQUENCE_EXERCISES:
            sequence_versions = SEQUENCE_EXERCISES[body.exerciseType]
            if body.topic != "functions-and-sequences" or body.level not in sequence_versions:
                raise HTTPException(422, "unavailable_exercise_type")
            choices = sequence_versions[body.level]
            topic_slug, level = body.topic, body.level
            version = choices[0] if len(choices) == 1 else secrets.choice(choices)
        else:
            raise HTTPException(422, "unavailable_exercise_type")
        if (body.topic, body.level) != (topic_slug, level):
            raise HTTPException(422, "unavailable_exercise_type")
        generator = engine._registry().get(version)
        task = generator.build(generator.draw(secrets.randbelow(10**16)))
    else:
        task = topic.generate(body.level, secrets.randbelow(10**16), engine._registry())
    issued = render(task, engine._registry())
    identifier = secrets.token_urlsafe(24)
    now = time.monotonic()
    with _lock:
        while _problems and (len(_problems) >= 64 or next(iter(_problems.values()))[0] <= now):
            _problems.popitem(last=False)
        _problems[identifier] = (now + 3600, issued)
    public = {
        "id": identifier,
        "topic": body.topic,
        "level": body.level,
        "statement": issued.statement,
        **engine.problem_projection(issued.record),
    }
    inverse_graph = inverse_quadratic_prompt_visual(issued.record)
    if inverse_graph is not None:
        public["promptVisual"] = inverse_graph
    semicircle_graph = inverse_semicircle_prompt_visual(issued.record)
    if semicircle_graph is not None:
        public["promptVisual"] = semicircle_graph
    composition_graph = composition_prompt_visual(issued.record)
    if composition_graph is not None:
        public["promptVisual"] = composition_graph
    trig_graph = trig_equation_prompt_visual(issued.record)
    if trig_graph is not None:
        public["promptVisual"] = trig_graph
    if issued.statement_visual is not None:
        public["statementVisual"] = issued.statement_visual
    trig_square_graph = trig_square_prompt_visual(issued.record)
    if trig_square_graph is not None:
        public["promptVisual"] = trig_square_graph
    range_data = range_params(issued.record)
    if range_data is not None:
        public["promptVisual"] = range_graph(*range_data)
    family_data = family_params(issued.record)
    if family_data is not None:
        family, family_level, family_parameters = family_data
        public["promptVisual"] = family_graph(family, family_level, family_parameters)
    leveled_graph = leveled_range_prompt(issued.record) or compose_prompt(issued.record)
    if leveled_graph is not None:
        public["promptVisual"] = leveled_graph
    return public


def _problem(identifier: str) -> Issued:
    with _lock:
        item = _problems.get(identifier)
        if item is None or item[0] <= time.monotonic():
            _problems.pop(identifier, None)
            raise HTTPException(404, "preview_problem_expired")
        return item[1]


def _check(record: dict[str, object], answer: str) -> str:
    """Use one bounded-time child on Windows; production uses the Linux-limited worker."""
    if not _check_slot.acquire(blocking=False):
        raise HTTPException(503, "checker_busy")
    try:
        completed = subprocess.run(  # noqa: S603
            (sys.executable, "-B", str(Path(__file__).resolve()), "--check-worker"),
            input=json.dumps({"record": record, "answer": answer}).encode(),
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            cwd=Path(__file__).resolve().parent,
            timeout=12,
            check=False,
        )
        result = completed.stdout.decode("ascii").strip()
        if completed.returncode != 0 or result not in {
            "correct",
            "incorrect",
            "invalid",
            "missing_constant",
        }:
            raise HTTPException(503, "checker_unavailable")
        return result
    except (OSError, subprocess.TimeoutExpired, UnicodeError) as exc:
        raise HTTPException(503, "checker_unavailable") from exc
    finally:
        _check_slot.release()


@app.post("/analysis-preview/problems/{identifier}/check")
def check(identifier: str, body: Answer) -> dict[str, str]:
    return {"result": _check(_problem(identifier).record, body.answer)}


@app.post("/analysis-preview/problems/{identifier}/answer")
def answer(identifier: str) -> dict[str, str]:
    return {"answerLatex": _problem(identifier).answer_latex}


@app.post("/analysis-preview/problems/{identifier}/solution")
def solution(identifier: str) -> dict[str, object]:
    issued = _problem(identifier)
    sequence = sequence_steps(issued.record)
    if sequence is not None:
        return {"steps": sequence}
    inverse_quadratic = inverse_quadratic_steps(issued.record)
    if inverse_quadratic is not None:
        return {"steps": inverse_quadratic}
    inverse_semicircle = inverse_semicircle_steps(issued.record)
    if inverse_semicircle is not None:
        return {"steps": inverse_semicircle}
    composition = composition_steps(issued.record)
    if composition is not None:
        return {"steps": composition}
    trig_equation = trig_equation_steps(issued.record)
    if trig_equation is not None:
        return {"steps": trig_equation}
    steps = inverse_trig_steps(issued.record)
    if steps is None:
        steps = trig_square_steps(issued.record)
    if steps is None:
        steps = domain_steps(issued.record)
    if steps is None:
        steps = log_value_steps(issued.record)
    if steps is None:
        steps = log_equation_steps(issued.record)
    if steps is None:
        steps = log_inequality_steps(issued.record)
    if steps is None:
        steps = exponential_equation_steps(issued.record)
    if steps is None:
        steps = exponential_inequality_steps(issued.record)
    if steps is None:
        steps = range_steps(issued.record)
    if steps is None:
        steps = leveled_range_steps(issued.record)
    if steps is None:
        steps = compose_steps(issued.record)
    return {
        "steps": steps if steps is not None else issued.steps,
        **(
            {"visual": issued.visual}
            if issued.visual
            and issued.record["generator_version"]
            not in (
                DOMAIN_VERSIONS
                | LOG_EQUATION_VERSIONS
                | LOG_INEQUALITY_VERSIONS
                | EXP_EQUATION_VERSIONS
                | EXP_INEQUALITY_VERSIONS
            )
            else {}
        ),
    }


@app.get("/")
@app.get("/practice")
def index() -> FileResponse:
    path = _dist / "local-analysis-preview.html"
    if not path.is_file():
        raise HTTPException(404)
    return FileResponse(path)


@app.get("/assets/{asset_path:path}")
def asset(asset_path: str) -> FileResponse:
    directory = (_dist / "assets").resolve()
    path = (directory / asset_path).resolve()
    if not path.is_relative_to(directory) or not path.is_file():
        raise HTTPException(404)
    return FileResponse(path)


def _check_worker() -> None:
    from app.math_input import MathInputError, parse_answer_input

    try:
        request = json.loads(sys.stdin.buffer.read(4096))
        record, answer_text = request["record"], request["answer"]
        task = engine.replay(record)
        tree = parse_answer_input(
            answer_text,
            engine.input_kind(record),
            engine.input_variables(record),
            contract=engine.input_contract(record),
        )
        result = task.answer.check(tree)
    except MathInputError:
        result = "invalid"
    except Exception:
        raise SystemExit(1) from None
    sys.stdout.write(result)


if __name__ == "__main__":
    if sys.argv[1:] == ["--check-worker"]:
        _check_worker()
    else:
        import uvicorn

        uvicorn.run(app, host="127.0.0.1", port=5190, access_log=False)
