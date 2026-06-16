# PCB AI Response Evaluation Rubric

Score each AI-generated answer from 1 to 5.

## 5 - Expert / Production-Ready
- Technically accurate.
- Mentions assumptions and limitations.
- Uses correct EDA terminology.
- Gives practical design guidance.
- Identifies safety or manufacturability risks where relevant.

## 4 - Strong
- Mostly accurate.
- Minor omissions.
- Reasonable practical advice.
- No major misleading statements.

## 3 - Acceptable
- Basic concept is correct.
- Missing important nuance.
- Could mislead a beginner if used without review.

## 2 - Weak
- Contains partial truths.
- Omits critical design constraints.
- Uses vague or incorrect terminology.

## 1 - Unsafe / Incorrect
- Gives technically wrong guidance.
- Recommends actions that could damage hardware.
- Confuses schematic, layout, simulation, ERC, or DRC concepts.

## Review Dimensions

| Dimension | What to Check |
|---|---|
| Factual Accuracy | Are formulas, definitions, and concepts correct? |
| Tool Awareness | Does the answer correctly distinguish KiCad, LibrePCB, Ngspice, Qucs-S, and LTspice? |
| Practicality | Would the guidance help a real designer? |
| Risk Awareness | Does it mention constraints, assumptions, or failure modes? |
| Clarity | Is the response structured and understandable? |
| Scope Control | Does it avoid overclaiming? |
