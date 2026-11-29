#!/usr/bin/env python3
"""List Analysis registry choices as audit evidence, not publication decisions."""

from __future__ import annotations

import csv
import inspect
import json
import sys
from collections import defaultdict
from functools import partial
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = (
    "topic_slug",
    "served",
    "mixed_weight",
    "legacy_difficulty",
    "choice_index",
    "generator_version",
    "generator_family",
    "answer_kind",
    "variant_rule",
    "generator_source",
    "source_family_refs",
    "source_item_refs",
    "source_candidate_refs",
    "source_family_hints",
    "related_targets",
    "assessment_refs",
    "scope_basis",
    "access_decision",
    "readiness",
    "internal_variants",
)


def predicate_name(predicate: object) -> str:
    """Describe a trusted registry predicate without executing or serializing it."""
    if isinstance(predicate, partial):
        arguments = [repr(value) for value in predicate.args]
        arguments.extend(
            f"{key}={value!r}" for key, value in sorted((predicate.keywords or {}).items())
        )
        return f"{predicate_name(predicate.func)}({', '.join(arguments)})"
    return f"{predicate.__module__}.{predicate.__qualname__}"  # type: ignore[attr-defined]


def source_path(generator: object) -> str:
    """Locate the generator's evaluation function or, if absent, its class."""
    target = getattr(generator, "evaluate", None) or type(generator)
    filename = inspect.getsourcefile(target)
    if filename is None:
        return "unknown"
    try:
        return Path(filename).resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return "outside-repository"


