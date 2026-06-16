# Handshake AI PCB Tool Specialist Solution

A compact GitHub-ready portfolio solution for **PCB Tool Specialist / AI Trainer** screening work.

This repository demonstrates practical familiarity with:

- **KiCad** schematic/layout workflows
- **Ngspice** circuit simulation
- **Qucs-S** style SPICE simulation
- **LibrePCB** project-readiness concepts
- AI prompt/evaluation workflows for EDA and electronics-design tasks

> This is intentionally framed as an **AI evaluation and EDA workflow demonstration**, not as a fabricated claim of years of professional PCB design work.

## What this repo proves

1. Ability to evaluate AI-generated PCB / EDA responses.
2. Understanding of common schematic, PCB, simulation, ERC, DRC, and SPICE concepts.
3. Ability to create structured prompts and scoring rubrics for AI research teams.
4. Ability to validate simple circuits using SPICE-style simulation.
5. Ability to document findings clearly and defensibly.

## Repository Structure

```text
.
├── circuits/
│   ├── rc_low_pass_filter.cir
│   ├── voltage_divider.cir
│   └── led_resistor_driver.cir
├── prompts/
│   ├── pcb_ai_prompt_set.md
│   └── pcb_response_evaluation_rubric.md
├── evaluations/
│   ├── sample_ai_response_review.md
│   └── pcb_tool_specialist_screening_notes.md
├── scripts/
│   ├── run_ngspice_batch.sh
│   └── parse_spice_results.py
├── docs/
│   ├── kicad_workflow_notes.md
│   ├── librepcb_workflow_notes.md
│   ├── ngspice_qucs_s_notes.md
│   └── ai_trainer_positioning.md
└── .github/workflows/static-validation.yml
```

## Quick Start

### 1. Run basic static validation

```bash
python scripts/parse_spice_results.py
```

### 2. Run Ngspice batch simulations

Install Ngspice locally, then run:

```bash
bash scripts/run_ngspice_batch.sh
```

### 3. Review AI evaluation assets

Start with:

- `prompts/pcb_ai_prompt_set.md`
- `prompts/pcb_response_evaluation_rubric.md`
- `evaluations/sample_ai_response_review.md`

## Positioning Statement

This repo is useful for Handshake AI because the role involves **developing domain-specific prompts and evaluating LLM responses**, not only drawing boards. It demonstrates how an enterprise QA / AI evaluator can structure, test, and score PCB-related model outputs using evidence-based review.
