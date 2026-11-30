"""ADR-003/005 symbolic checks, called only inside the limited math worker.

These helpers mirror the existing checker while taking explicit trusted answer
data rather than importing legacy generator types.
"""

from collections.abc import Mapping
from fractions import Fraction
from functools import lru_cache
from typing import Any, Literal

import sympy as sp
from sympy.calculus.util import function_range
from sympy.solvers.inequalities import solve_univariate_inequality
from sympy.solvers.solveset import solveset

from app.engine.blocks.rational_proof import certifies_rational_primitive
from app.engine.models import Outcome
from app.math_input import MathNode, VariableDomain, build_expression

Verdict = Literal["yes", "no", "unknown"]
X = sp.Symbol("x", real=True)
_T = sp.Symbol("t", positive=True)
_REAL_SAMPLES = (-2.75, -1.3, -0.45, 0.35, 1.15, 2.6)
_POSITIVE_SAMPLES = (0.35, 1.15, 2.6, 4.2)
_PRECISION = 50
_TOLERANCE = sp.Float("1e-12", _PRECISION)

# The domain checks ask for the continuity domain of every operand of an answer,
# so the same log, root and pole conditions recur in each enclosing expression.
# SymPy 1.14 (pinned) builds continuous_domain from independent per-atom sets;
# the functions below repeat that construction step by step, solving each atom
# condition once. Results are deterministic, so caching them changes no verdict.
# SymPy solves each condition over R and then intersects with the domain; on a
# stated interval this solves it within the interval instead. The set is the
# same, but periodic conditions (log(cos x - sin x)) no longer need a solution
# over all of R, which alone can exceed the worker's CPU limit.
_IMPLEMENTED = frozenset(
    (sp.Pow, sp.exp, sp.log, sp.Abs, sp.frac)
    + (sp.sin, sp.cos, sp.tan, sp.cot, sp.sec, sp.csc)
    + (sp.asin, sp.acos, sp.atan, sp.acot, sp.asec, sp.acsc)
    + (sp.sinh, sp.cosh, sp.tanh, sp.coth, sp.sech, sp.csch)
    + (sp.asinh, sp.acosh, sp.atanh, sp.acoth, sp.asech, sp.acsch)
)
_U = sp.Symbol("x")
_CONSTRAINTS = {
    sp.log: (_U > 0,),
    sp.asin: (_U >= -1, _U <= 1),
    sp.acos: (_U >= -1, _U <= 1),
    sp.acosh: (_U >= 1,),
    sp.atanh: (_U > -1, _U < 1),
    sp.asech: (_U > 0, _U <= 1),
}
_CONSTRAINTS_UNION = {
    sp.asec: (_U <= -1, _U >= 1),
    sp.acsc: (_U <= -1, _U >= 1),
    sp.acoth: (_U < -1, _U > 1),
}
_CACHE_SIZE = 1024


_SOLVED: dict[Any, Any] = {}


def _shape(expression: Any) -> Any:
    """A key equal for unevaluated and evaluated operand orders, without evaluating."""
    if not expression.args:
        return expression
    args = expression.args
    if isinstance(expression, (sp.Add, sp.Mul)):
        args = sorted(args, key=sp.default_sort_key)
    return (expression.func, *(_shape(arg) for arg in args))


def _inequality_set(relational: Any, symbol: Any, within: Any) -> Any:
    key = (_shape(relational), symbol, within)
    if key not in _SOLVED:
        if len(_SOLVED) >= _CACHE_SIZE:
            _SOLVED.clear()
        if within == sp.S.Reals:
            solved = solve_univariate_inequality(relational, symbol).as_set()
        else:
            solved = solve_univariate_inequality(
                relational, symbol, relational=False, domain=within
            )
        _SOLVED[key] = solved
    return _SOLVED[key]


@lru_cache(maxsize=_CACHE_SIZE)
def _zeros(expression: Any, symbol: Any, domain: Any) -> Any:
    return solveset(expression, symbol, domain)


