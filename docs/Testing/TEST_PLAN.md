# Hardware test plan / Программа аппаратных испытаний

**Experimental. Proposed procedure; no tests executed.**
**Experimental. Предлагаемая процедура; испытания не выполнены.**

Begin only after schematic/pinout review and approval of the assembled configuration. Use a current-limited laboratory supply in place of the cell for initial work, a representative load/converter, oscilloscope and suitably sensitive current measurement. Choose current limits and voltage range from the verified circuit and equipment, not from assumptions in this document. Do not start with a short-circuit test on a lithium cell.

Начинать после проверки схемы, распиновки и варианта монтажа. Для первого пуска использовать лабораторный источник с ограничением тока вместо аккумулятора. Нужны осциллограф, нагрузка/целевой преобразователь и измеритель малых токов. Диапазон напряжения и токовый лимит выбираются по проверенной схеме. Испытание коротким замыканием литиевой ячейки в эту программу не входит.

## Record before testing / Записать до испытаний

Board ID, Rev. 1.0 source commit/hash, BOM and fitted variants, PCB stackup, detector identity, converter model, wiring, load capacitance, source impedance, ambient temperature, instrument model/calibration/uncertainty, current-meter burden and probe loading. Save setup photographs and raw traces. Define numerical acceptance limits before qualification; undefined limits must not be reported as PASS.

Записать идентификатор платы, commit/hash исходников, фактическую BOM, варианты компонентов, стек, преобразователь, схему стенда, ёмкость нагрузки, сопротивление источника, температуру, приборы/поверку/погрешности и влияние щупов. Сохранить фото и исходные осциллограммы. Численные критерии утверждаются до квалификационных испытаний; без критерия нельзя ставить PASS.

| ID | Procedure / Действие | Required evidence / Требуемое подтверждение |
| --- | --- | --- |
| T01 | Inspect unpowered assembly and continuity / Осмотр и прозвонка без питания | Symbol/pad/net correspondence, polarity, no unintended shorts, correct switch pairing |
| T02 | Apply battery-equivalent supply without START / Подача питания без START | Record VOUT, EN, detector rail and input current; establish intended initial OFF state |
| T03 | Press/release START above verified restart requirement / Пуск выше установленного порога запуска | Supply, RESET, gate/hold, EN and VOUT traces; stable hold after release |
| T04 | Brief press, bounce and slow press near restart boundary / Короткое нажатие, дребезг, граница запуска | Minimum reproducible press duration; no persistent unintended partial conduction |
| T05 | Slowly ramp supply down under selected loads / Медленное снижение под нагрузкой | Battery-terminal and detector-VDD trip voltages, EN/VOUT off state and uncertainty |
| T06 | Restore voltage after trip without START / Восстановление напряжения без START | No automatic restart over a declared observation interval and input range |
| T07 | Press START after trip; repeat below/near/above startup boundary / Повторный пуск | Restart boundary and behaviour; do not assume all voltages above nominal cutoff allow start |
| T08 | Keep START held while crossing cutoff / Удержание START при снижении | Record any bypass of cutoff; document held/stuck-button limitation |
| T09 | Load steps, converter inrush, fast dips and slow ramps / Наброс нагрузки, пуск, провалы и медленные фронты | No undocumented restart or unstable cycling; peak currents and all relevant rail/gate traces |
| T10 | Measure ON and settled OFF current over verified supply range / Токи ON/OFF | Module-only and system currents, settling time, temperature and instrument burden; capture transient current separately |
| T11 | Module OFF with externally powered converter/EN/USB paths / OFF с внешним питанием | EN voltage/current, detector rail, battery current direction and absence of unintended hold/start; use current-limited injection within verified limits |
| T12 | Externally energised VOUT and separately energised load / Внешнее питание VOUT/нагрузки | Body-diode and return paths, reverse current; do not exceed approved injection limits |
| T13 | Remove/reapply supply, attach charger, use remote START / Переподключение, зарядка, внешняя кнопка | Initial-state/restart behaviour, cable effects and all sources of backfeed |
| T14 | Qualified load and thermal sweep / Нагрузочная и температурная проверка | Voltage loss, steady and transient temperatures, chosen current limit and stated ambient conditions |
| T15 | Repeat for any alternative BOM / Повтор для альтернативной BOM | Independent evidence for open-drain detector and any changed pull-up/RC components |
| T16 | Read physical PCB markings and scan fitted QR / Проверка маркировки и QR | Correct pin names/revision/logo; scan actual manufactured board at intended finish and size |

Quantify observation intervals, repeats, ramp rates, currents, temperatures and pass/fail bounds in the run sheet. They remain unspecified until the assembled configuration and application are agreed. Test ID, procedure and intended outcome alone are not test results.

Длительность наблюдения, число повторов, скорости фронтов, токи, температуры и границы годности записываются в протокол конкретного прогона. До согласования конфигурации монтажа и условий применения они не назначены. Наличие программы испытаний не означает успешного прохождения.

Keep the project Experimental until actual evidence is reviewed. A prerelease may be published earlier only with the untested status and known limitations made explicit; it must not be presented as manufacturing-qualified hardware.

Сохранять Experimental до анализа фактических результатов. Предварительный релиз возможен с явным указанием непроверенного состояния и ограничений; это не подтверждение готовности к производству.
