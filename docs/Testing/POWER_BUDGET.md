# Power and timing / Потребление и время

**Calculated estimates for displayed CAD values; not measurements. / Расчёт по подписанным номиналам, не измерения.**

## ON state / Включённое состояние

Assumptions: R1 = R2 = 220 kΩ, R3 = 100 kΩ, R4 = 1 MΩ; control rail and EN approximately equal the battery voltage; small switch drops; typical powered-detector contribution 0.3 µA. C1/C2 and R3/R4 have unresolved MPN conflicts. Converter, load, leakage, tolerances and transient current are excluded.

```text
I_R1 ≈ V/220 kΩ       I_R2 ≈ V/220 kΩ
I_R3 ≈ V/100 kΩ       I_R4 ≈ V/1 MΩ
I_ON,module ≈ V × (2/220 kΩ + 1/100 kΩ + 1/1 MΩ) + 0.3 µA
```

| Supply / Питание | R1 + R2 | R3 | R4 | U1 assumed / Принято | Sum / Сумма |
| --- | --- | --- | --- | --- | --- |
| 4.2 V | 38.18 µA | 42.00 µA | 4.20 µA | 0.30 µA | **84.68 µA** |
| 3.0 V | 27.27 µA | 30.00 µA | 3.00 µA | 0.30 µA | **60.57 µA** |

At 3.0 V this is an algebraic comparison for an assumed ON state, not a guarantee the detector/latch remains on at that voltage. Values include each branch once. The result is not a fitted-board specification until nominal values and part metadata agree.

При 3,0 В таблица показывает условный ON, а не гарантию сохранения включения. Расчёт не включает нагрузку, преобразователь и переходные процессы. При заказе деталей по текущим ошибочным артикулам ток и задержки будут другими.

## OFF state / Выключенное состояние

When Q1/Q3 are off, R1/R2 have nearly zero steady voltage across them, and R3's rail collapses. The ON formula must not be reused for OFF. Residual current depends on MOSFET/capacitor/board leakage, temperature, contamination and external EN/VOUT paths. It has not been measured or bounded numerically. A converter connected to raw VIN adds its own shutdown current.

Ток покоя питающегося U1 не равен остатку потребления самообесточенной платы. Заявления «ноль», «300 нА OFF» или конкретный срок хранения не подтверждены. Измерять ток после установления режима и отдельно при срабатывании; учитывать падение напряжения на амперметре.

```text
Q_loss [mAh/day] = I [µA] × 24 / 1000
P_Q3 = I_load² × R_DS(on)(actual VGS, temperature)
ΔV_path = I_load × R_path
I_inrush ≈ C_input × dVOUT/dt
```

These equations are methods, not a battery-life or load-current claim. Use actual usable capacity, cell self-discharge, temperature, duty cycle and measured system current.

## Threshold and timing / Порог и время

For a 3.0 V nominal threshold with ±1.5% detector tolerance, the arithmetic range is **2.955–3.045 V at U1 VDD**, not a measured cutoff at battery terminals. The nominal hysteresis is 100 mV; restart is not guaranteed at exactly 3.0 V. See [TI electrical limits](https://www.ti.com/lit/ds/symlink/tps3840.pdf).

TI Equation 4 gives `tD [s] = 618937 × C_CT [F] + 50 µs`. With the displayed C1 = 100 nF, the typical calculated delay is about **61.94 ms**, plus startup behaviour. It is not a guaranteed minimum START press duration: capacitor tolerance, timing limits, voltage ramp, rail charging and bounce must be considered and tested. The conflicting 22 µF MPN exceeds the datasheet's stated external-CT range up to 10 µF; do not extrapolate a guaranteed delay for it. Source: [TI §7.3.2](https://www.ti.com/lit/ds/symlink/tps3840.pdf).

For displayed R3 = 100 kΩ and C2 = 100 nF, ideal isolated RC discharge gives **τ = 10 ms**. Actual shutdown also includes U1 current, other paths and switching, so this is not an output-off timing prediction.

Расчёт задержки относится к C1 = 100 нФ и типовой модели; не задаёт гарантированную длительность нажатия. Постоянная R3·C2 относится только к идеальной разрядке питания детектора. Время снятия VOUT определяется также затворной цепью, нагрузкой и её ёмкостью. Все фактические токи, времена и пороги остаются для [испытаний](TEST_PLAN.md).
