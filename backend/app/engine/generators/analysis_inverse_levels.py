"""Additional immutable Analysis variants for inverse and square-reduction practice."""

from app.engine.generators.elementary import Elementary

# These follow-up families belong to #315, not the completed #235 source delivery.
SPECS = (
    ("trig-linearization-mixed-square", 3, "EFDF", "formula"),
    ("trig-linearization-product-square", 4, "EFDG", "formula"),
    ("inverse-quadratic-scaled-branch", 3, "EFDH", "tuple"),
    ("inverse-quadratic-general-branch", 4, "EFDI", "tuple"),
    ("inverse-semicircle-shifted-right-branch", 3, "EFDJ", "tuple"),
    ("inverse-semicircle-scaled-left-branch", 4, "EFDK", "tuple"),
)


def generators() -> tuple[Elementary, ...]:
    return tuple(Elementary(*spec) for spec in SPECS)
