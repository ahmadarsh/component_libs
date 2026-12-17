# Ceramic capacitor symbol libraries

See the [78 ID changes](ID_changes.md) for the latest names. Both 1210 220uF entries at 2.5 V and 4 V now map to the 6.3 V library. Remove the two retired library rows if registered. The replacement uses X5R and has a lower temperature rating.

See the [17 December 2026 DigiKey US audit](DigiKey_Stock.md) for pre-migration library part numbers, replacements, lifecycle warnings and unresolved stock checks. Earlier stock reports below are historical snapshots.

The [0201 stock report](0201/0201_Stock.md) records inventory spot checks for the 0201 capacitor and resistor libraries. The 0201 package uses 0603 metric footprints.

The dedicated [0402 50 V C0G/NP0 library](0402/common_cap_0402_50V_NP0.kicad_sym) adds 79 stock-checked selections from 0.2 pF to 8200 pF. Its [stock report](0402/NP0_Stock.md) lists one primary part per included value, with distributor links and snapshot ages. Some values also appear in the general 50 V library in the table below.

The 0201, 0402, 0603, 0805, and 1210 folders each contain one KiCad library per rated voltage. Add the required libraries in **Preferences -> Manage Symbol Libraries**. Each symbol uses the LOOP_DRIVER_V1 capacitor geometry and displays package and voltage between the plates. Footprints use the standard KiCad metric names for each package.