def _singularities(expression: Any, symbol: Any, domain: Any) -> Any:
    """sympy.calculus.singularities.singularities with cached zero sets."""
    sings = sp.S.EmptySet
    e = expression.rewrite([sp.sec, sp.csc, sp.cot, sp.tan], sp.cos)
    e = e.rewrite([sp.sech, sp.csch, sp.coth, sp.tanh], sp.cosh)
    for i in e.atoms(sp.Pow):
        if i.exp.is_infinite:
            raise NotImplementedError("Unsupported singularities")
        if i.exp.is_negative:
            sings += _zeros(i.base, symbol, domain)
    for i in expression.atoms(sp.log, sp.asech, sp.acsch):
        sings += _zeros(i.args[0], symbol, domain)
    for i in expression.atoms(sp.atanh, sp.acoth):
        sings += _zeros(i.args[0] - 1, symbol, domain)
        sings += _zeros(i.args[0] + 1, symbol, domain)
    return sings


def continuous_domain(f: Any, symbol: Any, domain: Any) -> Any:
    """sympy.calculus.util.continuous_domain (SymPy 1.14), reusing per-atom sets."""
    if isinstance(domain, sp.Union) and all(isinstance(p, sp.Interval) for p in domain.args):
        # Pointwise set operations distribute over the union's intervals.
        return sp.Union(*(_continuity(f, symbol, part) for part in domain.args))
    return _continuity(f, symbol, domain)


@lru_cache(maxsize=_CACHE_SIZE)
def _continuity(f: Any, symbol: Any, domain: Any) -> Any:
    within = domain if isinstance(domain, sp.Interval) else sp.S.Reals
    if not domain.is_subset(sp.S.Reals):
        raise NotImplementedError("Domain must be a subset of the reals")
    if any(fct.func not in _IMPLEMENTED for fct in f.atoms(sp.Function) if fct.has(symbol)):
        raise NotImplementedError("Unable to determine the domain of the given function")
    cont_domain = domain
    for atom in f.atoms(sp.Pow):
        den = atom.exp.as_numer_denom()[1]
        if not (atom.exp.is_rational and den.is_odd):
            constraint = _inequality_set(atom.base >= 0, symbol, within)
            cont_domain = sp.Intersection(constraint, cont_domain)
    for atom in f.atoms(sp.Function):
        if atom.func in _CONSTRAINTS:
            for c in _CONSTRAINTS[atom.func]:
                constraint = _inequality_set(c.subs(_U, atom.args[0]), symbol, within)
                cont_domain = sp.Intersection(constraint, cont_domain)
        elif atom.func in _CONSTRAINTS_UNION:
            constraint = sp.S.EmptySet
            for c in _CONSTRAINTS_UNION[atom.func]:
                constraint += _inequality_set(c.subs(_U, atom.args[0]), symbol, within)
            cont_domain = sp.Intersection(constraint, cont_domain)
        elif atom.func == sp.acot:
            cont_domain -= _zeros(atom.args[0], symbol, sp.S.Reals)
        elif atom.func == sp.frac:
            values = sp.Intersection(function_range(atom.args[0], symbol, domain), sp.S.Integers)
            if values.is_finite_set:
                discont = sp.S.EmptySet
                for n in values:
                    discont += _zeros(atom.args[0] - n, symbol, sp.S.Reals)
            else:
                discont = sp.ConditionSet(symbol, sp.S.Integers.contains(atom.args[0]), cont_domain)
            cont_domain -= discont
    return cont_domain - _singularities(f, symbol, domain)


def trusted_expression(value: Any) -> Any:
    """Convert trusted integer and fraction constants without parsing text."""
    if type(value) is int:
        return sp.Integer(value)
    if isinstance(value, Fraction):
        return sp.Rational(value.numerator, value.denominator)
    return value


