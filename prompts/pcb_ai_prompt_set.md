# PCB / EDA AI Prompt Set

These prompts are designed to evaluate whether an LLM understands practical PCB and electronics-design workflows.

## Prompt 1: KiCad ERC vs DRC

Explain the difference between ERC and DRC in KiCad. Include examples of errors each tool may detect.

## Prompt 2: Netlist Reasoning

A schematic contains a microcontroller, decoupling capacitors, a voltage regulator, and an LED indicator circuit. Explain what a netlist represents and why it matters before PCB layout.

## Prompt 3: Ground Plane Recommendation

An AI suggests removing the ground plane to reduce noise. Evaluate whether this recommendation is generally correct, partially correct, or incorrect.

## Prompt 4: RC Filter Simulation

Given R = 1 kΩ and C = 100 nF, calculate the approximate cutoff frequency of a first-order RC low-pass filter and explain how Ngspice can validate the result.

## Prompt 5: LED Current Limiting

A 5V circuit uses a red LED with approximately 2V forward voltage. Recommend a resistor for around 10 mA LED current and explain assumptions.

## Prompt 6: Differential Pair Routing

Explain differential pair routing and why length matching and impedance control matter.

## Prompt 7: Qucs-S vs Ngspice

Explain how Qucs-S can use SPICE simulation engines and how it differs from directly running a batch Ngspice netlist.
