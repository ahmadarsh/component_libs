# KiCad component libraries

KiCad 10 symbol libraries for resistors, ceramic capacitors, LEDs, through-hole potentiometers, ferrite beads, and TVS/ESD protection diodes. The symbols use standard KiCad footprints, so the standard footprint libraries should be enabled.

| Folder | Contents |
|---|---|
| [RES_SYMBOL](RES_SYMBOL/) | 0201, 0402, and 0603 zigzag resistors, 0402 and 0603 box resistors, 2512 current-sense shunts, and 2.54 mm-pitch through-hole potentiometers |
| [CAP_SYMBOL](CAP_SYMBOL/) | 0201, 0402, 0603, 0805, and 1210 ceramic capacitors, grouped by package and voltage, plus a dedicated 0402 50 V C0G/NP0 library |
| [LED_SYMBOL](LED_SYMBOL/) | 0402 and 0603 LEDs with color-filled symbols |
| [FB_SYMBOL](FB_SYMBOL/) | 0402 ferrite beads searchable by impedance, frequency, and manufacturer part number |
| [TVS_SYMBOL](TVS_SYMBOL/) | Unidirectional, bidirectional, and rail-to-rail TVS/ESD protection for Ethernet, USB, RS-232, RS-485, CAN, and power rails |
| [skills](skills/) | Instructions and a helper script for AI-assisted resistor and capacitor sourcing updates |

See the [capacitor index](CAP_SYMBOL/README.md), [resistor value list](Resistor_Values.md), and stock snapshots for [0201 passives](CAP_SYMBOL/0201/0201_Stock.md), [0402 NP0](CAP_SYMBOL/0402/NP0_Stock.md), [decoupling capacitors](CAP_SYMBOL/Decoupling_Stock.md), [2512 shunts](RES_SYMBOL/Current_Sense_2512_Stock.md), and [LEDs](LED_SYMBOL/LED_Stock.md). Stock and prices are dated distributor snapshots. Generic schematic entries have blank manufacturer part numbers.

## 1. Download the libraries

**With Git**

Open a terminal in the directory where you keep your KiCad libraries and run:

```sh
git clone https://github.com/ahmadarsh/component_libs.git
cd component_libs
```

**Without Git**

1. Open the [GitHub repository](https://github.com/ahmadarsh/component_libs).
2. Select **Code → Download ZIP**.
3. Extract the ZIP to a permanent folder, such as `Documents/KiCad/component_libs`. The root you choose should contain `RES_SYMBOL`, `CAP_SYMBOL`, `LED_SYMBOL`, `FB_SYMBOL`, `TVS_SYMBOL`, and `install`.

## 2. Add all libraries in KiCad 10

1. Open the **Schematic Editor** and select **Preferences → Configure Paths**.
2. Add a variable named `COMPONENT_LIBS_ROOT`. Set its value to the absolute path of the extracted or cloned folder containing the component folders. On Windows this might be `C:/Users/YourName/Documents/KiCad/component_libs`. Click **OK**.
3. Open **Preferences → Manage Symbol Libraries**. Choose **Global Libraries** to use the symbols in every project, or **Project Specific Libraries** for the current project.
4. Open the dropdown beside the folder button, select **Table**, and select [`install/sym-lib-table`](install/sym-lib-table) from the downloaded folder. If entering the row manually, use nickname `ComponentLibs`, library format **Table**, and path `${COMPONENT_LIBS_ROOT}/install/sym-lib-table`.
5. Click **OK**. Press **A** on the schematic canvas and search for `R_0402_1k`, `C_0402_0p2pF_50V_C0G`, or `LED_0402_Blue`. For resistors available in two styles, check the library name before placing the symbol. If the chooser was already open or the entries are missing, close and reopen the Schematic Editor.

If you registered these same libraries individually, use either those rows or the nested table to avoid duplicate nicknames. [KiCad 10 symbol library tables](https://docs.kicad.org/10.0/en/eeschema/eeschema.html#managing-symbol-libraries)

For ferrite beads, search for `FB_220R_100_MHZ` or `BLM15EG221SH1D`. [Ferrite bead library guide](FB_SYMBOL/README.md)

For TVS/ESD devices, search the symbol chooser by exact part number (`SM712.TCT`), working voltage (`TVS_24V`), or interface (`TVS_Interface_CAN`). The older application libraries stay enabled and are hidden in the chooser to avoid duplicate search results. [TVS library guide](TVS_SYMBOL/README.md)

## Install just one library

1. In the Schematic Editor, open **Preferences → Manage Symbol Libraries** and choose the global or project-specific tab.
2. Click the folder button for a **KiCad** library and browse to the desired `.kicad_sym` file. For example, select [the 0402 50 V NP0 library](CAP_SYMBOL/0402/common_cap_0402_50V_NP0.kicad_sym).
3. Keep the filename stem as the nickname if you want it to match the shared library table. Make sure **Enable** and **Show** are checked, click **OK**, then press **A** to place a symbol.
4. If the symbol loads but the linked footprint is unavailable, check that KiCad's standard footprint libraries are enabled under **Preferences → Manage Footprint Libraries**. The through-hole potentiometer uses a vertical three-pin header footprint with 2.54 mm pin spacing and 1.0 mm drills.

## Get later library changes

In a Git checkout, run `git pull --ff-only`. For a ZIP installation, extract the new download into the same library location or update `COMPONENT_LIBS_ROOT` to point to the new folder. Reopen the Schematic Editor. To refresh symbols already placed on a schematic, use **Tools → Update Symbols from Library** and review the update options for any fields you edited on the schematic.

## Update sourcing with an AI agent

Point the agent to [`skills/kicad-passive-stock/SKILL.md`](skills/kicad-passive-stock/SKILL.md) from this Git checkout. For Codex skill discovery, copy the entire `kicad-passive-stock` directory into your Codex skills folder and invoke `$kicad-passive-stock`. An example task is:

> Use the KiCad passive stock skill in this checkout. Check the 0402 resistors and 0603 capacitors for stock at DigiKey US and Mouser. Replace out-of-stock primary part numbers only when the specifications and footprint match and the replacement is in stock. Report the evidence and any unresolved parts.

The agent needs access to a distributor API, connector, or product listings. The [Python helper](skills/kicad-passive-stock/scripts/apply_parts.py) validates and applies a sourcing edit plan after the agent verifies inventory and equivalence. The skill covers resistor and MLCC sourcing. LED inventory is documented in the LED stock report.

## License and attribution

This repository includes its original [Apache 2.0 license](LICENSE). The LED and through-hole potentiometer symbol graphics adapt `Device:LED` and `Device:R_Potentiometer_US` from the KiCad Libraries. Those adapted graphics are distributed under [CC BY-SA 4.0 with the KiCad library exception](https://www.kicad.org/libraries/license/). Changes include LED fill colors, part fields, potentiometer values and tapers, and footprint assignments. [KiCad symbol library source](https://gitlab.com/kicad/libraries/kicad-symbols)