def variable_symbol(name: str, domain: VariableDomain) -> Any:
    if domain == "imaginary":
        raise ValueError("The imaginary unit is a constant, not a variable")
    return sp.Symbol(name, positive=True) if domain == "positive" else sp.Symbol(name, real=True)


def components(domain: Any) -> tuple[tuple[Any, Any, tuple[float, ...]], ...]:
    if domain == sp.S.Reals:
        return ((X, X, _REAL_SAMPLES),)
    parts = domain.args if isinstance(domain, sp.Union) else (domain,)
    result = []
    for part in parts:
        if not isinstance(part, sp.Interval) or not (part.left_open and part.right_open):
            raise ValueError("Unsupported problem domain")
        if part.start == -sp.oo:
            replacement = part.end - _T
        elif part.end == sp.oo:
            replacement = part.start + _T
        else:
            replacement = part.start + (part.end - part.start) * _T / (1 + _T)
        result.append((replacement, _T, _POSITIVE_SAMPLES))
    return tuple(result)


def _value(expression: Any, variable: Any, point: float) -> Any:
    return expression.evalf(_PRECISION, subs={variable: sp.Rational(str(point))})


def differs(expression: Any, variable: Any, samples: tuple[float, ...]) -> bool:
    for point in samples:
        value = _value(expression, variable, point)
        if value.has(sp.nan, sp.zoo, sp.oo, -sp.oo) or not value.is_number:
            return True
        if abs(value) > _TOLERANCE:
            return True
    return False


def _finite_difference_at_a_sample(
    expression: Any, variable: Any, samples: tuple[float, ...]
) -> bool:
    """A finite nonzero value at a sample certifies a difference; nothing else counts.

    Unlike differs, an undefined value proves nothing here: a removable hole at a
    sample must still reach the exact simplification.
    """
    for point in samples:
        value = _value(expression, variable, point)
        if value.is_number and value.is_finite and abs(value) > _TOLERANCE:
            return True
    return False


def _not_real(expression: Any, variable: Any, samples: tuple[float, ...]) -> bool:
    for point in samples:
        value = _value(expression, variable, point)
        if value.has(sp.nan, sp.zoo, sp.oo, -sp.oo) or abs(sp.im(value)) > _TOLERANCE:
            return True
    return False


def _defined_throughout(expression: Any, domain: Any) -> bool:
    try:
        # On a bounded interval SymPy can resolve periodic poles to individual points.
        gap = domain - continuous_domain(expression, X, domain)
    except (NotImplementedError, ValueError, TypeError):
        return False
    return bool(gap == sp.S.EmptySet)


def _exactly_zero(expression: Any) -> bool:
    """Exact identity: one rational normal form first, full simplification otherwise."""
    try:
        if sp.cancel(sp.together(expression)) == 0:
            return True
    except sp.PolynomialError:
        pass
    return bool(sp.simplify(expression) == 0)


def is_primitive(candidate: Any, integrand: Any, domain: Any) -> Verdict:
    if certifies_rational_primitive(candidate, integrand, X, domain):
        return "yes"
    undecided = False
    defined: bool | None = None
    for replacement, variable, samples in components(domain):
        expression = candidate.subs(X, replacement)
        difference = sp.diff(expression, variable) / sp.diff(replacement, variable)
        difference -= integrand.subs(X, replacement)
        # Reject cheaply before simplifying; equality still needs the exact proof.
        if _finite_difference_at_a_sample(difference, variable, samples):
            return "no"
        if not _exactly_zero(difference):
            if differs(difference, variable, samples):
                return "no"
            undecided = True
        realness = expression.is_real
        if realness is False:
            return "no"
        if realness is None and defined is None:
            defined = _defined_throughout(candidate, domain)
        if realness is None and not defined:
            if _not_real(expression, variable, samples):
                return "no"
            undecided = True
    return "unknown" if undecided else "yes"


