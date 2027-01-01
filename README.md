# LiIon-Protection-3V

[Русская версия](README_RU.md)

**Rev. 1.0 · Experimental · Hardware untested · Licence pending**

A compact, manually started overdischarge disconnect for one Li-ion or Li-Po cell.
A transistor power-hold circuit is intended to disconnect the load and remove power
from its own voltage supervisor after an undervoltage event. It provides EN, switched
VOUT and a connection for a remote START button. No 74HC00 is used.

**This module protects against overdischarge and does not replace a complete BMS or charger.**
Overcharge, overcurrent, short-circuit, reverse-polarity and temperature protection are
not established features. No rated load current or measured OFF current is claimed.

## Files

- [KiCad 10 project](hardware/KiCad/LiIon-Protection-3V.kicad_pro) and [local libraries](hardware/KiCad/README.md)
- [Gerber ZIP for the current 24 mm board](hardware/Gerber/LiIon-Protection-3V_Rev1.0_24x14.5mm_Experimental_Gerber.zip) and [fabrication instructions](hardware/Gerber/README.md)
- [Schematic PDF](docs/Schematic/LiIon-Protection-3V_KiCad.pdf)
- [Draft BOM](hardware/BOM/BOM_Rev1.0_DRAFT.csv), [CAD checks](docs/Testing/KiCad/README.md), [hardware test plan](docs/Testing/TEST_PLAN.md)
- [QR SVG](assets/qrcode/repository.svg) / [PNG](assets/qrcode/repository.png) and [SHA-256 manifest](SHA256SUMS.txt)

Only the current KiCad edition is published here. The project is **Rev. 1.0**;
earlier circuit variants and working/backup files are excluded.

## Specifications and design intent

| Item | Value / status |
| --- | --- |
| Cell | Li-ion / Li-Po 1S |
| Cutoff | 3.0 V nominal, TPS3840PL30DBVR; battery-terminal cutoff unmeasured |
| Start | Manual START; intended to require a new press after a trip |
| Hold / shutdown | Transistor self-hold and supervisor power-down; subject to testing |
| Outputs | EN control node and switched VOUT |
| PCB | 24 × 14.5 mm, two copper layers |
| Contacts | 2.54 mm pitch, 1.0 mm plated drills |
| START switch | Current hanxia 4 × 3 mm switch retained |
| Power routing | VCC/VOUT and direct input/output GND link: 1 mm |
| Environment | KiCad 10, project-local libraries |

Final enabled-rule ERC/DRC checks report zero findings, zero unconnected items and
zero schematic/PCB parity issues. The Gerber outline and drill positions/diameters
match the native PCB. These are CAD checks, **not hardware measurements**.

## Board and schematic

| Top | Bottom |
| --- | --- |
| ![PCB top CAD render](images/KiCad_Top.png) | ![PCB bottom CAD render](images/KiCad_Bottom.png) |

CAD renders, not photographs. Bottom markings include contact names, module name,
Rev. 1.0, the existing owner logo and repository QR. Physical QR readability is untested.
The exact START 3D model is unavailable; see the [project notes](hardware/KiCad/README.md).

![KiCad schematic](images/Schematic.png)

## Operating principle

START connects BIN to GND, turning on P-MOS Q1 and powering U1. When U1 releases its
active-low reset, EN goes high. N-MOS Q2 holds BIN low after START is released;
Q4 pulls down the gate of P-MOS Q3 to supply VOUT.

At undervoltage U1 pulls EN low. Q2/Q4 turn off; R2/R1 return the P-MOS gates to VCC,
disconnecting the supervisor branch and VOUT. R3 discharges the supervisor rail and
R4 pulls EN down as U1 loses power. This is topology analysis, not a measured sequence.

