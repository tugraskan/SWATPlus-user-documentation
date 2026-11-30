# Soil

The legacy carbon diagnostics can write `hru_begsim_soil_prop.txt/.csv` and `hru_endsim_soil_prop.txt/.csv`. They use the same printed headings and write one row per soil layer per full HRU.

{% hint style="warning" %}
Both snapshots retain the column heading `carbon`, but `hru_begsim_soil_prop` reports layer organic carbon percentage (`%`) whereas `hru_endsim_soil_prop` reports total organic carbon mass (`kg C/ha`). In addition, if `print.prt` enables only the average-annual slot of `hru_cb` (e.g., `hru_cb n n n y`) with `cbn_diag_int = 1`, neither snapshot file is opened, yet the end-of-simulation caller still executes and writes headerless `hru_endsim_soil_prop` rows to unconnected Fortran units (`8384`/`8385`).
{% endhint %}

## How to produce these files

Set `carbon` to `2` in [codes.bsn](../../introduction-1/basin-1/codes.bsn/README.md) and [cbn\_diag\_int](../../introduction-1/carbon/carbon.bsn/cbn_diag_int.md) to `1` in [carbon.bsn](../../introduction-1/carbon/carbon.bsn/README.md). In [print.prt](../../introduction-1/simulation-settings/print.prt/README.md), enable named rows (`use_obj_lbls = y`)—because positional rows do not include `hru_cb`—and set at least one of the daily, monthly, or yearly columns of `hru_cb` to `y` or `l` (for example, `hru_cb n n y n`). Set `csvout` to `y` to write CSV copies alongside the TXT files. (On SWAT+ main, a lowercase `l` in `hru_cb` toggled these diagnostics; on SWAT+ dev `aa4179fe`, `cbn_diag_int = 1` controls them.) [carbon.bsn reader](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/carbon_bsn_read.f90#L47-L95), [Named print.prt row](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L408-L415), [Snapshot file opener and beginning write](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/carbon_legacy_module.f90#L468-L533).

The opener checks only daily, monthly, and yearly `hru_cb` flags (`d /= "n"`, `m /= "n"`, or `y /= "n"`). Enabling only the average-annual column (`hru_cb n n n y`) does not open `hru_begsim_soil_prop` or `hru_endsim_soil_prop`, though the end-of-simulation guard in [`command`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L531-L537) checks all four columns and still invokes [`soil_nutcarb_write_historical`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soil_nutcarb_write_historical.f90#L77-L120) for `" e"`. When opened properly:

- **Beginning snapshot (`hru_begsim_soil_prop`):** Written once during startup inside [`carbon_legacy_open`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/carbon_legacy_module.f90#L505-L533) immediately after [`soil_nutcarb_init`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/main.f90.in#L123-L129). Because it runs before `time_control`, it is unaffected by `nyskip`, `day_print`, or `int_day`.
- **Ending snapshot (`hru_endsim_soil_prop`):** Written once on the final simulation day (`time%end_sim == 1`) after the HRU loop, inside the `time%yrs > pco%nyskip` output guard ([`command.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L441), [`command.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L531-L537)). If `nyskip` skips all simulated years, `hru_endsim_soil_prop` stays header-only. Neither snapshot checks `day_print` or `int_day`, and no `_aa` time-averaged file exists.

## TXT vs. CSV layout

Both TXT (units `8386`/`8384`) and CSV (units `8387`/`8385`) files share identical column order (24 headings and 24 values per data row, one row per layer per full HRU). Both write a simulation identification line (`bsn%name, prog`) and the 24-column header from [`endsim_soil_prop_hdr`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/carbon_legacy_module.f90#L401-L427), with **no units row**. TXT files use list-directed whitespace formatting, whereas CSV files use `(*(G0.6,:,","))` for headers (preserving leading/trailing spaces inside fixed-width header fields around commas) and `(*(G0.7,:,","))` for data rows ([openers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/carbon_legacy_module.f90#L507-L528), [writers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soil_nutcarb_write_historical.f90#L82-L117)).

| Field | Description | Unit |
| --- | --- | --- |
| [freq](freq.md) | Report marker (`begsim` or `endsim`) | n/a |
| [soil_name](soil_name.md) | Soil series name | n/a |
| [soil_lyr](soil_lyr.md) | Model soil-layer index | n/a |
| [soil_depth](soil_depth.md) | Cumulative depth to the layer bottom, truncated to an integer | mm |
| [jday](jday.md) | Day of year at simulation end (`0` in beginning snapshot) | n/a |
| [mon](mon.md) | Calendar month | n/a |
| [day](day.md) | Day of month | n/a |
| [yr](yr.md) | Calendar year | n/a |
| [unit](unit.md) | Sequential HRU index | n/a |
| [gis_id](gis_id.md) | HRU GIS identifier | n/a |
| [name](name.md) | HRU object name | n/a |
| [bd](bd.md) | Bulk density | Mg/m3 |
| [awc](awc.md) | Available water capacity per unit layer thickness | mm/mm |
| [soil_k](soil_k.md) | Saturated hydraulic conductivity | mm/h |
| [carbon](carbon.md) | Beginning organic carbon percentage; ending total soil carbon mass | percent (`begsim`); kg C/ha (`endsim`) |
| [clay](clay.md) | Soil clay content | percent |
| [silt](silt.md) | Soil silt content | percent |
| [sand](sand.md) | Soil sand content | percent |
| [rock](rock.md) | Soil rock fragment content | percent |
| [alb](alb.md) | Moist soil albedo | fraction |
| [usle_k](usle_k.md) | USLE soil erodibility factor | n/a |
| [ec](ec.md) | Electrical conductivity | dS/m |
| [caco3](caco3.md) | Calcium carbonate content | percent |
| [ph](ph.md) | Soil pH | n/a |

## How the model builds the printed layers

The writer reads each full HRU's `soil(j)` profile after initialization. First, [`soil_db_read`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soil_db_read.f90#L78-L83) expands any input layer 1 shallower than 20 mm to 20 mm if there is only one layer or layer 2 is deeper than 20 mm. Without `soil_lyr_depths.sol`, [`soils_init`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soils_init.f90#L69-L131) sets model layer 1 to 10 mm, adding a layer if the first input layer is deeper than 19.5 mm and keeping the original bottom depth as layer 2. When `soil_lyr_depths.sol` exists, it also begins with a 10 mm top layer, applies configured deeper boundaries up to the profile depth, and computes 1 mm unweighted averages across each resulting interval ([custom boundaries](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soils_init.f90#L166-L226), [layer averages](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soils_init.f90#L243-L273)). Septic biozone initialization can also adjust or split layers for individual HRUs ([septic biozone setup](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soils_init.f90#L316-L348)).

Before copying profiles to HRUs, matching records in `soil_test.sol` (read only when `carbon = 2`) replace `bd`, `cbn`, `sand`, `silt`, and `clay` via depth-weighted averaging ([`soils_test_adjust`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soils_test_adjust.f90#L68-L105)). Physical initialization then applies defaults and bounds ([`soil_phys_init`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soil_phys_init.f90#L50-L85)): nonpositive `soil_k` receives hydrologic-group defaults (`50`, `20`, `5`, `2`, or `10` mm/h), `bd` is clamped (`<= 1.e-6` set to `1.3`; `> 2.0` capped at `2.0` Mg/m³), `awc` is clamped (`<= 1.e-6` set to `0.005`; `>= 0.8` capped at `0.8` mm/mm), `rock` is capped at `98%`, and `caco3` and `ph` `<= 1.e-6` default to `2.8%` and `6.5`. For sub-daily runs (`time%step > 1`), layer-1 `sand` is recalculated as `100 - clay - silt` ([`soil_phys_init`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soil_phys_init.f90#L178-L180)). Both snapshots print per-layer albedo (`soil(j)%ly(ly)%alb`), whereas the initialization floor of `0.1` applies to the separate profile scalar `sol(isol)%s%alb` ([`soil_phys_init`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soil_phys_init.f90#L51)).

During simulation, tillage and biological mixing can alter `clay`, `silt`, `sand`, and `rock` in the mixed layers ([`mgt_newtillmix_cswat1`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mgt_newtillmix_cswat1.f90#L233-L240), [`mgt_biomix`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mgt_biomix.f90#L294-L299)), whereas `bd`, `awc`, `soil_k`, `alb`, `usle_k`, `ec`, `caco3`, and `ph` remain static unless modified by calibration.

## Why the carbon values differ

The beginning snapshot prints `soil(j)%phys(ly)%cbn` in percent (`%`). During carbon pool initialization ([`soil_nutcarb_init`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soil_nutcarb_init.f90#L46-L48), [`soil_nutcarb_init`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/soil_nutcarb_init.f90#L118-L121)), the model copies `cbn` into `soil1(j)%cbn(ly)` with a `0.001%` floor and computes the initial total layer organic carbon stock without a rock-fraction adjustment:

$$C_{\text{tot,init}} = 10000 \times \Delta z \times \rho_b \times \frac{\max(\text{cbn},\, 0.001)}{100}$$

where $C_{\text{tot,init}}$ is initial total layer organic carbon (`kg C/ha`), $\Delta z$ is the unrounded model layer thickness (`mm`), $\rho_b$ is layer bulk density (`Mg/m³`), and $\text{cbn}$ is the initialized layer organic carbon content (`%`). A beginning row can therefore print `0` even when the initialized carbon stock uses the `0.001%` floor.

The ending snapshot prints `soil1(j)%tot(ly)%c` directly in `kg C/ha`. Throughout the simulation, carbon cycling ([`cbn_zhang2`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cbn_zhang2.f90#L1021-L1022)), erosion/leaching ([`nut_orgnc2`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_orgnc2.f90#L145-L179)), and tillage/biomixing update `soil1(j)%tot(ly)%c` as the sum of structural litter, metabolic litter, slow humus, passive humus, and microbial biomass carbon. Because both files use the same `carbon` heading, subtracting `begsim` from `endsim` directly mixes `%` with `kg C/ha`; printed layer-bottom depths are also truncated to integers (`int(d)`), so startup stock reconstruction requires the unrounded layer thicknesses.

## Snapshot dates

The beginning row's month, day of month, and year come from the simulation start date set in [`time_read`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_read.f90#L28-L43). Because [`carbon_legacy_open`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/carbon_legacy_module.f90#L533) writes the beginning snapshot before [`time_control`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L88-L101) assigns `time%day`, `jday` retains its module default of `0` ([`time_module`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_module.f90#L18)). The ending snapshot writes the final simulation date across all four date columns.

See [Modern HRU Soil Snapshots](../carbon/modern-hru-soil-snap.md) for the modern `hru_soil_snap_*` output family (which uses `kg C/ha` at both beginning and ending stages).
