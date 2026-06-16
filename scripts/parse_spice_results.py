"""
Static repository validation helper.

This script does not require Ngspice. It checks that expected circuit
files and AI evaluation assets exist, then performs simple formula checks
for included example circuits.
"""

from pathlib import Path
import math

ROOT = Path(__file__).resolve().parents[1]

required_files = [
    "circuits/rc_low_pass_filter.cir",
    "circuits/voltage_divider.cir",
    "circuits/led_resistor_driver.cir",
    "prompts/pcb_ai_prompt_set.md",
    "prompts/pcb_response_evaluation_rubric.md",
    "evaluations/sample_ai_response_review.md",
    "docs/kicad_workflow_notes.md",
    "docs/librepcb_workflow_notes.md",
    "docs/ngspice_qucs_s_notes.md",
]

missing = [f for f in required_files if not (ROOT / f).exists()]
if missing:
    raise FileNotFoundError(f"Missing required files: {missing}")

r = 1000
c = 100e-9
fc = 1 / (2 * math.pi * r * c)

vin = 5
r1 = 10_000
r2 = 10_000
vout = vin * r2 / (r1 + r2)

print("Repository validation passed.")
print(f"RC low-pass expected cutoff frequency: {fc:.2f} Hz")
print(f"Voltage divider expected Vout: {vout:.2f} V")
print("Use Ngspice locally for full simulation logs.")