Holding START can allow restart on voltage recovery. EN driven high externally can
hold/restart the latch and feed an unpowered U1. Q1/Q3 switch separate branches;
Q3's body diode permits externally powered VOUT to feed VCC. Reverse isolation is absent.
The open-drain TPS3840DL30DBVRQ1 alternative requires a separately reviewed pull-up;
it is not a drop-in replacement in this circuit.

## Contacts and connection

The main row below is listed left to right **when viewed from the top**.
VIN on the PCB is VCC in the schematic. **BIN is the START/hold node, not battery input.**

| Pin | Signal | Connection |
| --- | --- | --- |
| J1.1 | EN | U1 push-pull output shared with Q2/Q4 gates |
| J1.2 | VIN / VCC | Battery positive |
| J1.3, J1.4 | GND | Battery negative and common return |
| J1.5 | VOUT | Q3-switched positive supply |
| J2.1, J2.2 | BIN, GND | Remote normally open START button |

**Converter without EN:** cell + to VIN, cell − to GND, converter input + to VOUT,
converter return to GND. Check input capacitance, inrush and Q3 temperature.

**Converter with active-high EN:** its input may be connected to VIN and EN to module
EN only after checking the exact converter datasheet and all external supply paths.
It must accept the voltage levels and must not pull EN high or source current into it
when this module is off. Converter shutdown current remains a battery load.
Supplying the converter from VOUT is another application option, subject to inrush checks.

## Parts and calculated consumption

| References | Quantity | Displayed part / value |
| --- | --- | --- |
| U1 | 1 | TI TPS3840PL30DBVR |
| Q1, Q3 | 2 | YONGYUTAI AO3401A |
| Q2, Q4 | 2 | ORIENTAL SEMI 2N7002K |
| R1, R2 | 2 | 220 kΩ, 0805 |
| R3 / R4 | 1 each | 100 kΩ / 1 MΩ, 0805 |
| C1, C2 | 2 | 100 nF, 0805 |
| SW1 | 1 | hanxia HX 3x4x2-2P-1.6N |

**Resolve BOM conflicts before buying components:** C1/C2 display 100 nF but reference
22 µF parts. R3/R4 display 100 kΩ / 1 MΩ but reference 220 kΩ parts.
Metadata is preserved and flagged in the draft BOM. Exact vendor package/low-voltage
MOSFET drive qualification remains incomplete.

For the displayed values and small switch/output drops:

```text
I_ON,module ≈ V × (2/220 kΩ + 1/100 kΩ + 1/1 MΩ) + 0.3 µA
            ≈ 84.7 µA at 4.2 V; 60.6 µA at 3.0 V
```

This estimate excludes converter/load current, leakage, tolerances and transients.
It is not a fitted-board specification. OFF current is unknown.
See the [calculation assumptions](docs/Testing/POWER_BUDGET.md).

## Fabrication, assembly and testing

1. Review the schematic, actual vendor package drawings and BOM conflicts. Confirm
   the stackup and printing capability with the manufacturer.
2. Upload the current Gerber ZIP for an Experimental bare-board prototype. Verify
   the 24 × 14.5 mm outline, two copper layers and drilling in the manufacturer's preview.
3. Before assembly resolve part metadata and check polarity, pad numbering and continuity.
   Matching assembly CPL data has not been issued.
4. First power up from a current-limited laboratory supply, then test OFF, START,
   self-hold and cutoff before applying the intended load.
5. Execute the test plan: trip/restart, held START, inrush, temperature, OFF leakage,
   EN/VOUT backfeed and the actual printed QR. Record conditions and traces.

The [results sheet](docs/Testing/RESULTS_TEMPLATE.csv) is empty. Keep **Experimental**
until hardware evidence is reviewed. This module has no established load-current,
thermal, system backfeed or functional-safety qualification.

## Licence

The owner has deferred the project licence decision. CERN-OHL-P-2.0 is proposed only;
it is **not adopted**. [LICENSE](LICENSE) records this status. KiCad library material
retains its [separate terms](hardware/KiCad/LIBRARY_NOTICES.md).
