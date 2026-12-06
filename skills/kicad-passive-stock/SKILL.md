---
name: kicad-passive-stock
description: Pull a KiCad passive-symbol library from Git, verify distributor inventory, and automatically replace out-of-stock resistor or MLCC manufacturer part numbers with verified equivalents. Use for stock audits or sourcing maintenance of RES_SYMBOL and CAP_SYMBOL.
---

# Maintain KiCad passive part numbers

## Get the library

1. Use the checkout or remote and branch specified by the user. If the checkout already has a configured upstream, confirm the remote and branch with Git. Fetch it and fast-forward a clean checkout, or use a separate checkout for the audit if local changes overlap. For a fresh checkout, clone the supplied remote. If neither a checkout nor a Git URL is available, request the URL. A local checkout without an upstream can still be audited at its current revision. Record the revision used.
2. Locate `RES_SYMBOL/` and `CAP_SYMBOL/` in the library project, which may be a subdirectory of the Git repository. Edit those source libraries. The root-level copies, `preview/`, placed schematic instances and installed global libraries are separate artifacts. Deploy or update those only when requested.
3. Index the selected symbols by normalized manufacturer and manufacturer part number. Query each distinct primary part once and map the result to every matching entry. For resistors, keep the box and US variants synchronized when they share the same primary and electrical specification. Keep the package- and voltage-specific capacitor library structure.

## Check stock and choose a replacement

- Use a distributor API, connector or directly dated product listing that is accessible to the agent. Check the user's distributor, region and quantity if specified. Otherwise check DigiKey and, when available, a second authorized distributor such as Mouser. Use the exact manufacturer part number and compare the requested order quantity with stock available for immediate shipment in applicable packaging. Record the distributor, region, quantity, URL, and observation time.
- Treat explicit zero available, backorder, or a quantity below an explicitly requested minimum as actionable only after confirming that the result is for the exact part and applies to the requested sourcing scope. Keep the primary when an allowed distributor can supply it. Missing results, rate limits, stale cached results, or inaccessible pages are unknown. Record them as unresolved. Existing snapshot dates in this repo document past observations.
- Look up existing alternate part numbers and search manufacturer catalogs for exact matches. Verify replacement stock from the distributor and confirm the electrical and physical specifications against manufacturer data. Keep manufacturer preference after qualification. For resistors, prefer Panasonic Industry as primary when available, retain Yageo as the first alternate and another manufacturer as the second when suitable. A Yageo part may become the primary once verified and should then be removed from its alternate slot.
- For resistors, require the same nominal resistance and footprint, equal or tighter tolerance and temperature coefficient, and adequate power, operating voltage and temperature ratings. Preserve required pulse, current-sense, automotive or jumper characteristics. For 0 Ω, check jumper current and maximum resistance. Respect any stricter qualification on the symbol or its linked datasheet.
- For MLCCs, require the same nominal capacitance, dielectric class, package and the **exact rated voltage printed in that library**. Check tolerance, temperature rating, height, termination, required qualifications and any specified DC-bias or effective-capacitance limit. C0G/NP0 and Class II dielectrics are distinct. Hold the original entry if equivalence is uncertain or the substitution changes any value visible in the schematic.
- Apply verified replacements autonomously within the requested scope. Leave unresolved entries in place with the reason recorded. If no replacement is required, report the inventory audit without making sourcing edits.

## Apply and verify

1. Update `Manufacturer`, `Manufacturer PN`, and `Datasheet` together. Update the two alternate PN and associated specs fields if needed. Use a fresh applicable quote or clear a stale `Price` field. Keep `Description`, `Wattage`, and tolerance consistent with the symbol's qualified requirements. Record inventory in the relevant existing stock report or audit output. Update `Sourcing Status` where it exists and the update is supported by the audit.
2. Use [scripts/apply_parts.py](scripts/apply_parts.py) for exact field edits. Provide a JSON array with one object per symbol containing `file` (relative to the library project), `symbol` (exact KiCad name), `old_pn`, and a `fields` object of existing KiCad field names and replacement strings. An unflagged run verifies the plan without writing. Add `--apply` to apply it. The helper checks every old part number before writing and leaves graphical data, footprint, value, symbol name and line endings intact. It does not source parts.
3. Inspect the diff for sourcing-only changes, confirm all paired resistor variants agree, and open or export the changed libraries with KiCad when available. For example, use `kicad-cli sym export svg --symbol <symbol> --output <temporary-directory> <library>`. Report any verification unavailable in the current environment.
4. Report the Git revision, checked and unresolved counts, replacements as old PN to new PN, and the stock evidence for each replacement. Commit or push only when requested or previously authorized. A local edit and a recurring schedule are separate actions.

### Run the edit helper

From the library project root, run the first command for validation and the second to write the approved scope of verified updates:

```sh
python <skill-directory>/scripts/apply_parts.py . part-updates.json
python <skill-directory>/scripts/apply_parts.py . part-updates.json --apply
```
