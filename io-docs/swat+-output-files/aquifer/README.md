---
description: "Daily, monthly, yearly, and average-annual aquifer water, storage, and nutrient output files in SWAT+ dev (aa4179fe)."
---

# Aquifer

Aquifer outputs report 1-D groundwater storage, water-table depth, water exchanges, and nutrient transport for individual aquifers (`aquifer_*`) and basin-weighted aggregates (`basin_aqu_*`). Constituent-specific aquifer reports are documented separately under [Salt Outputs](../salt-outputs/README.md) (`aquifer_salt_*`), [Conservative Constituents](../conservative-constituents/README.md) (`aquifer_cs_*`), and [Pesticides](../pesticides/README.md) (`aquifer_pest_*`, `basin_aqu_pest_*`).

## Output files and `print.prt` gating

In [print.prt](../../introduction-1/simulation-settings/print.prt/README.md), individual aquifer and basin outputs are controlled independently by `pco%aqu` and `pco%aqu_bsn` ([print reader](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L58-L59)):

- **Row selection (`use_obj_labels`):** With `use_obj_labels = y`, use row label `aquifer` for individual aquifers and `basin_aqu` for basin aggregates ([named basin row](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L207-L214), [named object row](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L553-L560)). With `use_obj_labels = n`, `basin_aqu` is the 5th row of the basin block and `aquifer` is the 3rd row of the object block (after `channel` and `channel_sd`) ([positional rows](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L122-L123)). Note that `region_aqu` (`pco%aqu_reg`) is also parsed ([region row](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L279-L286)), but `region_aquifer_output` is commented out in SWAT+ dev (`aa4179fe`) and writes no files ([commented region call](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L645)).
- **Files opened:** Enable `d`, `m`, `y`, or `a` (`y`) for daily (`_day`), monthly (`_mon`), yearly (`_yr`), and average-annual (`_aa`) files, and set `csvout = y` to also open `.csv` counterparts ([individual headers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_aquifer.f90#L11-L77), [basin headers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_write.f90#L59-L117)):
  - Individual aquifers: `aquifer_day.txt`/`.csv`, `aquifer_mon.txt`/`.csv`, `aquifer_yr.txt`/`.csv`, `aquifer_aa.txt`/`.csv` (opened only when `sp_ob%aqu > 0`).
  - Basin aggregates: `basin_aqu_day.txt`/`.csv`, `basin_aqu_mon.txt`/`.csv`, `basin_aqu_yr.txt`/`.csv`, `basin_aqu_aa.txt`/`.csv` (opened unconditionally whenever `pco%aqu_bsn` flags are `"y"`).
- **Warm-up and daily window (`nyskip`, `day_print`, `int_day`):** Both [`aquifer_output`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_output.f90#L1-L75) and [`basin_aquifer_output`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_aquifer_output.f90#L1-L84) run only when `time%yrs > pco%nyskip` ([dispatch guard](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L441)), so skipped warm-up years neither print nor accumulate. Daily printing (`_day`) additionally requires `pco%day_print == "y"` and `pco%int_day_cur == pco%int_day` ([daily window](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L193-L207)), while monthly, yearly, and average-annual sums accumulate on every post-warmup day.
- **Basin dispatch and `gwflow` interaction:** `command` calls `basin_aquifer_output` only when `db_mx%aqu_elem > 0` (`!if (sp_ob%aqu > 0)` is commented out) ([basin dispatch](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L635-L636)). Consequently, if `db_mx%aqu_elem == 0`, `basin_aqu_*` files are header-only even when `sp_ob%aqu > 0`; conversely, if `db_mx%aqu_elem > 0` while `sp_ob%aqu == 0`, `basin_aqu_*` rows are all zeros. When `bsn_cc%gwflow == 1` with `chancell.gw`, `basin_read_objs` sets `sp_ob%aqu = 0` ([gwflow override](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_read_objs.f90#L70-L79)), disabling individual 1-D aquifer files.

## Columns

| Field | Description | Unit |
| --- | --- | --- |
| [jday](jday.md) | Day of year | n/a |
| [mon](mon.md) | Month | n/a |
| [day](day.md) | Day of month | n/a |
| [yr](yr.md) | Calendar year | n/a |
| [unit](unit.md) | Aquifer identifier; `1` for basin output | n/a |
| [gis_id](gis_id.md) | GIS identifier; `1` for basin output | n/a |
| [name](name.md) | Aquifer name or basin name | n/a |
| [flo](flo.md) | Groundwater flow leaving the aquifer | mm |
| [dep_wt](dep_wt.md) | Depth from the ground surface to the water table | m |
| [stor](stor.md) | Water stored in the aquifer | mm |
| [rchrg](rchrg.md) | Recharge entering the aquifer | mm |
| [seep](seep.md) | Seepage leaving the bottom of the aquifer | mm |
| [revap](revap.md) | Groundwater used for evaporation and plant uptake | mm |
| [no3_st](no3_st.md) | Nitrate nitrogen stored in the aquifer | kg N/ha |
| [minp](minp.md) | Calculated soluble-phosphorus load assigned to outflow by the 1-D controller | kg P in that calculation; see caveats |
| [orgn](orgn.md) | Aquifer carbon percentage under a mismatched nitrogen heading | percent |
| [orgp](orgp.md) | Organic-nitrogen component under a mismatched phosphorus heading (always `0`) | unresolved source unit |
| [no3_rchg](no3_rchg.md) | Nitrate nitrogen entering with recharge | kg N/ha |
| [no3_loss](no3_loss.md) | Nitrate removed by the first-order aquifer loss calculation | kg N/ha convention; see caveats |
| [no3_lat](no3_lat.md) | Nitrate nitrogen leaving with groundwater discharge | kg N/ha |
| [no3_seep](no3_seep.md) | Nitrate nitrogen leaving with seepage | kg N/ha |
| [flo_cha](flo_cha.md) | Groundwater flow routed to channels | mm |
| [flo_res](flo_res.md) | Groundwater flow routed to reservoirs | mm |
| [flo_ls](flo_ls.md) | Groundwater flow assigned to receiving aquifer objects | mm |

{% hint style="warning" %}
In SWAT+ dev (`aa4179fe`), the columns headed `orgn` and `orgp` do not match the derived-type fields written in those positions ([type definition](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L46-L47), [header strings](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L122-L123)). Position 16 (`orgn`, unit `kg/ha_N`) actually prints static `aqu_d%cbn` (organic carbon in percent), and position 17 (`orgp`, unit `kg/ha_P`) prints `aqu_d%orgn`, which has conflicting unit comments and is never assigned in the codebase, so the `orgp` column always outputs `0.000`.
{% endhint %}

## TXT vs CSV parity and layout

All individual and basin files use the same 3-line preamble (`bsn%name, prog`; 24-column `aqu_hdr`; `aqu_hdr_units`) and 24-column data rows (7 identifier/date columns and 17 numeric fields) ([header definition](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L106-L160)):

- **TXT units-row mismatch:** In `aqu_hdr_units`, the first 7 fields are blank spaces. List-directed output in `.txt` files (`write (*,*) aqu_hdr_units`) emits only **17** whitespace-delimited unit tokens under the **24** header and data columns (confirmed by `aa4179fe` `Osu_1hru` runs), whereas `.csv` files write `(*(G0.6,:,","))` and preserve 7 empty leading comma-separated fields (`24` total).
- **Numeric and identifier formatting:** Individual `.txt` rows use `format (4i6,2i8,2x,a,20f15.3)` (3 trailing `f15.3` slots unused) ([individual format](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_output.f90#L72-L73)). Basin `.txt` daily and monthly rows use `format (4i6,a,2x,a,2x,a16,17f15.3)`, whereas yearly and average-annual rows use `format (4i6,2x,2a,2x,a16,17f15.3)` (printing `"       1"` and `"     1"` adjacent without an intervening separator) ([basin format](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_aquifer_output.f90#L80-L82)). All `.csv` data rows use `(*(G0.6,:","))` (6 significant digits for reals).

## Period and spatial treatment

Daily rows contain the current day's values. Monthly and yearly fluxes accumulate over the period; the three state fields `stor`, `dep_wt`, and `no3_st` instead use these rules ([individual accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_output.f90#L30-L68), [basin accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_aquifer_output.f90#L37-L75)):

- **Monthly:** Daily sums divided by the calendar month's day count (`ndays(time%mo + 1) - ndays(time%mo)`).
- **Yearly:** Monthly means summed and divided by `12.`, giving equal weight to months rather than days.
- **Average annual (`_aa`):** Yearly means or totals summed at `time%end_yr == 1` and divided at `time%end_sim == 1` by `time%yrs_prt`, where `time%yrs_prt` equals total printed days divided by `365. + num_leap / real(nbyr - nyskip)` ([annual divisor](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L146-L189)).

Both writers transfer monthly accumulators to yearly totals only when `time%end_mo == 1`. If a simulation ends mid-month (`time%end_mo == 0` on the final day), that final partial month is omitted from `_mon`, `_yr`, and `_aa`, while `_yr` state averages still divide by `12.` and `_aa` still divides by `time%yrs_prt` (confirmed on `Osu_1hru` partial-year run).

The two other constituent fields, `minp` and the unpopulated `orgn` component printed under `orgp`, are summed over days rather than averaged as storage. Carbon printed under `orgn` is copied through the `+`, `/`, and `*` operators without summation or division ([operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L175-L242)).

Basin aggregation weights each aquifer by `aqu_prm(iaq)%area_ha / bsn%area_tot_ha` ([aggregation loop](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_aquifer_output.f90#L17-L22)). Because the denominator is the full basin area rather than the sum of aquifer areas, this is not necessarily a normalized mean over aquifers alone. Carbon (`cbn`, printed under `orgn`) is an exception: `aqu_mult` leaves it unscaled and `aqu_add` assigns the right operand (`aqo3%cbn = aqo2%cbn`), so basin output reports the last aquifer's `cbn` value regardless of its area weight ([addition](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L184), [multiplication](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L230)).

## Calculation and unit caveats

- **`minp` units, source flow, and duplicate assignment:** `aqu_1d_control` computes `aqu_d(iaq)%minp = ob(icmd)%hin%flo * aqu_dat(iaq)%minp / 1000.` twice (lines 174 and 274) and assigns it to `ob(icmd)%hd(1)%solp` ([1-D assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L173-L175), [duplicate assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L273-L275)). Multiplying incoming water volume (`m3`) by concentration (`mg/L`) and dividing by `1000` yields `kg P` (whole-aquifer mass) using incoming rather than outgoing flow, contradicting both the `kg/ha_P` unit header and the storage comment. Basin weighting (`area_ha / bsn%area_tot_ha`) is then applied to this whole-aquifer mass.
- **`no3_st` initialization unit mismatch:** `aqu_initial` initializes `no3_st` from `10 * flo * area_ha * no3 / 1000`, producing whole-aquifer `kg` from initial baseflow (`flo`) rather than `kg N/ha` from aquifer storage, whereas `aqu_1d_control` adds recharge divided by `area_ha` and treats `no3_st` as `kg N/ha` ([initialization](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_initial.f90#L175-L176), [daily calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L138-L171)).
- **Water-allocation unit and ordering mismatches:** Canal seepage adds `fr_aqu * canal_om_stor%flo` (`m3`) and `%no3` (`kg`) directly to `aqu_d%stor` (`mm`) and `no3_st` (`kg/ha`) without area conversion ([canal additions](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wallo_canal.f90#L42-L45)). Aquifer withdrawal reduces `stor`, `no3_st`, and `minp` by `(1 - rto)` before computing `outflo_om` from the post-reduction values and multiplying `minp` by `area_ha` ([withdrawal](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wallo_withdraw.f90#L112-L124)).
- **`dep_wt` vs `stor` timing:** `dep_wt` is computed after recharge and any `wallo_control` withdrawal, before subtracting daily `flo`, `seep`, and `revap` from `stor` ([update sequence](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L98-L136)). Printed `dep_wt` therefore reflects pre-outflow storage rather than end-of-day `stor`.
- **Routing outflow diagnostic (`flo_ls`):** `flo_cha`, `flo_res`, and `flo_ls` accumulate only outgoing connections with hydrograph type `tot`. They match receiver types `cha`/`sdc`, `res`, and `aqu`, respectively; despite its name, `flo_ls` counts flow to other aquifers, not HRUs or routing units ([routing diagnostics](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L382-L400)).

Runtime checks (`Osu_1hru`, `aa4179fe`) confirm the 24-column `.csv` vs 17-token `.txt` units-row mismatch, partial-month omission, `/ time%yrs_prt` annualization, and 4 always-zero columns; the unit-mixing, initialization-index, and water-allocation behaviors above are from source reading.

## Initialization and water allocation

- **Initial storage uses the parameter-record index for depth:** `aqu_initial` assigns `aqu_d(iaq)%dep_wt = aqu_dat(iaq)%dep_wt`, then computes `aqu_d(iaq)%stor` using `aqu_d(iaqdb)%dep_wt`, where `iaqdb = ob(iob)%props` is the database record index rather than object index `iaq` ([allocations](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_initial.f90#L21-L27), [storage assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_initial.f90#L162-L174)). When `iaqdb /= iaq`, initial storage reads another aquifer's depth, `0.`, or out-of-bounds memory. By contrast, `sp_yld` calibration recalculates `stor` using `aqu_d(ielem)%dep_wt` ([specific-yield calibration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cal_parm_select.f90#L976-L980)).
- **Withdrawal uses storage after reduction:** For clamped withdrawal fraction `rto`, the `aqu` branch in `wallo_withdraw` scales `stor`, `no3_st`, and `minp` by `(1 - rto)` first and then sets `outflo_om` using `rto * aqu_d(j)%...`, delivering `rto * (1 - rto)` of the pre-withdrawal state (`0` when `rto = 1`) ([withdrawal branch](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wallo_withdraw.f90#L112-L124), [1-D update order](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L98-L107)).
- **Canal seepage bypasses `rchrg`:** `wallo_canal` adds seepage directly to `stor`, `no3_st`, and `minp` without updating `rchrg`, which comes solely from `ob(icmd)%hin%flo` ([canal writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wallo_canal.f90#L38-L49), [recharge calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L77-L98)).

## Calibration and reported values

Startup calls `proc_aqu` (populating `aqu_dat` and initial `aqu_d`) before `proc_cal` applies `calibration.cal` changes ([startup order](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/main.f90.in#L71-L73), [calibration setup](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/main.f90.in#L117-L121), [aquifer initialization](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/proc_aqu.f90#L9-L12), [parameter-change dispatch](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/proc_cal.f90#L13-L20)).

| Calibration name | Effect on the aquifer and its output |
| --- | --- |
| `flo_init_mm`, `dep_wt_init`, `cbn_init` | Modify `aqu_dat` only; live starting `aqu_d%flo`, `dep_wt`, and `cbn` (printed under `orgn`) were already copied and are not refreshed. |
| `dep_bot` | Updates `aqu_dat%dep_bot` used in daily `dep_wt`; changing it alone leaves initial `stor` unchanged. |
| `sp_yld` | Recalculates live `aqu_d%stor` immediately using current `aqu_dat%dep_bot` and live `aqu_d%dep_wt`. |
| `alpha`, `flo_min` | `alpha` updates `aqu_prm%alpha_e = exp(-alpha)`; `flo_min` sets the water-table depth threshold for baseflow (`dep_wt <= flo_min`). |
| `deep_seep` | Updates `aqu_dat%seep` used in daily `seep` (`rchrg * seep`, capped at `stor`). |
| `revap_co`, `revap_min` | Update the PET multiplier and depth threshold for `revap` (`dep_wt < revap_min`). |
| `no3_init`, `hlife_n` | `no3_init` recalculates `aqu_d%no3_st` from current `flo` and `area_ha` (retaining the `kg` vs `kg/ha` mismatch); `hlife_n` updates `aqu_prm%nloss` for `no3_loss`. |
| `minp_init` | Updates `aqu_dat%minp` used daily to compute `aqu_d%minp` from incoming water volume. |
| `bf_max` | Scales 2-D channel distribution when `db_mx%aqu2d > 0`; does not cap daily `flo`. |
| `flo_dist` | Updates `aqu_dat%flo_dist`; unused by `aqu_1d_control`. |

[All 15 aquifer calibration branches](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cal_parm_select.f90#L928-L993) · [Calibration record order](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cal_conditions.f90#L48-L57) · [Initial state copies](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_initial.f90#L164-L178) · [Daily water and nutrient calculations](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L106-L175) · [Channel distribution](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L282-L304)
