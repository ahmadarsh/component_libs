# TVS and ESD protection libraries

KiCad symbols for interface ESD, bus transients, and power-rail surge protection. The 0402-class options use DFN1006-2 / SOD882 (1.0 x 0.6 mm), with the diode footprint and polarity assigned.

## Find a TVS in KiCad

| Library | Symbols | Coverage |
|---|---:|---|
| [TVS_Unidirectional](TVS_Unidirectional.kicad_sym) | 33 | Unidirectional ESD protectors and power TVS diodes |
| [TVS_Bidirectional](TVS_Bidirectional.kicad_sym) | 17 | Bidirectional protectors, including two asymmetric +12 V / -7 V RS-485 parts |
| [TVS_Rail_to_Rail](TVS_Rail_to_Rail.kicad_sym) | 1 | Ethernet protection array with a VCC rail clamp |

| To find | Type in the KiCad symbol chooser |
|---|---|
| Exact manufacturer part number | `SM712.TCT`, `SMDJ24CA`, or `PESD2CAN,215` |
| Working voltage across interfaces | `TVS_24V` or `TVS_5.5V` |
| Interface across voltages | `TVS_Interface_USB`, `TVS_Interface_Ethernet`, `TVS_Interface_RS232`, `TVS_Interface_RS485`, or `TVS_Interface_CAN` |
| 0402-class or power rail | `TVS_Interface_0402` or `TVS_Interface_Power` |
| Working voltage and interface | `TVS_24V_CAN` |
| Asymmetric +12 V / -7 V standoff | `TVS_P12V_N7V` |

Symbol IDs use `TVS_<working voltage>_<interface>_<part number>`. Decimal voltages use `p` in the ID, as in `TVS_5p5V_USB_TPD2E2U06DCKR`. The `Value` and `Manufacturer PN` fields carry the exact manufacturer part number. `TVS_Working_Voltage` and `TVS_Interface` provide dedicated fields for filtering and BOMs. The original `common_tvs_esd_*` files support existing schematic references.

VRWM is the reverse standoff voltage. For power rails, compare the TVS clamping voltage at the expected surge current with the downstream limit and use the rated pulse waveform. For RS-232, check the full positive and negative signal swing. For RS-485, SM712 parts use asymmetric +12 V / -7 V protection. For Ethernet, select the placement and reference ground per the PHY and isolation design. A four-channel array covers two differential pairs. Protect all four pairs when needed for gigabit Ethernet. USB data-line parts and VBUS protection have different electrical requirements.

DigiKey US quantities below are indexed snapshots reviewed 2026-12-08. Confirm current availability on the linked listing. A dash means no stock figure was attached.

