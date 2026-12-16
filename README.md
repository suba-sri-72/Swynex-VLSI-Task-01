# Swynex VLSI Design Internship -- Task 01

## Specify Logic: Simulated Digital Controller

### Project objective

This project documents the logic specification for a fictional,
simulated digital controller using the supplied practice dataset.

The task deliverables are: - Truth table - Clock and reset assumptions -
Validation evidence - A short explanation of decisions and limitations

### Input data

The supplied practice dataset contains 16 records and uses these fields:

  Field               Description
  ------------------- -------------------------------------------
  `case_id`           Practice test-case identifier
  `reset`             Reset input
  `enable`            Enable input
  `input_a`           Data input A
  `input_b`           Data input B
  `expected_output`   Expected output supplied with the dataset

The original input files are retained: - `practice-data.csv` -
`data-dictionary.csv` - `validation-template.csv`

### Logic specification

The supplied 16 records are consistent with:

``` text
output = NOT reset AND enable AND input_a AND input_b
```

Therefore, the output is `1` only when: - `reset = 0` - `enable = 1` -
`input_a = 1` - `input_b = 1`

For all other binary input combinations, the output is `0`.

### Clock and reset assumptions

-   No clock signal or clock period is provided in the task input.
-   The logic is therefore treated as combinational.
-   No clock edge, flip-flop, or sequential behavior is assumed.
-   Reset is interpreted as active-high.
-   When `reset = 1`, the output is forced to `0`, regardless of the
    other inputs.

These are documented assumptions for this simulated practice task.

### Repository contents

  -----------------------------------------------------------------------
  File                                Purpose
  ----------------------------------- -----------------------------------
  `practice-data.csv`                 Original supplied practice input

  `data-dictionary.csv`               Supplied field definitions

  `validation-template.csv`           Supplied validation template

  `truth_table.csv`                   Supplied cases with calculated
                                      output and comparison

  `validation-results.csv`            Three documented validation checks

  `validation_run_log.txt`            Output log from the Python
                                      validation checks

  `validate_logic.py`                 Python script for the documented
                                      checks
  -----------------------------------------------------------------------

### Validation

Three cases are checked:

1.  **Normal input:** `reset=0`, `enable=1`, `input_a=1`, `input_b=1`;
    expected output is `1`.
2.  **Missing input:** a required input (`input_a`) is missing; it is
    flagged as invalid rather than silently replaced with `0`.
3.  **Constraint violation:** `input_a=2`; it is flagged as invalid
    because logic inputs are assumed to be binary (`0` or `1`).

The validation log records the observed results for these checks. These
are Python logic/input-validation checks, **not HDL simulation
results**.

### Reproducing the checks

Run the following command in an environment with Python 3:

``` bash
python validate_logic.py
```

The script prints the expected result, observed result, and pass/fail
status for each check.

### Decisions and limitations

-   The project uses the supplied fictional practice data and clearly
    identified synthetic validation cases.
-   The input data does not specify clock or sequential behavior.
-   Reset polarity is assumed active-high and is documented above.
-   Missing and non-binary input values are rejected; they are not
    silently converted to `0` or `1`.
-   This task covers logic specification and basic Python validation. It
    does not claim RTL implementation or HDL simulation.

------------------------------------------------------------------------

**Swynex VLSI Design Internship -- Curriculum V2 / Task 01**
