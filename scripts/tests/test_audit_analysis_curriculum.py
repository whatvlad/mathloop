"""Behavior checks for the non-runtime Analysis registry inventory."""

from __future__ import annotations

import csv
import io
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class AuditInventoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        command = [sys.executable, "-B", str(ROOT / "scripts" / "audit_analysis_curriculum.py")]
        result = subprocess.run(  # noqa: S603 - fixed interpreter and repository script
            command, cwd=ROOT, capture_output=True, text=True, encoding="utf-8-sig"
        )
        if result.returncode:
            raise AssertionError(result.stderr)
        cls.generated_inventory = result.stdout.encode("utf-8")
        cls.rows = list(csv.DictReader(io.StringIO(result.stdout)))

    def test_checked_in_inventory_matches_regenerated_registry(self):
        inventory_path = ROOT / "docs" / "architecture" / "analysis_curriculum_inventory.csv"
        checked_in = inventory_path.read_bytes().replace(b"\r\n", b"\n")
        self.assertEqual(checked_in, self.generated_inventory)

    def test_shared_generator_keeps_both_topic_choices(self):
        records = {
            (row["topic_slug"], row["legacy_difficulty"])
            for row in self.rows
            if row["generator_version"] == "practice-basic-definite-v1"
        }
        self.assertIn(("basic-integrals", "1"), records)
        self.assertIn(("definite-integrals", "1"), records)

    def test_existing_source_reference_is_linked_without_claiming_readiness(self):
        row = next(
            row
            for row in self.rows
            if row["generator_version"] == "analysis1-limits-monotone-rational-v1"
        )
        self.assertEqual(row["topic_slug"], "functions-and-sequences")
        self.assertEqual(row["legacy_difficulty"], "3")
        self.assertIn("AM1/25", row["source_family_refs"].split(";"))
        self.assertIn("02.02/L3", row["related_targets"].split(";"))
        self.assertIn("SYL-A1.2", row["scope_basis"])
        self.assertEqual(row["readiness"], "unassessed")

    def test_internal_template_split_is_not_hidden_by_a_generic_choice(self):
        row = next(
            row
            for row in self.rows
            if row["generator_version"] == "practice-triple-v1" and row["legacy_difficulty"] == "3"
        )
        self.assertIn("_multiple_level", row["variant_rule"])
        self.assertIn("3", row["variant_rule"])
        self.assertEqual(
            row["internal_variants"], "enumerated: cylinder=2; simplex=2; review pending"
        )
        self.assertIn("EXT-TI", row["scope_basis"])
        self.assertEqual(row["readiness"], "unassessed")

    def test_second_kind_endpoint_retains_an_explicit_scope_decision(self):
        row = next(
            row
            for row in self.rows
            if row["generator_version"] == "analysis1-integrals-substitute-square-at-endpoint-v1"
        )
        self.assertIn("08.02/L3", row["related_targets"].split(";"))
        self.assertIn("owner decision required:", row["scope_basis"])
        self.assertIn("second-kind improper", row["scope_basis"])
        self.assertEqual(row["readiness"], "unassessed")

    def test_bounded_integral_templates_exclude_unavailable_forms(self):
        rows = {
            row["generator_version"]: row
            for row in self.rows
            if row["topic_slug"] == "basic-integrals"
            and row["legacy_difficulty"] == "1"
            and row["generator_version"] in {"practice-basic-v1", "practice-basic-definite-v1"}
        }
        self.assertIn("constant", rows["practice-basic-v1"]["internal_variants"])
        self.assertNotIn("constant", rows["practice-basic-definite-v1"]["internal_variants"])
        self.assertIn("power", rows["practice-basic-definite-v1"]["internal_variants"])

    def test_double_and_partial_templates_show_distinct_objectives(self):
        double = next(
            row
            for row in self.rows
            if row["generator_version"] == "practice-double-v1" and row["legacy_difficulty"] == "3"
        )
        partial = next(
            row
            for row in self.rows
            if row["generator_version"] == "practice-partial-v1" and row["legacy_difficulty"] == "5"
        )
        self.assertIn("polar_annulus=2", double["internal_variants"])
        self.assertIn("type_one=3", double["internal_variants"])
        self.assertIn("scaled_polar(jacobian)", partial["internal_variants"])
        self.assertEqual(partial["readiness"], "unassessed")

    def test_source_family_suggestions_do_not_claim_version_readiness(self):
        row = next(
            row
            for row in self.rows
            if row["generator_version"] == "analysis1-limits-arithmetic-sum-ratio-v1"
        )
        self.assertIn("02.01", row["source_family_hints"].split(";"))
        self.assertEqual(row["related_targets"], "")
        self.assertEqual(row["scope_basis"], "exercise index only; course fit unassessed")
        self.assertEqual(row["readiness"], "unassessed")

    def test_unmatched_source_family_is_not_declared_out_of_scope(self):
        row = next(
            row
            for row in self.rows
            if row["generator_version"] == "analysis2-double-integral-paraboloid-patch-v1"
        )
        self.assertEqual(row["source_family_hints"], "")
        self.assertEqual(row["scope_basis"], "exercise index only; course fit unassessed")

    def test_index_only_choices_without_a_type_hint_keep_explicit_scope_decisions(self):
        choices = [
            row
            for row in self.rows
            if row["served"] == "true"
            and row["scope_basis"] == "exercise index only; course fit unassessed"
            and not row["source_family_hints"]
        ]
        self.assertTrue(choices)
        self.assertTrue(all(row["assessment_refs"] for row in choices))
        self.assertTrue(
            all(row["access_decision"] == "retain current access pending review" for row in choices)
        )
        self.assertTrue(all(row["readiness"] == "unassessed" for row in choices))

    def test_candidate_index_reference_is_not_a_verified_reference(self):
        row = next(row for row in self.rows if row["generator_version"] == "analysis1-domain-v1")
        self.assertIn("AM1/5", row["source_candidate_refs"].split(";"))
        self.assertNotIn("AM1/5", row["source_family_refs"].split(";"))
        self.assertEqual(row["readiness"], "unassessed")

    def test_self_review_and_historical_view_remain_distinguishable(self):
        review = next(
            row
            for row in self.rows
            if row["generator_version"] == "analysis1-review-vertical-shift-v1"
        )
        historical = next(row for row in self.rows if row["topic_slug"] == "indefinite-integrals")
        self.assertEqual(review["answer_kind"], "self_review")
        self.assertIn("AM1/9/a", review["source_item_refs"].split(";"))
        self.assertEqual(review["served"], "true")
        self.assertEqual(review["access_decision"], "retain current access pending review")
        self.assertEqual(historical["served"], "false")
        self.assertEqual(historical["access_decision"], "preserve historical opening")

    def test_evidence_backed_finding_attaches_only_to_the_reviewed_choice(self):
        assessed = next(
            row
            for row in self.rows
            if row["generator_version"] == "analysis1-integrals-square-exponential-v1"
        )
        generic = next(
            row
            for row in self.rows
            if row["generator_version"] == "practice-parts-v1" and row["legacy_difficulty"] == "2"
        )
        self.assertIn("F01", assessed["assessment_refs"].split(";"))
        self.assertEqual(assessed["readiness"], "unassessed")
        self.assertNotIn("F01", generic["assessment_refs"].split(";"))

    def test_individual_self_review_decision_does_not_imply_auto_checking(self):
        row = next(
            row
            for row in self.rows
            if row["generator_version"] == "analysis1-review-vertical-shift-v1"
        )
        self.assertIn("F08", row["assessment_refs"].split(";"))
        self.assertEqual(row["answer_kind"], "self_review")
        self.assertEqual(row["readiness"], "unassessed")

    def test_generic_parts_assessments_follow_actual_legacy_levels(self):
        choices = {
            row["legacy_difficulty"]: row
            for row in self.rows
            if row["topic_slug"] == "integration-by-parts"
            and row["generator_version"] == "practice-parts-v1"
        }
        self.assertEqual(choices["1"]["assessment_refs"], "F19")
        self.assertEqual(choices["2"]["assessment_refs"], "F20")
        self.assertEqual(choices["3"]["assessment_refs"], "F21")
        self.assertTrue(all(row["readiness"] == "unassessed" for row in choices.values()))

    def test_each_assessment_identifies_one_declared_choice(self):
        path = ROOT / "docs" / "architecture" / "analysis_curriculum_assessments.csv"
        with path.open(encoding="utf-8-sig", newline="") as stream:
            assessments = list(csv.DictReader(stream))
        ids = [row["assessment_id"] for row in assessments]
        self.assertEqual(len(ids), len(set(ids)))
        for assessment in assessments:
            matches = [
                row
                for row in self.rows
                if row["generator_version"] == assessment["generator_version"]
                and row["topic_slug"] == assessment["topic_slug"]
                and row["legacy_difficulty"] == assessment["legacy_difficulty"]
            ]
            self.assertEqual(len(matches), 1, assessment["assessment_id"])
            self.assertIn(assessment["assessment_id"], matches[0]["assessment_refs"].split(";"))

    def test_assessment_separates_source_items_from_extension_and_scope(self):
        path = ROOT / "docs" / "architecture" / "analysis_curriculum_assessments.csv"
        with path.open(encoding="utf-8-sig", newline="") as stream:
            assessments = list(csv.DictReader(stream))
        triple = next(row for row in assessments if row["assessment_id"] == "F28")
        family_only = next(
            row
            for row in assessments
            if row["generator_version"] == "elementary-quantifier-order-v1"
        )
        self.assertEqual(triple["source_items"], "")
        self.assertIn("EXT-TI", triple["scope_basis"])
        self.assertEqual(family_only["source_items"], "")
        self.assertIn("AM1/4", family_only["scope_basis"])

    def test_trig_preparation_findings_distinguish_square_and_fourth_power(self):
        path = ROOT / "docs" / "architecture" / "analysis_curriculum_assessments.csv"
        with path.open(encoding="utf-8-sig", newline="") as stream:
            assessments = {row["assessment_id"]: row for row in csv.DictReader(stream)}
        self.assertEqual(assessments["F77"]["finding_kind"], "partial_review")
        self.assertEqual(assessments["F82"]["finding_kind"], "solution_gap")
        self.assertIn("square", assessments["F82"]["finding"].lower())

    def test_trig_domain_assessments_distinguish_restrictions_from_identity_support(self):
        path = ROOT / "docs" / "architecture" / "analysis_curriculum_assessments.csv"
        with path.open(encoding="utf-8-sig", newline="") as stream:
            assessments = {row["assessment_id"]: row for row in csv.DictReader(stream)}
        self.assertIn("01.02/L2", assessments["F80"]["target_relation"])
        self.assertIn("01.02/L2", assessments["F81"]["target_relation"])
        self.assertIn("01.02/L3", assessments["F84"]["target_relation"])
        self.assertIn("supporting", assessments["F78"]["target_relation"])
        self.assertEqual(assessments["F80"]["finding_kind"], "solution_gap")
        self.assertEqual(assessments["F84"]["finding_kind"], "solution_gap")

    def test_logic_formula_assessment_does_not_claim_truth_table_entry(self):
        path = ROOT / "docs" / "architecture" / "analysis_curriculum_assessments.csv"
        with path.open(encoding="utf-8-sig", newline="") as stream:
            assessments = {row["generator_version"]: row for row in csv.DictReader(stream)}
        for version in (
            "elementary-logic-negation-and-v1",
            "elementary-logic-negation-or-v1",
            "elementary-logic-negation-implication-v1",
            "elementary-logic-negation-equivalence-v1",
        ):
            self.assertEqual(assessments[version]["finding_kind"], "answer_contract_gap")
            self.assertIn("truth table", assessments[version]["finding"].lower())
        self.assertEqual(
            assessments["elementary-logic-negation-not-v1"]["finding_kind"], "partial_review"
        )

    def test_domain_assessments_distinguish_contracts_and_solution_gaps(self):
        path = ROOT / "docs" / "architecture" / "analysis_curriculum_assessments.csv"
        with path.open(encoding="utf-8-sig", newline="") as stream:
            assessments = {row["generator_version"]: row for row in csv.DictReader(stream)}
        legacy = assessments["analysis1-domain-v1"]
        self.assertEqual(legacy["finding_kind"], "answer_contract_gap")
        self.assertIn("endpoint", legacy["finding"].lower())
        self.assertEqual(legacy["source_items"], "")
        for version in (
            "elementary-domain-root-quotient-v1",
            "elementary-domain-log-ratio-v1",
        ):
            self.assertEqual(assessments[version]["finding_kind"], "partial_review")
            self.assertIn("reveal", assessments[version]["finding"].lower())
            self.assertIn("unverified", assessments[version]["remaining"].lower())
            self.assertIn("01.02/L2", assessments[version]["target_relation"])
        self.assertIn(
            "01.02/L1", assessments["elementary-domain-root-rational-v1"]["target_relation"]
        )
        self.assertIn(
            "cancel", assessments["elementary-domain-quadratic-rational-v1"]["finding"].lower()
        )
        exponential = assessments["elementary-domain-exponential-root-v1"]
        self.assertEqual(exponential["finding_kind"], "partial_review")
        self.assertIn("not reconciled", exponential["remaining"])
        self.assertIn("exponential", exponential["finding"].lower())
        crosswalk = ROOT / "docs" / "architecture" / "analysis_curriculum_target_coverage.csv"
        with crosswalk.open(encoding="utf-8-sig", newline="") as stream:
            level_one = next(
                row
                for row in csv.DictReader(stream)
                if row["type_id"] == "01.02" and row["target_level"] == "1"
            )
        self.assertIn("elementary-domain-root-rational-v1", level_one["candidate_versions"])
        self.assertEqual(level_one["readiness"], "unassessed")

    def test_inverse_trig_domains_distinguish_preparation_and_composition(self):
        path = ROOT / "docs" / "architecture" / "analysis_curriculum_assessments.csv"
        with path.open(encoding="utf-8-sig", newline="") as stream:
            assessments = {row["generator_version"]: row for row in csv.DictReader(stream)}
        for version in (
            "elementary-domain-arcsin-affine-v1",
            "elementary-domain-arccos-square-v1",
        ):
            row = assessments[version]
            expected = (
                "partial_review"
                if version == "elementary-domain-arcsin-affine-v1"
                else "solution_gap"
            )
            self.assertEqual(row["finding_kind"], expected)
            self.assertIn("unverified", row["remaining"].lower())
            self.assertIn("preparation", row["target_relation"].lower())
            self.assertIn("AM1/22", row["scope_basis"])
        square = assessments["elementary-domain-arcsin-square-v1"]
        self.assertEqual(square["finding_kind"], "solution_gap")
        self.assertIn("01.02/L3", square["target_relation"])
        self.assertIn("overlap", square["remaining"].lower())
        self.assertIn("AM1/exam/first/D/1", square["source_items"])

    def test_single_restriction_domains_are_distinct_from_total_arccot_preparation(self):
        path = ROOT / "docs" / "architecture" / "analysis_curriculum_assessments.csv"
        with path.open(encoding="utf-8-sig", newline="") as stream:
            assessments = {row["generator_version"]: row for row in csv.DictReader(stream)}
        for version in (
            "elementary-domain-rational-v1",
            "elementary-domain-quartic-root-v1",
            "elementary-domain-arctan-rational-v1",
        ):
            self.assertIn("01.02/L1", assessments[version]["target_relation"])
            self.assertEqual(assessments[version]["finding_kind"], "partial_review")
        total = assessments["elementary-domain-arccot-affine-v1"]
        self.assertIn("preparation", total["target_relation"].lower())
        self.assertEqual(total["source_items"], "AM1/22/d")
        crosswalk = ROOT / "docs" / "architecture" / "analysis_curriculum_target_coverage.csv"
        with crosswalk.open(encoding="utf-8-sig", newline="") as stream:
            level_one = next(
                row
                for row in csv.DictReader(stream)
                if row["type_id"] == "01.02" and row["target_level"] == "1"
            )
        self.assertIn("elementary-domain-arctan-rational-v1", level_one["candidate_versions"])
        self.assertNotIn("elementary-domain-arccot-affine-v1", level_one["candidate_versions"])

    def test_current_real_set_contract_cannot_express_symbolic_parameter_endpoints(self):
        backend = str(ROOT / "backend")
        sys.path.insert(0, backend)
        try:
            import sympy as sp

            from app.engine.answers.computational import RealSetAnswer
            from app.math_input.contracts import InputContract
        finally:
            sys.path.remove(backend)
        with self.assertRaises(ValueError):
            InputContract("real_set", symbols=(("a", "real"),))
        with self.assertRaises(ValueError):
            RealSetAnswer(sp.Interval(sp.Symbol("a", real=True), sp.oo))

    def test_range_candidates_keep_inverse_tuple_distinct_from_standalone_range(self):
        path = ROOT / "docs" / "architecture" / "analysis_curriculum_assessments.csv"
        with path.open(encoding="utf-8-sig", newline="") as stream:
            assessments = {row["generator_version"]: row for row in csv.DictReader(stream)}
        for version, level in (
            ("elementary-inverse-quadratic-branch-v1", "01.03/L1"),
            ("elementary-inverse-semicircle-branch-v1", "01.03/L2"),
        ):
            self.assertEqual(assessments[version]["finding_kind"], "answer_contract_gap")
            self.assertIn(level, assessments[version]["target_relation"])
            self.assertIn("inverse domain", assessments[version]["finding"].lower())
        crosswalk = ROOT / "docs" / "architecture" / "analysis_curriculum_target_coverage.csv"
        with crosswalk.open(encoding="utf-8-sig", newline="") as stream:
            rows = {
                row["target_level"]: row
                for row in csv.DictReader(stream)
                if row["type_id"] == "01.03"
            }
        for level in ("1", "2"):
            self.assertEqual(rows[level]["coverage_status"], "candidate")
            self.assertEqual(rows[level]["readiness"], "unassessed")
            self.assertIn(f"analysis-function-range-{level}-v2", rows[level]["candidate_versions"])
        self.assertEqual(rows["3"]["readiness"], "unassessed")

    def test_piecewise_range_preserves_an_endpoint_attained_in_another_place(self):
        backend = str(ROOT / "backend")
        sys.path.insert(0, backend)
        try:
            import sympy as sp

            from app.engine.answers.computational import RealSetAnswer
            from app.math_input import parse_answer_input
        finally:
            sys.path.remove(backend)
        x = sp.Symbol("x", real=True)
        right_branch = (x - 1) ** 2 + 3
        right_domain = sp.Interval.Lopen(0, 2)
        self.assertTrue(right_domain.contains(2))
        self.assertEqual(right_branch.subs(x, 2), 4)
        self.assertEqual(right_branch.subs(x, 1), 3)
        answer = RealSetAnswer(sp.Union(sp.Interval.Ropen(0, 2), sp.Interval(3, 4)))
        for text, expected in (
            ("[0,2) U [3,4]", "correct"),
            ("[3,4] U [0,2)", "correct"),
            ("[0,2] U [3,4]", "incorrect"),
            ("[0,2) U [3,4)", "incorrect"),
        ):
            with self.subTest(text=text):
                parsed = parse_answer_input(text, answer.kind, contract=answer.contract)
                self.assertEqual(answer.check(parsed), expected)

    def test_composition_assessments_keep_domains_and_legacy_provenance_distinct(self):
        path = ROOT / "docs" / "architecture" / "analysis_curriculum_assessments.csv"
        with path.open(encoding="utf-8-sig", newline="") as stream:
            assessments = {row["generator_version"]: row for row in csv.DictReader(stream)}
        legacy = assessments["analysis1-composition-v1"]
        self.assertEqual(legacy["source_items"], "")
        self.assertIn("candidate", legacy["scope_basis"].lower())
        affine = assessments["elementary-composition-affine-v1"]
        reciprocal = assessments["elementary-composition-reciprocal-square-v1"]
        self.assertIn("01.04/L1", affine["target_relation"])
        self.assertIn("01.04/L2", reciprocal["target_relation"])
        self.assertEqual(affine["finding_kind"], "solution_gap")
        self.assertEqual(reciprocal["finding_kind"], "solution_gap")
        self.assertIn("zero", reciprocal["finding"].lower())
        root_power = assessments["elementary-composition-root-power-v1"]
        abs_root = assessments["elementary-composition-abs-root-v1"]
        self.assertIn("01.04/L2", root_power["target_relation"])
        self.assertIn("01.04/L3", abs_root["target_relation"])
        self.assertEqual(root_power["finding_kind"], "solution_gap")
        self.assertEqual(abs_root["finding_kind"], "solution_gap")
        self.assertIn("two", abs_root["finding"].lower())
        crosswalk = ROOT / "docs" / "architecture" / "analysis_curriculum_target_coverage.csv"
        with crosswalk.open(encoding="utf-8-sig", newline="") as stream:
            levels = {
                row["target_level"]: row
                for row in csv.DictReader(stream)
                if row["type_id"] == "01.04"
            }
        first = levels["1"]
        self.assertIn("elementary-composition-affine-v1", first["candidate_versions"])
        self.assertEqual(levels["3"]["coverage_status"], "candidate")
        self.assertEqual(levels["3"]["readiness"], "unassessed")
        self.assertIn("elementary-composition-three-function-v1", levels["3"]["candidate_versions"])
        self.assertIn("outside ordinary topic pools", levels["3"]["specific_gap"])

    def test_inverse_assessments_distinguish_affine_and_branch_objectives(self):
        path = ROOT / "docs" / "architecture" / "analysis_curriculum_assessments.csv"
        with path.open(encoding="utf-8-sig", newline="") as stream:
            assessments = {row["generator_version"]: row for row in csv.DictReader(stream)}
        legacy = assessments["analysis1-inverse-v1"]
        self.assertEqual(legacy["source_items"], "")
        self.assertIn("candidate", legacy["scope_basis"].lower())
        fourth = assessments["elementary-inverse-negative-fourth-v1"]
        mobius = assessments["elementary-inverse-mobius-v1"]
        exponential = assessments["elementary-inverse-exponential-v1"]
        logarithm = assessments["elementary-inverse-logarithm-v1"]
        self.assertIn("01.05/L2", fourth["target_relation"])
        self.assertIn("01.05/L3", mobius["target_relation"])
        self.assertEqual(fourth["finding_kind"], "solution_gap")
        self.assertEqual(mobius["finding_kind"], "solution_gap")
        self.assertEqual(exponential["finding_kind"], "solution_gap")
        self.assertEqual(logarithm["finding_kind"], "solution_gap")
        self.assertIn("01.05/L3", exponential["target_relation"])
        self.assertIn("01.05/L3", logarithm["target_relation"])
        crosswalk = ROOT / "docs" / "architecture" / "analysis_curriculum_target_coverage.csv"
        with crosswalk.open(encoding="utf-8-sig", newline="") as stream:
            levels = {
                row["target_level"]: row
                for row in csv.DictReader(stream)
                if row["type_id"] == "01.05"
            }
        self.assertIn("elementary-inverse-negative-fourth-v1", levels["2"]["candidate_versions"])
        self.assertIn("elementary-inverse-mobius-v1", levels["3"]["candidate_versions"])
        self.assertIn("elementary-inverse-exponential-v1", levels["3"]["candidate_versions"])
        self.assertIn("elementary-inverse-logarithm-v1", levels["3"]["candidate_versions"])

    def test_equation_candidates_retain_their_existing_algebra_topic(self):
        backend = str(ROOT / "backend")
        sys.path.insert(0, backend)
        try:
            from app.engine.topics.catalogue import topics
        finally:
            sys.path.remove(backend)
        topic = topics()["polynomial-roots"]
        self.assertEqual(topic.area, "algebra")
        self.assertTrue(topic.served)
        expected = {
            "1": ("elementary-equation-repeated-polynomial-v1", 1),
            "2": ("elementary-equation-biquadratic-v1", 2),
            "3": ("elementary-equation-rational-cancel-v1", 4),
        }
        crosswalk = ROOT / "docs" / "architecture" / "analysis_curriculum_target_coverage.csv"
        with crosswalk.open(encoding="utf-8-sig", newline="") as stream:
            levels = {
                row["target_level"]: row
                for row in csv.DictReader(stream)
                if row["type_id"] == "01.06"
            }
        for level, (version, legacy_level) in expected.items():
            self.assertTrue(any(c.generator == version for c in topic.levels[legacy_level]))
            self.assertIn(version, levels[level]["candidate_versions"].split(";"))
            self.assertIn("algebra", levels[level]["specific_gap"].lower())
            self.assertFalse(any(row["generator_version"] == version for row in self.rows))

    def test_exponential_equations_record_solution_steps_and_correct_source_items(self):
        path = ROOT / "docs" / "architecture" / "analysis_curriculum_assessments.csv"
        with path.open(encoding="utf-8-sig", newline="") as stream:
            assessments = {row["generator_version"]: row for row in csv.DictReader(stream)}
        for version, target, item in (
            ("elementary-exponential-linear-v1", "01.06/L1", "AM1/14/a"),
            ("elementary-exponential-substitution-v1", "01.06/L2", "AM1/14/b"),
        ):
            self.assertEqual(assessments[version]["finding_kind"], "solution_gap")
            self.assertIn(target, assessments[version]["target_relation"])
            self.assertEqual(assessments[version]["source_items"], item)
        self.assertIn(
            "positive", assessments["elementary-exponential-substitution-v1"]["finding"].lower()
        )

    def test_periodic_equation_assessment_keeps_canonical_contract_explicit(self):
        path = ROOT / "docs" / "architecture" / "analysis_curriculum_assessments.csv"
        with path.open(encoding="utf-8-sig", newline="") as stream:
            assessments = {row["generator_version"]: row for row in csv.DictReader(stream)}
        row = assessments["elementary-trig-equation-cos-mixed-v1"]
        self.assertEqual(row["finding_kind"], "solution_gap")
        self.assertIn("01.06/L3", row["target_relation"])
        self.assertEqual(row["source_items"], "AM1/23/b")
        self.assertIn("canonical", row["remaining"].lower())

    def test_inequality_candidates_preserve_algebra_access_and_case_distinction(self):
        backend = str(ROOT / "backend")
        sys.path.insert(0, backend)
        try:
            from app.engine.topics.catalogue import topics
        finally:
            sys.path.remove(backend)
        topic = topics()["real-inequalities"]
        self.assertEqual(topic.area, "algebra")
        self.assertTrue(topic.served)
        crosswalk = ROOT / "docs" / "architecture" / "analysis_curriculum_target_coverage.csv"
        with crosswalk.open(encoding="utf-8-sig", newline="") as stream:
            levels = {
                row["target_level"]: row
                for row in csv.DictReader(stream)
                if row["type_id"] == "01.07"
            }
        for level, version in (
            ("2", "elementary-inequality-rational-sign-v1"),
            ("3", "elementary-inequality-squared-factors-v1"),
        ):
            self.assertTrue(any(c.generator == version for c in topic.levels[3]))
            self.assertIn(version, levels[level]["candidate_versions"].split(";"))
            self.assertIn("algebra", levels[level]["specific_gap"].lower())
            self.assertFalse(any(row["generator_version"] == version for row in self.rows))

    def test_log_inequalities_record_base_direction_and_zero_slope(self):
        path = ROOT / "docs" / "architecture" / "analysis_curriculum_assessments.csv"
        with path.open(encoding="utf-8-sig", newline="") as stream:
            assessments = {row["generator_version"]: row for row in csv.DictReader(stream)}
        direct = assessments["elementary-log-inequality-linear-v1"]
        difference = assessments["elementary-log-inequality-difference-v1"]
        self.assertEqual(direct["finding_kind"], "solution_gap")
        self.assertEqual(difference["finding_kind"], "solution_gap")
        self.assertEqual(direct["source_items"], "AM1/16/d")
        self.assertEqual(difference["source_items"], "AM1/16/e")
        self.assertIn("base", direct["finding"].lower())
        self.assertIn("zero", difference["finding"].lower())

    def test_periodic_inequality_assessment_records_wrapped_canonical_cells(self):
        path = ROOT / "docs" / "architecture" / "analysis_curriculum_assessments.csv"
        with path.open(encoding="utf-8-sig", newline="") as stream:
            assessments = {row["generator_version"]: row for row in csv.DictReader(stream)}
        row = assessments["elementary-trig-inequality-sine-cosine-v1"]
        self.assertEqual(row["finding_kind"], "solution_gap")
        self.assertIn("01.07/L3", row["target_relation"])
        self.assertEqual(row["source_items"], "AM1/23/e")
        self.assertIn("canonical", row["finding"].lower())
        self.assertIn("wrapped", row["remaining"].lower())

    def test_graph_self_review_retention_and_solution_gaps_are_both_recorded(self):
        path = ROOT / "docs" / "architecture" / "analysis_curriculum_assessments.csv"
        with path.open(encoding="utf-8-sig", newline="") as stream:
            assessments = {row["assessment_id"]: row for row in csv.DictReader(stream)}
        for retained, gap, version in (
            ("F17", "F124", "analysis1-review-absolute-output-v1"),
            ("F18", "F125", "analysis1-review-absolute-input-v1"),
        ):
            self.assertEqual(assessments[retained]["finding_kind"], "retain_self_review")
            self.assertEqual(assessments[gap]["finding_kind"], "solution_gap")
            self.assertEqual(assessments[gap]["generator_version"], version)
            choice = next(row for row in self.rows if row["generator_version"] == version)
            self.assertIn(retained, choice["assessment_refs"].split(";"))
            self.assertIn(gap, choice["assessment_refs"].split(";"))
            self.assertEqual(choice["readiness"], "unassessed")

    def test_parity_assessments_identify_variants_and_domain_gap(self):
        path = ROOT / "docs" / "architecture" / "analysis_curriculum_assessments.csv"
        with path.open(encoding="utf-8-sig", newline="") as stream:
            assessments = {row["assessment_id"]: row for row in csv.DictReader(stream)}
        self.assertEqual(assessments["F126"]["generator_version"], "analysis1-parity-v1")
        for index in range(6):
            identifier = f"F{127 + index}"
            row = assessments[identifier]
            self.assertEqual(row["generator_version"], "elementary-parity-v1")
            self.assertIn(f"v={index}", row["variant_rule"])
            self.assertEqual(row["source_items"], "")
            self.assertEqual(
                row["finding_kind"], "solution_gap" if index >= 4 else "partial_review"
            )
        self.assertIn("domain", assessments["F132"]["finding"].lower())
        for version, refs in (
            ("analysis1-parity-v1", {"F126"}),
            ("elementary-parity-v1", {f"F{n}" for n in range(127, 133)}),
        ):
            choice = next(row for row in self.rows if row["generator_version"] == version)
            self.assertTrue(refs.issubset(set(choice["assessment_refs"].split(";"))))
            self.assertEqual(choice["readiness"], "unassessed")
        crosswalk = ROOT / "docs" / "architecture" / "analysis_curriculum_target_coverage.csv"
        with crosswalk.open(encoding="utf-8-sig", newline="") as stream:
            level_three = next(
                row
                for row in csv.DictReader(stream)
                if row["type_id"] == "01.09" and row["target_level"] == "3"
            )
        self.assertEqual(level_three["coverage_status"], "contract_gap")

    def test_triple_assessments_identify_each_internal_variant(self):
        path = ROOT / "docs" / "architecture" / "analysis_curriculum_assessments.csv"
        with path.open(encoding="utf-8-sig", newline="") as stream:
            assessments = list(csv.DictReader(stream))
        triples = [row for row in assessments if row["generator_version"] == "practice-triple-v1"]
        self.assertEqual(len(triples), 15)
        self.assertEqual(len({row["variant_rule"] for row in triples}), 15)
        level_three = [row for row in triples if row["legacy_difficulty"] == "3"]
        self.assertEqual(
            {row["variant_rule"] for row in level_three},
            {
                "template=simplex;variant=0",
                "template=simplex;variant=1",
                "template=cylinder;variant=0",
                "template=cylinder;variant=1",
            },
        )
        backend = str(ROOT / "backend")
        sys.path.insert(0, backend)
        try:
            from app.engine.blocks.multiple.triple import TEMPLATES
        finally:
            sys.path.remove(backend)
        expected = {
            (str(template.difficulty), f"template={name};variant={index}")
            for name, template in TEMPLATES.items()
            for index in range(len(template.variants))
        }
        self.assertEqual(
            {(row["legacy_difficulty"], row["variant_rule"]) for row in triples}, expected
        )

    def test_sequence_definition_findings_do_not_imply_proof_checking(self):
        choices = {
            row["generator_version"]: row
            for row in self.rows
            if row["generator_version"]
            in {
                "analysis1-limits-definition-reciprocal-v1",
                "analysis1-limits-definition-root-v1",
                "analysis1-limits-definition-growth-v1",
                "analysis1-limits-definition-exponential-v1",
            }
        }
        self.assertEqual(len(choices), 4)
        for version, identifier in (
            ("analysis1-limits-definition-reciprocal-v1", "F43"),
            ("analysis1-limits-definition-root-v1", "F44"),
            ("analysis1-limits-definition-growth-v1", "F45"),
            ("analysis1-limits-definition-exponential-v1", "F46"),
        ):
            self.assertIn(identifier, choices[version]["assessment_refs"].split(";"))
            self.assertEqual(choices[version]["answer_kind"], "limit_result")
            self.assertEqual(choices[version]["readiness"], "unassessed")
