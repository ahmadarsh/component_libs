# 0402 ferrite beads

[FB_IMP_FREQ](FB_IMP_FREQ.kicad_sym) uses KiCad's `Device:FerriteBead` symbol with the standard `Inductor_SMD:L_0402_1005Metric` footprint. Both pins are on the 50 mil grid. Search by symbol ID, value, or manufacturer part number. The value format is `IMP_FREQ_MHZ`. For example, Murata's BLM15EG221SH1D is `220R_100_MHZ` and its symbol ID is `FB_220R_100_MHZ`.

The selection reaches 2.2 k? at 100 MHz and 5 k? at 1000 MHz. The 50 ? TE part is listed but DigiKey reports it is not kept in stock. The 5 k? part has 220 ? at 100 MHz. Current ratings depend on temperature. Murata specifies 700 mA at 85 ?C and 500 mA at 125 ?C for BLM15EG221SH1D. Stock fields record available distributor snapshots reviewed on 2026-12-08. [Murata reference specification](https://www.murata.com/products/productdata/8799740887070/QNFA9136.pdf), [TDK chip bead selection guide](https://product.tdk.com/en/products/selectionguide/beads.html).

| Value | Z (?) | Frequency (MHz) | Z at 100 MHz (?) for GHz entries | Rated current (mA) | Max DCR (?) | Manufacturer PN | Distributor |
|---|---:|---:|---:|---:|---:|---|---|
| `50R_100_MHZ` | 50 | 100 | - | 600 | 0.15 | [1-2176742-1](https://www.digikey.com/en/products/detail/te-connectivity-passive-product/1-2176742-1/25589537) | [Listing](https://www.digikey.com/en/products/detail/te-connectivity-passive-product/1-2176742-1/25589537) |
| `56R_100_MHZ` | 56 | 100 | - | 100 | 0.70 | [MMZ1005F560CT000](https://product.tdk.com/en/search/emc/emc/beads/info?part_no=MMZ1005F560CT000) | [Listing](https://www.digikey.com/en/products?keywords=MMZ1005F560CT000) |
| `60R_100_MHZ` | 60 | 100 | - | 2500 | 0.032 | [BLM15PX600SN1D](https://www.lcsc.com/product-detail/C160976.html) | [Listing](https://www.lcsc.com/product-detail/C160976.html) |
| `68R_100_MHZ` | 68 | 100 | - | 400 | 0.38 | [MMZ1005D680CT000](https://product.tdk.com/en/search/emc/emc/beads/info?part_no=MMZ1005D680CT000) | [Listing](https://www.digikey.com/en/products?keywords=MMZ1005D680CT000) |
| `70R_100_MHZ` | 70 | 100 | - | 600 | 0.15 | [BLM15AG700SN1D](https://www.lcsc.com/product-detail/C85814.html) | [Listing](https://www.lcsc.com/product-detail/C85814.html) |
| `75R_100_MHZ` | 75 | 100 | - | 300 | 0.20 | [BLM15BD750SN1D](https://www.digikey.com/en/products/base-product/murata-electronics/490/BLM15BD/178191) | [Listing](https://www.digikey.com/en/products/base-product/murata-electronics/490/BLM15BD/178191) |
| `80R_100_MHZ` | 80 | 100 | - | 1500 | 0.070 | [BLM15PD800SN1D](https://www.lcsc.com/product-detail/C237347.html) | [Listing](https://www.lcsc.com/product-detail/C237347.html) |
| `100R_100_MHZ` | 100 | 100 | - | 900 | 0.20 | [CBW100505U101T](https://www.lcsc.com/product-detail/C124089.html) | [Listing](https://www.lcsc.com/product-detail/C124089.html) |
| `120R_100_MHZ` | 120 | 100 | - | 1500 | 0.095 | [BLM15EG121SH1D](https://www.murata.com/products/productdata/8799740887070/QNFA9136.pdf) | [Listing](https://www.murata.com/products/productdata/8799740887070/QNFA9136.pdf) |
| `150R_100_MHZ` | 150 | 100 | - | 200 | 1.30 | [MMZ1005AFZ151VT000](https://product.tdk.com/en/search/emc/emc/beads/info?part_no=MMZ1005AFZ151VT000) | [Listing](https://www.digikey.com/en/products?keywords=MMZ1005AFZ151VT000) |
| `180R_100_MHZ` | 180 | 100 | - | 1500 | 0.09 | [BLM15PX181SN1D](https://www.digikey.com/en/products/detail/murata-electronics/BLM15PX181SN1D/4421096) | [Listing](https://www.digikey.com/en/products/detail/murata-electronics/BLM15PX181SN1D/4421096) |
| `220R_100_MHZ` | 220 | 100 | - | 700 | 0.28 | [BLM15EG221SH1D](https://www.murata.com/products/productdata/8799740887070/QNFA9136.pdf) | [Listing](https://www.digikey.com/en/products/detail/murata-electronics/BLM15EG221SH1D/7798417) |
| `240R_100_MHZ` | 240 | 100 | - | 400 | 0.28 | [MMZ1005S241CT000](https://product.tdk.com/en/search/emc/emc/beads/info?part_no=MMZ1005S241CT000) | [Listing](https://www.lcsc.com/product-detail/C87549.html) |
| `300R_100_MHZ` | 300 | 100 | - | 400 | 0.40 | [CBW100505U301T](https://www.lcsc.com/product-detail/C124086.html) | [Listing](https://www.lcsc.com/product-detail/C124086.html) |
| `330R_100_MHZ` | 330 | 100 | - | 1200 | 0.15 | [BLM15PX331SN1D](https://www.lcsc.com/product-detail/C160975.html) | [Listing](https://www.lcsc.com/product-detail/C160975.html) |
| `470R_100_MHZ` | 470 | 100 | - | 1000 | 0.20 | [BLM15PX471SN1D](https://www.murata.com/en-us/products/emc/emifil/overview/lineup/bl/lineup/chip-ferrite-beads) | [Listing](https://www.murata.com/en-us/products/emc/emifil/overview/lineup/bl/lineup/chip-ferrite-beads) |
| `600R_100_MHZ` | 600 | 100 | - | 900 | 0.23 | [BLM15PX601SN1D](https://www.digikey.com/en/products/detail/murata-electronics/BLM15PX601SN1D/4421102) | [Listing](https://www.digikey.com/en/products/detail/murata-electronics/BLM15PX601SN1D/4421102) |
| `1K_100_MHZ` | 1000 | 100 | - | 350 | 0.49 | [BLM15AX102SN1D](https://www.lcsc.com/product-detail/C85815.html) | [Listing](https://www.lcsc.com/product-detail/C85815.html) |
| `1K5_100_MHZ` | 1500 | 100 | - | 190 | 1.00 | [BLM15BD152SN1D](https://www.digikey.com/en/products/base-product/murata-electronics/490/BLM15BD/178191) | [Listing](https://www.digikey.com/en/products/base-product/murata-electronics/490/BLM15BD/178191) |
| `1K8_100_MHZ` | 1800 | 100 | - | 250 | 0.90 | [BLM15BX182SN1D](https://www.digikey.com/en/products/detail/murata-electronics/BLM15BX182SN1D/4421090) | [Listing](https://www.digikey.com/en/products/detail/murata-electronics/BLM15BX182SN1D/4421090) |
| `2K2_100_MHZ` | 2200 | 100 | - | 150 | 2.2 | [MMZ1005A222ETD25](https://product.tdk.com/en/search/emc/emc/beads/info?part_no=MMZ1005A222ETD25) | [Listing](https://www.digikey.com/en/products?keywords=MMZ1005A222ETD25) |
| `2K3_1000_MHZ` | 2300 | 1000 | 1500 | 230 | 1.6 | [MMZ1005A152ETD25](https://product.tdk.com/en/search/emc/emc/beads/info?part_no=MMZ1005A152ETD25) | [Listing](https://www.digikey.com/en/products?keywords=MMZ1005A152ETD25) |
| `2K7_1000_MHZ` | 2700 | 1000 | 1800 | 200 | 2.1 | [MMZ1005A182ETD25](https://product.tdk.com/en/search/emc/emc/beads/info?part_no=MMZ1005A182ETD25) | [Listing](https://www.digikey.com/en/products?keywords=MMZ1005A182ETD25) |
| `3K_1000_MHZ` | 3000 | 1000 | 2200 | 150 | 2.2 | [MMZ1005A222ETD25](https://product.tdk.com/en/search/emc/emc/beads/info?part_no=MMZ1005A222ETD25) | [Listing](https://www.digikey.com/en/products?keywords=MMZ1005A222ETD25) |
| `3K2_1000_MHZ` | 3200 | 1000 | 180 | 200 | 1.6 | [MMZ1005F181ETD25](https://product.tdk.com/en/search/emc/emc/beads/info?part_no=MMZ1005F181ETD25) | [Listing](https://www.digikey.com/en/products?keywords=MMZ1005F181ETD25) |
| `5K_1000_MHZ` | 5000 | 1000 | 220 | 150 | 2.3 | [MMZ1005F221ET000](https://product.tdk.com/en/search/emc/emc/beads/info?part_no=MMZ1005F221ET000) | [Listing](https://www.digikey.com/en/products/detail/tdk/MMZ1005F221ET000/7392934) |

Symbol geometry from [KiCad Libraries](https://gitlab.com/kicad/libraries/kicad-symbols) under [CC BY-SA 4.0 with the KiCad library exception](https://www.kicad.org/libraries/license/).