| Package | Rating | Library | Symbols | Smallest value | Largest value |
|---|---:|---|---:|---:|---:|
| 0201 | 2.5 V | [common_cap_0201_2p5V.kicad_sym](0201/common_cap_0201_2p5V.kicad_sym) | 1 | 10uF | 10uF |
| 0201 | 4 V | [common_cap_0201_4V.kicad_sym](0201/common_cap_0201_4V.kicad_sym) | 4 | 150nF | 470nF |
| 0201 | 6.3 V | [common_cap_0201_6p3V.kicad_sym](0201/common_cap_0201_6p3V.kicad_sym) | 16 | 2.2nF | 4.7uF |
| 0201 | 10 V | [common_cap_0201_10V.kicad_sym](0201/common_cap_0201_10V.kicad_sym) | 17 | 6.8nF | 1uF |
| 0201 | 16 V | [common_cap_0201_16V.kicad_sym](0201/common_cap_0201_16V.kicad_sym) | 12 | 2.2nF | 220nF |
| 0201 | 25 V | [common_cap_0201_25V.kicad_sym](0201/common_cap_0201_25V.kicad_sym) | 33 | 7pF | 220nF |
| 0201 | 35 V | [common_cap_0201_35V.kicad_sym](0201/common_cap_0201_35V.kicad_sym) | 1 | 47nF | 47nF |
| 0201 | 50 V | [common_cap_0201_50V.kicad_sym](0201/common_cap_0201_50V.kicad_sym) | 12 | 6pF | 22nF |
| 0402 | 4 V | [common_cap_0402_4V.kicad_sym](0402/common_cap_0402_4V.kicad_sym) | 12 | 680nF | 22uF |
| 0402 | 6.3 V | [common_cap_0402_6p3V.kicad_sym](0402/common_cap_0402_6p3V.kicad_sym) | 15 | 100nF | 22uF |
| 0402 | 10 V | [common_cap_0402_10V.kicad_sym](0402/common_cap_0402_10V.kicad_sym) | 19 | 47nF | 10uF |
| 0402 | 16 V | [common_cap_0402_16V.kicad_sym](0402/common_cap_0402_16V.kicad_sym) | 21 | 10nF | 2.2uF |
| 0402 | 25 V | [common_cap_0402_25V.kicad_sym](0402/common_cap_0402_25V.kicad_sym) | 24 | 1nF | 2.2uF |
| 0402 | 35 V | [common_cap_0402_35V.kicad_sym](0402/common_cap_0402_35V.kicad_sym) | 17 | 10nF | 2.2uF |
| 0402 | 50 V | [common_cap_0402_50V.kicad_sym](0402/common_cap_0402_50V.kicad_sym) | 55 | 6pF | 470nF |
| 0402 | 75 V | [common_cap_0402_75V.kicad_sym](0402/common_cap_0402_75V.kicad_sym) | 1 | 220nF | 220nF |
| 0603 | 4 V | [common_cap_0603_4V.kicad_sym](0603/common_cap_0603_4V.kicad_sym) | 11 | 3.3uF | 47uF |
| 0603 | 6.3 V | [common_cap_0603_6p3V.kicad_sym](0603/common_cap_0603_6p3V.kicad_sym) | 20 | 1uF | 47uF |
| 0603 | 10 V | [common_cap_0603_10V.kicad_sym](0603/common_cap_0603_10V.kicad_sym) | 20 | 470nF | 15uF |
| 0603 | 16 V | [common_cap_0603_16V.kicad_sym](0603/common_cap_0603_16V.kicad_sym) | 23 | 220nF | 22uF |
| 0603 | 25 V | [common_cap_0603_25V.kicad_sym](0603/common_cap_0603_25V.kicad_sym) | 27 | 4.7nF | 22uF |
| 0603 | 35 V | [common_cap_0603_35V.kicad_sym](0603/common_cap_0603_35V.kicad_sym) | 22 | 150nF | 4.7uF |
| 0603 | 50 V | [common_cap_0603_50V.kicad_sym](0603/common_cap_0603_50V.kicad_sym) | 56 | 6pF | 2.2uF |
| 0603 | 75 V | [common_cap_0603_75V.kicad_sym](0603/common_cap_0603_75V.kicad_sym) | 1 | 1uF | 1uF |
| 0603 | 100 V | [common_cap_0603_100V.kicad_sym](0603/common_cap_0603_100V.kicad_sym) | 3 | 22nF | 100nF |
| 0805 | 4 V | [common_cap_0805_4V.kicad_sym](0805/common_cap_0805_4V.kicad_sym) | 5 | 15uF | 47uF |
| 0805 | 6.3 V | [common_cap_0805_6p3V.kicad_sym](0805/common_cap_0805_6p3V.kicad_sym) | 18 | 2.2uF | 100uF |
| 0805 | 10 V | [common_cap_0805_10V.kicad_sym](0805/common_cap_0805_10V.kicad_sym) | 18 | 2.2uF | 47uF |
| 0805 | 16 V | [common_cap_0805_16V.kicad_sym](0805/common_cap_0805_16V.kicad_sym) | 21 | 680nF | 22uF |
| 0805 | 25 V | [common_cap_0805_25V.kicad_sym](0805/common_cap_0805_25V.kicad_sym) | 20 | 470nF | 22uF |
| 0805 | 35 V | [common_cap_0805_35V.kicad_sym](0805/common_cap_0805_35V.kicad_sym) | 20 | 470nF | 22uF |
| 0805 | 50 V | [common_cap_0805_50V.kicad_sym](0805/common_cap_0805_50V.kicad_sym) | 24 | 220nF | 10uF |
| 0805 | 100 V | [common_cap_0805_100V.kicad_sym](0805/common_cap_0805_100V.kicad_sym) | 2 | 1uF | 2.2uF |
| 1210 | 6.3 V | [common_cap_1210_6p3V.kicad_sym](1210/common_cap_1210_6p3V.kicad_sym) | 8 | 22uF | 220uF |
| 1210 | 10 V | [common_cap_1210_10V.kicad_sym](1210/common_cap_1210_10V.kicad_sym) | 7 | 15uF | 100uF |
| 1210 | 16 V | [common_cap_1210_16V.kicad_sym](1210/common_cap_1210_16V.kicad_sym) | 8 | 6.8uF | 100uF |
| 1210 | 25 V | [common_cap_1210_25V.kicad_sym](1210/common_cap_1210_25V.kicad_sym) | 10 | 3.3uF | 47uF |
| 1210 | 35 V | [common_cap_1210_35V.kicad_sym](1210/common_cap_1210_35V.kicad_sym) | 2 | 6.8uF | 10uF |
| 1210 | 50 V | [common_cap_1210_50V.kicad_sym](1210/common_cap_1210_50V.kicad_sym) | 15 | 1uF | 22uF |
| 1210 | 75 V | [common_cap_1210_75V.kicad_sym](1210/common_cap_1210_75V.kicad_sym) | 1 | 10uF | 10uF |
| 1210 | 100 V | [common_cap_1210_100V.kicad_sym](1210/common_cap_1210_100V.kicad_sym) | 1 | 10uF | 10uF |

The general libraries in the table contain **623** catalog-backed symbols across **41** files. A capacitance can appear in the same library with more than one dielectric. The listed endpoints describe the contents of each file. [TDK commercial MLCC catalog](https://product.tdk.com/en/system/files/dam/doc/product/capacitor/ceramic/mlcc/catalog/mlcc_commercial_general_en.pdf)

Manufacturer part numbers come from the catalog or linked component listings. The [decoupling stock report](Decoupling_Stock.md) records inventory spot checks. Stock and price were not verified across the catalog. Alternate fields are populated for selected verified matches.