def same_number_everywhere(offset: Any, domain: Any) -> Verdict:
    """Compare component constants after the caller has proved equal derivatives.

    Every interval map sends positive t=1 to a safe exact interior point. Evaluate
    that point before simplification: simplifying entire logarithmic differences
    first is expensive and supplies no additional proof of constancy.
    """
    values = []
    for replacement, variable, _samples in components(domain):
        point = replacement.subs(_T, sp.Integer(1)) if variable == _T else replacement
        value = sp.simplify(offset.subs(X, point))
        if not value.is_number:
            return "unknown"
        values.append(value)
    return "yes" if all(sp.simplify(v - values[0]) == 0 for v in values[1:]) else "no"


def _defined_on(value: Any, domain: Any) -> bool:
    """A proof that value is continuous on all of domain; False also means undecided.

    Proven continuity on a nonempty domain passes every check below, so only
    the other answers need the solution over R that classifies their failure.
    """
    try:
        if domain.is_empty is not False:
            return False
        return bool(domain - continuous_domain(value, X, domain) == sp.S.EmptySet)
    except (NotImplementedError, ValueError, TypeError):
        return False


def check_domain(tree: MathNode, domain: Any) -> Outcome | None:
    """Check unevaluated subexpressions so cancellation cannot erase a hole."""
    all_reals = domain == sp.S.Reals
    stack = [tree]
    while stack:
        item = stack.pop()
        value = build_expression(item)
        if value.has(sp.zoo, sp.oo, -sp.oo, sp.nan):
            return "invalid"
        # Sums and products introduce no holes beyond those of their operands;
        # inspect those operands individually instead of solving their domains twice.
        if item.kind in {"number", "symbol", "unary"} or (
            item.kind == "binary" and item.value in {"+", "-", "*"}
        ):
            stack.extend(item.children)
            continue
        try:
            if all_reals or not _defined_on(value, domain):
                defined = continuous_domain(value, X, sp.S.Reals)
                if defined == sp.S.EmptySet or (all_reals and defined != sp.S.Reals):
                    return "invalid"
                if not all_reals:
                    gap = domain - defined
                    if gap != sp.S.EmptySet and not isinstance(gap, sp.Complement):
                        return "incorrect"
            for constant in value.free_symbols - {X}:
                if continuous_domain(value, constant, sp.S.Reals) != sp.S.Reals:
                    return "invalid"
        except (NotImplementedError, ValueError, TypeError):
            if all_reals:
                return "inconclusive"
        stack.extend(item.children)
    return None


def evaluated_tree(tree: MathNode) -> Any | None:
    """Return None if any subexpression is undefined before cancellation."""
    stack = [tree]
    while stack:
        item = stack.pop()
        if build_expression(item, evaluate=True).has(sp.zoo, sp.oo, -sp.oo, sp.nan):
            return None
        stack.extend(item.children)
    return build_expression(tree, evaluate=True)


def classify_expression(
    answer: Any, expected: Any, variables: Mapping[str, VariableDomain]
) -> Outcome:
    names = {name: variable_symbol(name, domain) for name, domain in variables.items()}
    if any(symbol.name not in names for symbol in answer.free_symbols):
        return "invalid"
    answer = answer.xreplace({sp.Symbol(name, real=True): symbol for name, symbol in names.items()})
    difference = answer - expected
    if sp.simplify(difference) == 0:
        return "correct"
    samples = [
        _POSITIVE_SAMPLES if domain == "positive" else _REAL_SAMPLES
        for domain in variables.values()
    ]
    for index in range(len(_REAL_SAMPLES)):
        point = {
            symbol: sp.Rational(str(values[(index + 2 * offset) % len(values)]))
            for offset, (symbol, values) in enumerate(zip(names.values(), samples, strict=True))
        }
        value = difference.evalf(_PRECISION, subs=point)
        if value.has(sp.nan, sp.zoo, sp.oo, -sp.oo) or not value.is_number:
            return "incorrect"
        if abs(value) > _TOLERANCE:
            return "incorrect"
    return "inconclusive"
