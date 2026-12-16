SWYNEX VLSI DESIGN INTERNSHIP
TASK 01 - SPECIFY LOGIC
Project: Simulated Digital Controller

1. OBJECTIVE
Specify the controller logic using the supplied fictional practice dataset.
This submission contains the logic equation, truth table, clock/reset
assumptions, and validation records.

2. INPUT DATA
Original inputs:
- practice-data.csv
- data-dictionary.csv
- validation-template.csv

The supplied practice dataset contains 16 records and these fields:
case_id, reset, enable, input_a, input_b, expected_output.

The original input files are preserved separately. The truth table and
validation results are working outputs.

3. LOGIC SPECIFICATION
The supplied records are consistent with the following Boolean equation:

    output = NOT reset AND enable AND input_a AND input_b

Therefore:
- If reset=1, output=0.
- If reset=0 and enable=0, output=0.
- If reset=0 and either input_a or input_b is 0, output=0.
- Output=1 only when reset=0, enable=1, input_a=1, and input_b=1.

4. CLOCK AND RESET ASSUMPTIONS
- The supplied input fields do not include a clock.
- This task is treated as combinational logic.
- No clock edge, clock period, flip-flop, or sequential behavior is assumed.
- Reset is interpreted as active-high.
- Reset=1 forces output=0, regardless of the other inputs.
These are explicit assumptions for this fictional practice task.

5. FILES
- output/truth_table.csv: supplied 16 records with specified_output and
  comparison against expected_output.
- validation/validation-results.csv: three validation cases.
- evidence/: place actual screenshots or logs here after running the checks.
- input/: preserve the original supplied CSV files here.

6. VALIDATION
Three checks are documented:
- Normal case: reset=0, enable=1, input_a=1, input_b=1; expected output=1.
- Missing input: input_a is missing; the record is flagged invalid rather than
  silently replacing the missing value with 0.
- Constraint violation: input_a=2; the record is flagged invalid because
  logic inputs are assumed to be binary (0 or 1).

The CSV records show the expected and observed outcomes of these validation
checks. These are data-validation checks, not HDL simulation results.
Add actual screenshots or execution logs to evidence/ if requested by the
reviewer. Do not claim hardware simulation has been performed.

7. REPRODUCING THE WORK
1. Keep the original CSV files unchanged in input/.
2. Open practice-data.csv and confirm the six documented fields.
3. Apply output = NOT reset AND enable AND input_a AND input_b to each
   complete binary record.
4. Compare the calculated output with expected_output.
5. Review validation/validation-results.csv for the three documented checks.
6. Store genuine screenshots or logs in evidence/.

8. LIMITATIONS
- The dataset is fictional practice data, not a real client engagement.
- The dataset does not specify a clock or sequential circuit behavior.
- Reset polarity is interpreted as active-high as a documented assumption.
- Missing or non-binary input values are invalid and must not be silently
  coerced to 0 or 1.
- No RTL implementation or HDL simulation is claimed in this Task 1 report.

END OF README
