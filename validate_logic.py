"""
Task 01 validation checks for the fictional digital controller.
Run with: python validate_logic.py
"""

def evaluate(reset, enable, input_a, input_b):
    values = [reset, enable, input_a, input_b]
    if any(value is None for value in values):
        raise ValueError("INVALID: one or more required inputs are missing")
    if any(value not in (0, 1) for value in values):
        raise ValueError("INVALID: all logic inputs must be 0 or 1")
    return (1 - reset) and enable and input_a and input_b

tests = [
    ("T01 normal", (0, 1, 1, 1), 1),
    ("T02 missing input", (0, 1, None, 1), "INVALID"),
    ("T03 constraint violation", (0, 1, 2, 1), "INVALID"),
]

all_passed = True
for name, inputs, expected in tests:
    try:
        observed = evaluate(*inputs)
    except ValueError as error:
        observed = "INVALID"
    passed = observed == expected
    all_passed = all_passed and passed
    print(f"{name}: expected={expected}, observed={observed}, result={'PASS' if passed else 'FAIL'}")

print(f"OVERALL: {'PASS' if all_passed else 'FAIL'}")