| Library | MPN | Footprint | VRWM | Capacitance | Pulse power | Stock |
|---|---|---|---|---|---|---|
| [0402](common_tvs_esd_0402.kicad_sym) | [PESD3V3U1UL,315](https://assets.nexperia.com/documents/data-sheet/PESD3V3U1UL.pdf) | D_SOD-882 | 3.3 V | 2.6 pF typical | - | [9,990 (last month)](https://www.digikey.com/en/products/filter/transient-voltage-suppressors-tvs/tvs-diodes/144?s=N4Ig7CBcoIYE5QIwA5EGYA0IYBcmZAAcBLKAJkTLLTABYBfeoA) |
| [0402](common_tvs_esd_0402.kicad_sym) | [PESD5V0U1UL,315](https://assets.nexperia.com/documents/data-sheet/PESD3V3U1UL.pdf) | D_SOD-882 | 5 V | 2 pF typical | - | [10,000 (2 months ago)](https://www.digikey.com/en/products/detail/nexperia-usa-inc/PESD5V0U1UL-315/1992977) |
| [0402](common_tvs_esd_0402.kicad_sym) | [PESD5V0X1BL,315](https://assets.nexperia.com/documents/data-sheet/PESD5V0X1BL.pdf) | D_SOD-882 | 5 V | - | - | [0 (3 months ago)](https://www.digikey.com/en/products/detail/nexperia-usa-inc/PESD5V0X1BL-315/1992979) |
| [0402](common_tvs_esd_0402.kicad_sym) | [PESD12VS1UL,315](https://assets.nexperia.com/documents/data-sheet/PESDXS1UL_SER.pdf) | D_SOD-882 | 12 V | - | - | [0 (last month)](https://www.digikey.com/en/products/detail/nexperia-usa-inc/PESD12VS1UL-315/1157415) |
| [0402](common_tvs_esd_0402.kicad_sym) | [PESD15VS1UL,315](https://assets.nexperia.com/documents/data-sheet/PESDXS1UL_SER.pdf) | D_SOD-882 | 15 V | - | - | [0 (3 months ago)](https://www.digikey.com/en/products/detail/nexperia-usa-inc/PESD15VS1UL-315/1157423) |
| [0402](common_tvs_esd_0402.kicad_sym) | [PESD24VS1UL,315](https://assets.nexperia.com/documents/data-sheet/PESDXS1UL_SER.pdf) | D_SOD-882 | 24 V | - | - | - |
| [0402](common_tvs_esd_0402.kicad_sym) | [PESD36VS1UL,315](https://assets.nexperia.com/documents/data-sheet/PESDXS1UL_SER.pdf) | D_SOD-882 | 36 V | - | - | - |
| [0402](common_tvs_esd_0402.kicad_sym) | [PESD24VF1BBLYL](https://assets.nexperia.com/documents/data-sheet/PESD24VF1BBL.pdf) | D_SOD-882 | 24 V | 0.28 pF typical | - | - |
| [ETHERNET](common_tvs_esd_ethernet.kicad_sym) | [TPD4E1U06DBVR](https://www.ti.com/lit/ds/symlink/tpd4e1u06.pdf) | SOT-23-6 | 5.5 V | 0.8 pF typical | - | [41,389 (2 months ago)](https://www.digikey.com/en/products/detail/texas-instruments/TPD4E1U06DBVR/3929533) |
| [ETHERNET](common_tvs_esd_ethernet.kicad_sym) | [TPD4E1U06DCKR](https://www.ti.com/lit/ds/symlink/tpd4e1u06.pdf) | SOT-363_SC-70-6 | 5.5 V | 0.8 pF typical | - | [11,943 (2 months ago)](https://www.digikey.com/en/products/detail/texas-instruments/TPD4E1U06DCKR/3871272) |
| [ETHERNET](common_tvs_esd_ethernet.kicad_sym) | [PESD2ETH-AXR](https://assets.nexperia.com/documents/data-sheet/PESD2ETH-AX.pdf) | SOT-143 | 5 V | 1.8 pF typical | - | - |
| [USB](common_tvs_esd_usb.kicad_sym) | [TPD2E2U06DCKR](https://www.ti.com/lit/ds/symlink/tpd2e2u06.pdf) | SOT-323_SC-70 | 5.5 V | 1.5 pF typical | - | [17 (2 months ago)](https://www.digikey.com/en/products/detail/texas-instruments/TPD2E2U06DCKR/11502208) |
| [USB](common_tvs_esd_usb.kicad_sym) | [TPD4E05U06DQAR](https://www.ti.com/lit/ds/symlink/tpd4e05u06.pdf) | USON-10_2.5x1.0mm_P0.5mm | 5.5 V | 0.5 pF typical | - | [237,991 (2 months ago)](https://www.digikey.com/en/products/detail/texas-instruments/TPD4E05U06DQAR/3996774) |
| [USB](common_tvs_esd_usb.kicad_sym) | [TPD4E02B04DQAR](https://www.ti.com/lit/ds/symlink/tpd4e02b04.pdf) | USON-10_2.5x1.0mm_P0.5mm | 3.6 V | 0.25 pF typical | - | [217,959 (3 months ago)](https://www.digikey.com/en/products/detail/texas-instruments/TPD4E02B04DQAR/5880543) |
| [RS232](common_tvs_esd_rs232.kicad_sym) | [PESD12VL1BA,115](https://assets.nexperia.com/documents/data-sheet/PESDXL1BA_SER.pdf) | D_SOD-323 | 12 V | 19 pF typical | - | - |
| [RS232](common_tvs_esd_rs232.kicad_sym) | [PESD15VL1BA,115](https://assets.nexperia.com/documents/data-sheet/PESDXL1BA_SER.pdf) | D_SOD-323 | 15 V | 16 pF typical | - | [0 (2 months ago)](https://www.digikey.com/en/products/detail/nexperia-usa-inc/PESD15VL1BA-115/1157420) |
| [RS232](common_tvs_esd_rs232.kicad_sym) | [PESD24VL1BA,115](https://assets.nexperia.com/documents/data-sheet/PESDXL1BA_SER.pdf) | D_SOD-323 | 24 V | 11 pF typical | - | [0 (2 months ago)](https://www.digikey.com/en/products/detail/nexperia-usa-inc/PESD24VL1BA-115/1157430) |
| [RS485](common_tvs_esd_rs485.kicad_sym) | [SM712.TCT](https://www.semtech.com/products/circuit-protection/esd-protection/sm712) | SOT-23 | +12 V / -7 V | - | 400 W (8/20 us) | [46,164 (2 months ago)](https://www.digikey.com/en/products/detail/semtech-corporation/SM712-TCT/1000976) |
| [RS485](common_tvs_esd_rs485.kicad_sym) | [CDSOT23-SM712](https://www.bourns.com/docs/Product-Datasheets/CDSOT23-SM712.pdf) | SOT-23 | +12 V / -7 V | 75 pF typical | 400 W (8/20 us) | - |
| [CAN](common_tvs_esd_can.kicad_sym) | [PESD2CAN,215](https://assets.nexperia.com/documents/data-sheet/PESD2CAN.pdf) | SOT-23 | 24 V | 25 pF typical | 230 W (8/20 us) | - |
| [CAN](common_tvs_esd_can.kicad_sym) | [ESD2CAN24DBZRQ1](https://www.ti.com/lit/ds/symlink/esd2can24-q1.pdf) | SOT-23 | 24 V | 3 pF typical | - | [255,809 (3 months ago)](https://www.digikey.com/en/products/detail/texas-instruments/ESD2CAN24DBZRQ1/16982262) |
| [CAN](common_tvs_esd_can.kicad_sym) | [ESD2CANFD24DBZRQ1](https://www.ti.com/lit/ds/symlink/esd2canfd24-q1.pdf) | SOT-23 | 24 V | 2.5 pF typical | - | [27,971 (3 months ago)](https://www.digikey.com/en/products/detail/texas-instruments/ESD2CANFD24DBZRQ1/17394929) |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMBJ5.0A](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smbj) | D_SMB | 5 V | - | 600 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMBJ6.0A](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smbj) | D_SMB | 6 V | - | 600 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMBJ12A](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smbj) | D_SMB | 12 V | - | 600 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMBJ15A](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smbj) | D_SMB | 15 V | - | 600 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMBJ18A](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smbj) | D_SMB | 18 V | - | 600 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMBJ24A](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smbj) | D_SMB | 24 V | - | 600 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMBJ28A](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smbj) | D_SMB | 28 V | - | 600 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMBJ33A](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smbj) | D_SMB | 33 V | - | 600 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMBJ36A](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smbj) | D_SMB | 36 V | - | 600 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMBJ48A](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smbj) | D_SMB | 48 V | - | 600 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMBJ58A](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smbj) | D_SMB | 58 V | - | 600 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMBJ24CA](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smbj) | D_SMB | 24 V | - | 600 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMBJ33CA](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smbj) | D_SMB | 33 V | - | 600 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMCJ12A](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smcj) | D_SMC | 12 V | - | 1500 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMCJ24A](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smcj) | D_SMC | 24 V | - | 1500 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMCJ33A](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smcj) | D_SMC | 33 V | - | 1500 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMCJ36A](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smcj) | D_SMC | 36 V | - | 1500 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMCJ48A](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smcj) | D_SMC | 48 V | - | 1500 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMCJ58A](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smcj) | D_SMC | 58 V | - | 1500 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMCJ24CA](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smcj) | D_SMC | 24 V | - | 1500 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMCJ33CA](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smcj) | D_SMC | 33 V | - | 1500 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMDJ12A](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smdj) | D_SMC | 12 V | - | 3000 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMDJ24A](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smdj) | D_SMC | 24 V | - | 3000 W (10/1000 us) | [6,542 (last month)](https://www.digikey.com/en/products/detail/littelfuse-inc/SMDJ24A/1835365) |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMDJ33A](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smdj) | D_SMC | 33 V | - | 3000 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMDJ36A](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smdj) | D_SMC | 36 V | - | 3000 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMDJ48A](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smdj) | D_SMC | 48 V | - | 3000 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMDJ58A](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smdj) | D_SMC | 58 V | - | 3000 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMDJ24CA](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smdj) | D_SMC | 24 V | - | 3000 W (10/1000 us) | - |
| [POWER](common_tvs_esd_power.kicad_sym) | [SMDJ58CA](https://www.littelfuse.com/products/overvoltage-protection/tvs-diodes/surface-mount/smdj) | D_SMC | 58 V | - | 3000 W (10/1000 us) | - |
