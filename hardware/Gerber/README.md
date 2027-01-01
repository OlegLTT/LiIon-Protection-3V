# Gerber for fabrication / Gerber для изготовления

**Rev. 1.0 · Experimental · KiCad 24 × 14.5 mm**

Для заказа текущей платы загрузить **[LiIon-Protection-3V_Rev1.0_24x14.5mm_Experimental_Gerber.zip](LiIon-Protection-3V_Rev1.0_24x14.5mm_Experimental_Gerber.zip)**. Это экспорт последней сохранённой платы KiCad с дорожкой GND вход–выход 1 мм, текущей кнопкой и актуальной маркировкой. Схема и разводка при экспорте не изменялись. Заказ изготовителю не размещался.

For the current board, upload the ZIP linked above. It contains the latest saved KiCad layout with the 1 mm input/output GND track, retained START switch and current markings. No circuit/layout edits or board order were performed during export.

## Files inside the order ZIP / Файлы внутри ZIP

| File suffix | Layer / Назначение |
| --- | --- |
| `-F_Cu.gtl` | Top copper / Верхняя медь |
| `-B_Cu.gbl` | Bottom copper / Нижняя медь |
| `-F_Mask.gts` | Top solder mask / Верхняя паяльная маска |
| `-B_Mask.gbs` | Bottom solder mask / Нижняя паяльная маска |
| `-F_Silkscreen.gto` | Top legend / Верхняя шелкография |
| `-B_Silkscreen.gbo` | Bottom legend / Нижняя шелкография |
| `-Edge_Cuts.gm1` | Closed board profile / Замкнутый контур |
| `-PTH.drl` | Excellon plated drilling / Металлизированная сверловка |

Gerber X2, metric, 4.6 absolute coordinates; Excellon metric decimal, same absolute origin. Bottom layers are in the standard fabrication coordinate system; do not mirror them again. Mask apertures were subtracted from the legend plots. Paste/stencil and component assembly data are not included.

## Order parameters / Параметры заказа

| Item / Параметр | CAD data / Данные CAD |
| --- | --- |
| Nominal finished outline / Номинальный контур | **24 × 14.5 mm** |
| Copper layers / Слоёв меди | **2** |
| Board thickness / Толщина платы | **1.6 mm**, current CAD stackup / настройка CAD |
| Substrate / Материал | FR4 in the CAD stackup |
| Copper / Медь | 35 µm each side in the CAD stackup |
| Plated holes / Металлизированные отверстия | 5 × Ø0.30 mm vias + 7 × Ø1.00 mm contacts |
| Unplated holes / Неметаллизированные отверстия | 0 |
| Minimum configured trace / copper clearance | 0.25 / 0.20 mm |
| Surface finish, mask/legend colour / Финиш, цвета | Not fixed by these Gerbers; select in the manufacturer's order form |

Confirm the manufacturer's preview has two copper layers, a 24 × 14.5 mm outline, correct drilling and both legends. Review the 0.25 mm QR modules and fine logo details against the manufacturer's printing capability. Physical QR readability and hardware operation have not been tested; keep **Experimental**. BOM conflicts must be resolved before purchasing components or assembly; they do not change these bare-board CAM files.

Проверить распознавание слоёв, контура и сверловки в предпросмотре изготовителя. Код QR проверен программно, но печать на реальной плате не испытана. Параметры допустимого тока и работы защиты аппаратно не подтверждены.

[Export validation / Проверка экспорта](../../docs/Testing/KiCad/GERBER_EXPORT.json) · [SHA-256](LiIon-Protection-3V_Rev1.0_24x14.5mm_Experimental_Gerber.zip.sha256) · [Raw exports / Отдельные слои](Rev1.0_KiCad_24mm/)

The raw export directory additionally retains an empty NPTH drill and the optional native Gerber job for traceability. Neither is included in the order ZIP. The job reports 24.05 × 14.55 mm because it includes the 0.05 mm outline stroke; the closed outline centreline is the nominal 24 × 14.5 mm manufacturing profile. Its surface-finish field is unspecified.

## Re-export / Повторный экспорт

From the repository root, using KiCad 10:

```text
kicad-cli pcb export gerbers -o hardware/Gerber/Rev1.0_KiCad_24mm/ --layers F.Cu,B.Cu,F.Mask,B.Mask,F.Silkscreen,B.Silkscreen,Edge.Cuts --precision 6 --subtract-soldermask --check-zones hardware/KiCad/LiIon-Protection-3V.kicad_pcb
kicad-cli pcb export drill -o hardware/Gerber/Rev1.0_KiCad_24mm/ --format excellon --drill-origin absolute --excellon-zeros-format decimal --excellon-units mm --excellon-separate-th hardware/KiCad/LiIon-Protection-3V.kicad_pcb
kicad-cli pcb drc --format json --schematic-parity -o docs/Testing/KiCad/DRC.json hardware/KiCad/LiIon-Protection-3V.kicad_pcb
```

Then run `tools/package_gerber.py` with KiCad's bundled Python (`pcbnew`) to compare profile/drills against the native board and rebuild the ZIP. Re-export whenever the source board changes.
