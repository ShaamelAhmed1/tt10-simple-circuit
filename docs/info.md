
## How it works

This project implements the combinational Boolean circuit
F = AB + C' using Verilog and the Tiny Tapeout SKY130
ASIC design flow.

The circuit consists of an AND gate, a NOT gate, and
an OR gate.

The three inputs are A, B, and C. The two outputs are:

- x = AB + C'
- y = C'

The AND gate calculates AB, while the NOT gate produces
the complement of C. The OR gate combines these signals
to generate the final output x.

The circuit does not require a clock or reset because
its outputs depend only on the current input values.

## How to test

Apply all eight possible input combinations to A, B,
and C. Compare the resulting outputs x and y with
the expected values in the truth table below.

| A | B | C | x | y |
|---|---|---|---|---|
| 0 | 0 | 0 | 1 | 1 |
| 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 | 0 |
| 1 | 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 |

Functional verification is performed using a Python
cocotb testbench. The generated waveform can be viewed
using the Surfer waveform viewer.

## External hardware

None.

## References

Ihfaz Islam and Harpreet Singh,
Verilog to Digital Chip Introductory Lab Manual,
Lab 2 - Design of a Simple Circuit (F = AB + C').

ISBN-13: 979-8289926722.
