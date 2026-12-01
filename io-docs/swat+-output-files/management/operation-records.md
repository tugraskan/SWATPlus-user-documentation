# Management operation records

All of these records share `mgt_out.txt`. See [Management](README.md) for the print setting and the file's nominal 21-column header. The first six write-list values are the HRU, year, month, day, operation-specific name or option, and operation label. Because list-directed formatting separates values with spaces, labels that contain spaces (such as `WATER ALLO`, `PADDY IRRIGATION`, `IMPOUND OFF`, `IMPOUND ON`, and `RESET WEIR HEIGHT (m)`) split into extra whitespace-delimited tokens. The counts below refer to scalars in the Fortran write list, with a whole residue record expanded to four values. [File opener](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_mgt.f90#L8-L14), [Decision-table actions](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/actions.f90#L155-L159), [Scheduled actions](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mgt_sched.f90#L112-L115), [Water allocation irrigation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wallo_pou_deliv.f90#L83-L87), [Manure allocation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mallo_control.f90#L69-L74)

## Rows with the full state prefix

The first 13 values follow the nominal header. The table lists the remaining values in order, starting at `op_var`. A dash means the writer ends the row at the state prefix. [Decision-table writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/actions.f90#L378-L391), [Scheduled writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mgt_sched.f90#L353-L355)

| Operation and path | Values | After the state prefix, in order |
| --- | ---: | --- |
| `IRRIGATE`, standard decision-table irrigation or water allocation (`WATER ALLO`) | 14 | Applied irrigation (mm) |
| `IRRIGATE`, scheduled irrigation | 15 | Applied irrigation, irrigation runoff (mm) |
| `IRRIG_trn` | 14 | Requested irrigation amount from `irr.ops` (mm) |
| `FERT`, `FERT-WET`, `MANURE`, `MANU` | 19 | Applied fertilizer or manure, nitrate N, ammoniacal N, organic N, soluble P, organic P (kg/ha) |
| `PEST` | 14 | Applied pesticide (kg/ha) |
| `TILLAGE` | 14 | Mixing efficiency (fraction) |
| `PLANT`, `TRANSPLANT`, `PLANT_ALREADY_GROWING` | 15 | Current leaf area index, potential leaf area index |
| `HARVEST`, `KILL`, `HARV/KILL` | 19 | Yield value (kg/ha), then accumulated nitrogen, phosphorus, temperature, water, and aeration stress |
| `GRAZE`, scheduled | 15 | Configured daily biomass removal and manure deposition (kg/ha/day) |
| `CNUP`, decision table | 15 | Previous curve number, updated curve number |
| `CNUP`, scheduled | 15 | Operation input `op3`, updated curve number |
| `DRAIN_CONTROL` | 14 | Controlled drain depth (mm) |
| `BEGIN_PADDY_IRRIGATION`, scheduled command | 15 | Raw schedule fields `op3`, `op4` |
| `BURN`, `STREET_SWEEP` | 13 | — |

For fertilizer rows, the five nutrient values occupy `var1` through `var5`. For harvest and kill rows, those same positions hold the five stress sums. The writers leave `var6` and `var7` unwritten on these rows. Decision-table `KILL` uses the local `yield` variable, while scheduled `KILL` writes `pl_yield%m`. [Fertilizer writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/actions.f90#L378-L391), [Decision-table kill writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/actions.f90#L616-L622), [Scheduled kill writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mgt_sched.f90#L254-L258), [Stress declarations](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/plant_module.f90#L80-L84)

Source-reading caveats for full-prefix rows at `aa4179fe`:

- **Planting and soil water:** The decision-table planting branch logs both `PLANT` and `TRANSPLANT` for one event (even when `mgt_transplant` is skipped) and reads `soil(ihru)%sw` instead of `soil(j)%sw` ([`actions.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/actions.f90#L478-L499)).
- **Irrigation demand and water allocation:** Decision-table `IRRIG_trn` reads `irrop_db(irrop)%amt_mm` without assigning `irrop` in the `else` branch ([`actions.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/actions.f90#L160-L167)), and [`wallo_pou_deliv`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wallo_pou_deliv.f90#L47-L94) calls `actions` before checking available water or writing `WATER ALLO` / `IRRIGATE`.
- **Fertilizer, manure, and grazing:** Decision-table `fertilize` and `manure` write `mgt%op_char` rather than the action's fertilizer or manure name ([`actions.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/actions.f90#L378-L416)); decision-table `graze` logging is commented out ([`actions.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/actions.f90#L784-L788)); and manure-allocation `MANU` logging tests `frt_kg > bal_d%stor` before setting `isrc` or `frt_kg`, while writing `j` and `ipl` instead of `ihru` ([`mallo_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mallo_control.f90#L51-L75)).
- **Drainage control and burn:** Both `DRAIN_CONTROL` writers leave their fifth-column identifier unset (`idtill = 0` in [`actions.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/actions.f90#L902), `idp = 0` in [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mgt_sched.f90#L503)), and scheduled `DRAIN_CONTROL` indexes plant state and biomass by HRU number `j`. Scheduled `burn` emits one row per plant in the community ([`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mgt_sched.f90#L471-L475)).

## Abbreviated and expanded rows

| Operation and path | Values | What follows the first six values |
| --- | ---: | --- |
| `IMPOUND OFF`, `IMPOUND ON`, `PUDDLE` | 6 | Nothing |
| `PADDY IRRIGATION`, decision-table ponding | 7 | Applied irrigation (mm) |
| `BEGIN/ADJUST PADDY IRRIGATION`, `STOP PADDY IRRIGATION` | 7 | Maximum ponding depth (mm) |
| `RESET WEIR HEIGHT (m)` | 7 | Wetland weir height (m) |
| `IRRIGATE`, alternate decision-table branch | 17 | State values through plant biomass, then residue mass, C, N, and P, soil nitrate, soil soluble P, and applied irrigation |

The seventh value in a short paddy or weir record appears where the header lists `phubase`. Scheduled `irrp` emits both a 7-value `BEGIN/ADJUST PADDY IRRIGATION` or `STOP PADDY IRRIGATION` row and an unconditional 15-value `BEGIN_PADDY_IRRIGATION` row on the same event. For a decision-table reservoir weir action, the routine changes `res_ob(j)%weir_hgt` but the log still reads `wet_ob(j)%weir_hgt`. In the 17-value irrigation row, the last three positions are soil nitrate under `var1`, soil soluble P under `var2`, and applied irrigation under `var3`. [Short and expanded irrigation writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/actions.f90#L347-L357), [Weir action](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/actions.f90#L939-L956), [Scheduled paddy actions](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mgt_sched.f90#L542-L569), [Residue component order](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/organic_mineral_mass_module.f90#L7-L12)

[Back to Management](README.md).