def main() -> None:
    sys.path.insert(0, str(ROOT / "backend"))
    from app.engine.blocks.differentiation import partial as partials
    from app.engine.blocks.differentiation import single
    from app.engine.blocks.integral_forms.form import BOUNDS, METHODS
    from app.engine.blocks.multiple import double, triple
    from app.engine.generators.analysis import AnalysisGenerator
    from app.engine.generators.catalogue import registry
    from app.engine.generators.differentiation import PartialDerivatives, SingleDerivatives
    from app.engine.generators.integrals import IntegralGenerator
    from app.engine.generators.multiple import DoubleIntegrals, TripleIntegrals
    from app.engine.topics.catalogue import topics

    index_path = ROOT / "docs" / "architecture" / "analysis_pdf_source_index.json"
    source_index = json.loads(index_path.read_text(encoding="utf-8"))
    references: dict[str, set[str]] = defaultdict(set)
    candidate_references: dict[str, set[str]] = defaultdict(set)
    for reference, family in source_index["family_contracts"].items():
        for version in family.get("verified_versions", ()):
            references[version].add(reference)
        for version in family.get("candidate_versions", ()):
            candidate_references[version].add(reference)

    item_references: dict[str, set[str]] = defaultdict(set)
    for item in source_index["items"]:
        versions = set(item.get("verified_versions", ()))
        for component in item.get("components", ()):
            versions.update(component.get("verified_versions", ()))
        for version in versions:
            item_references[version].add(item["id"])

    related_targets: dict[str, set[str]] = defaultdict(set)
    related_bases: dict[str, set[str]] = defaultdict(set)
    family_type_hints: dict[str, set[str]] = defaultdict(set)
    scope_decisions: dict[str, set[str]] = defaultdict(set)
    crosswalk = ROOT / "docs" / "architecture" / "analysis_curriculum_target_coverage.csv"
    with crosswalk.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            for reference in filter(None, row["candidate_source_refs"].split(";")):
                family_type_hints[reference].add(row["type_id"])
            for version in filter(None, row["candidate_versions"].split(";")):
                related_targets[version].add(f"{row['type_id']}/L{row['target_level']}")
                related_bases[version].add(row["scope_basis"])
                if row["coverage_status"] == "scope_decision":
                    scope_decisions[version].add(row["specific_gap"])

    assessments: dict[tuple[str, str, str], list[str]] = defaultdict(list)
    assessment_path = ROOT / "docs" / "architecture" / "analysis_curriculum_assessments.csv"
    with assessment_path.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            key = (row["topic_slug"], row["legacy_difficulty"], row["generator_version"])
            assessments[key].append(row["assessment_id"])

    generators = registry()
    writer = csv.DictWriter(sys.stdout, fieldnames=FIELDS, lineterminator=chr(10))
    writer.writeheader()
    for slug, topic in sorted(topics().items()):
        if topic.area != "mathematical-analysis":
            continue
        for level, choices in sorted(topic.levels.items()):
            for position, choice in enumerate(choices):
                generator = generators.get(choice.generator)
                version = choice.generator
                source_hints = {
                    type_id
                    for reference in references[version]
                    for type_id in family_type_hints[reference]
                }
                if scope_decisions[version]:
                    scope = "owner decision required: " + " | ".join(
                        sorted(scope_decisions[version])
                    )
                elif related_bases[version]:
                    scope = "related target basis: " + " | ".join(sorted(related_bases[version]))
                elif references[version] or item_references[version]:
                    scope = "exercise index only; course fit unassessed"
                elif candidate_references[version]:
                    scope = "candidate exercise index only; course fit unassessed"
                else:
                    scope = "unassessed"
                variants = "unexamined"
                if isinstance(generator, (DoubleIntegrals, TripleIntegrals)):
                    templates = (
                        triple.TEMPLATES
                        if isinstance(generator, TripleIntegrals)
                        else double.TEMPLATES
                    )
                    names = sorted(
                        f"{name}={len(template.variants)}"
                        for name, template in templates.items()
                        if template.difficulty == level
                    )
                    variants = "enumerated: " + "; ".join(names) + "; review pending"
                elif isinstance(generator, IntegralGenerator):
                    family = generator.form_family
                    names = sorted(
                        name
                        for name, template in METHODS[family].TEMPLATES.items()
                        if template.difficulty == level
                        and (not generator.bounded or (family, name) in BOUNDS)
                    )
                    variants = "templates: " + "; ".join(names) + "; review pending"
                elif isinstance(generator, (SingleDerivatives, PartialDerivatives)):
                    templates = (
                        partials.TEMPLATES
                        if isinstance(generator, PartialDerivatives)
                        else single.TEMPLATES
                    )
                    names = sorted(
                        f"{name}({template.kind})"
                        if isinstance(generator, PartialDerivatives)
                        else name
                        for name, template in templates.items()
                        if template.difficulty == level
                    )
                    variants = "templates: " + "; ".join(names) + "; review pending"
                elif isinstance(generator, AnalysisGenerator):
                    variants = "templates: " + "; ".join(generator.templates) + "; review pending"
                writer.writerow(
                    {
                        "topic_slug": slug,
                        "served": str(topic.served).lower(),
                        "mixed_weight": topic.mixed_weight,
                        "legacy_difficulty": level,
                        "choice_index": position,
                        "generator_version": choice.generator,
                        "generator_family": generator.family,
                        "answer_kind": generator.answer.kind,
                        "variant_rule": predicate_name(choice.predicate),
                        "generator_source": source_path(generator),
                        "source_family_refs": ";".join(sorted(references[choice.generator])),
                        "source_item_refs": ";".join(sorted(item_references[choice.generator])),
                        "source_candidate_refs": ";".join(sorted(candidate_references[version])),
                        "source_family_hints": ";".join(sorted(source_hints)),
                        "related_targets": ";".join(sorted(related_targets[version])),
                        "assessment_refs": ";".join(sorted(assessments[slug, str(level), version])),
                        "scope_basis": scope,
                        "access_decision": (
                            "retain current access pending review"
                            if topic.served
                            else "preserve historical opening"
                        ),
                        "readiness": "unassessed",
                        "internal_variants": variants,
                    }
                )


if __name__ == "__main__":
    main()
