# CAD verification / Проверки CAD

**Rev. 1.0 · Experimental · Hardware untested**

| Check / Проверка | Result / Результат | Evidence / Файл |
| --- | --- | --- |
| Schematic ERC | 0 enabled-rule findings | [ERC.json](ERC.json) |
| PCB DRC | 0 enabled-rule findings | [DRC.json](DRC.json) |
| Unconnected items / Неразведённые соединения | 0 | [DRC.json](DRC.json) |
| Schematic/PCB parity | 0 issues | [DRC.json](DRC.json) |
| Gerber/Excellon | Closed 24 × 14.5 mm outline and 12 PTH drills match native PCB | [GERBER_EXPORT.json](GERBER_EXPORT.json) |
| Hardware / Измерения | Not performed / Не выполнялись | [Test plan](../TEST_PLAN.md) |

The reports list the ignored/default-disabled checks. Zero findings do not establish
electrical performance, rated current, or manufacturing qualification.
No per-item DRC or ERC exclusions were added during preparation.

Отчёты перечисляют игнорируемые штатными настройками проверки. Результаты CAD не являются
аппаратными испытаниями. Ток OFF, фактический порог, переходные процессы и нагрев не измерены.

```text
kicad-cli sch erc --format json -o docs/Testing/KiCad/ERC.json hardware/KiCad/LiIon-Protection-3V.kicad_sch
kicad-cli pcb drc --format json --schematic-parity -o docs/Testing/KiCad/DRC.json hardware/KiCad/LiIon-Protection-3V.kicad_pcb
```

Run the [hardware test plan](../TEST_PLAN.md) on the final assembled configuration.
The [results CSV](../RESULTS_TEMPLATE.csv) contains no measurements.
