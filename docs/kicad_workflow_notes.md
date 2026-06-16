# KiCad Workflow Notes

## Typical Workflow

1. Create project.
2. Add symbols in schematic editor.
3. Connect nets and power symbols.
4. Annotate schematic.
5. Run ERC.
6. Assign footprints.
7. Import/update PCB from schematic.
8. Place components.
9. Route traces.
10. Add ground fills and zones.
11. Run DRC.
12. Generate Gerbers, drill files, BOM, and placement files.

## ERC Examples

- Unconnected input pin.
- Power input pin not driven.
- Conflicting output pins.
- Missing no-connect marker.
- Floating net.

## DRC Examples

- Trace too close to another trace.
- Trace width below design rule.
- Via too small.
- Unconnected routed net.
- Silkscreen overlapping pads.

## AI Evaluation Focus

A strong AI answer should distinguish schematic-level checks from board-level manufacturing checks. It should also warn that passing ERC/DRC does not guarantee a good electrical design.
