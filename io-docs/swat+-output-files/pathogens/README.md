---
description: "HRU pathogen balance output files (hru_path_day, hru_path_mon, hru_path_yr, hru_path_aa) in SWAT+ dev"
---

# Pathogen Outputs

HRU pathogen balance outputs are `hru_path_day.txt`, `hru_path_mon.txt`, `hru_path_yr.txt`, and `hru_path_aa.txt`, plus their `.csv` counterparts when CSV output is enabled. In SWAT+ `dev` (`9ad57fee`), there are no active channel or reservoir pathogen files: [`command.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/command.f90#L586) (`!call ch_pathogen_output`) and [`command.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/command.f90#L610) (`!call res_pathogen_output`) are commented out with no corresponding routines or openers in the source tree, and the routing-unit (`rupathb_*`) and basin (`bpathb_*`) arrays declared in [`output_ls_pathogen_module.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/output_ls_pathogen_module.f90#L31-L39) are never allocated or populated.

{% hint style="info" %}
Each data row writes 18 values under an 18-heading header: seven date and HRU fields, then the 11 values of the `pathogen_balance` record in declaration order. `hru_path_aa.csv` still writes fixed-width space-separated data rows under a comma-separated header. SWAT+ dev before `bcd424a` (including `aa4179fe`) printed only 15 headings and zeroed every flux in the monthly, yearly and average-annual files.
{% endhint %}

## How to produce these files and gating

- **`print.prt` control:** File opening and writing share the `hru_wb` print flags (`pco%wb_hru%d`, `%m`, `%y`, `%a`) rather than a separate pathogen row—using label `hru_wb` when `use_obj_labels = y` ([named reader](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_print_codes_read.f90#L376-L383)), or positional row 24 of the object block when `use_obj_labels = n` ([positional reader](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_print_codes_read.f90#L97)).
- **Constituent-count mismatch (`num_tot` vs `num_paths`):** Both [`header_path.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/header_path.f90#L12-L69) and the HRU output loop in [`command.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/command.f90#L484-L487) check `cs_db%num_tot > 0` (sum of pesticides, pathogens, metals, salts, and other constituents in `constituents.cs`), whereas [`hru_output_allo.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_output_allo.f90#L89-L100) and the write loop in [`hru_pathogen_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_pathogen_output.f90#L28) use `cs_db%num_paths`. When other constituents are simulated with zero pathogens (`num_tot > 0`, `num_paths == 0`), the `hru_path_*` files are opened and logged to `files_out.out` with headers only and zero data rows.
- **Warm-up and daily print window:** All accumulation and output calls are skipped while `time%yrs <= pco%nyskip` ([warm-up gate](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/command.f90#L443-L487)). After warm-up, daily rows are printed only when `pco%day_print == "y"` (between `day_start`/`yrc_start` and `day_end`/`yrc_end`) and `pco%int_day_cur == pco%int_day` ([daily window](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/time_control.f90#L193-L207); [daily write](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_pathogen_output.f90#L33-L41)).

## Columns

| Field | Description | Unit |
| --- | --- | --- |
| [jday](jday.md) | Day of year | n/a |
| [mon](mon.md) | Month | n/a |
| [day](day.md) | Day of month | n/a |
| [yr](yr.md) | Calendar year | n/a |
| [unit](unit.md) | Sequential HRU index | n/a |
| [gis_id](gis_id.md) | GIS identifier | n/a |
| [name](name.md) | HRU name | n/a |
| [plant_kg/h](plant_kg-per-h.md) | Plant diagnostic set from the initialization record; not refreshed from current foliage | unresolved |
| [soil_kg/h](soil_kg-per-h.md) | Soil diagnostic with no identified producer; default zero | unresolved |
| [sed_kg/h](sed_kg-per-h.md) | Sediment-associated pathogen loss, updated only when `enratio > 0` (stale otherwise) | unresolved |
| [surq_kg/h](surq_kg-per-h.md) | Pathogen lost in surface runoff, capped at the surface-soil pool | unresolved |
| [latq_kg/h](latq_kg-per-h.md) | Lateral-flow component with no identified producer; default zero | unresolved |
| [perc_kg/h](perc_kg-per-h.md) | Pathogen removed from soil layer 1 by the percolation calculation | unresolved |
| [apsol_kg/h](apsol_kg-per-h.md) | Soil-application component (`apply_sol`) with no identified producer; default zero | unresolved |
| [applt_kg/h](applt_kg-per-h.md) | Plant-application component (`apply_plt`) with no identified producer; default zero | unresolved |
| [regro_kg/h](regro_kg-per-h.md) | Regrowth component with no identified producer; default zero | unresolved |
| [decay_kg/h](decay_kg-per-h.md) | Net soil and foliage die-off (`die_off`); negative values are net regrowth | unresolved |
| [wash_kg/h](wash_kg-per-h.md) | Pathogen washed from foliage to surface soil | unresolved |

The headings come from `pathb_hdr` ([header](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/output_ls_pathogen_module.f90#L41-L61)). The writer prints one row per pathogen in configured order, but includes no pathogen name or index. Repeated HRU/date identifiers alone do not distinguish pathogen species ([record declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/output_ls_pathogen_module.f90#L5-L19); [write loop](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_pathogen_output.f90#L28)).

## Units and diagnostic limits

The printed `kg/h` suffix is not a verified per-hour unit. All 11 balance declarations say `kg/ha`, while the underlying `constituent_mass%path` state is annotated `cfu` (colony-forming units). The initialization and process routines do not establish a consistent count-to-mass or area conversion for these output components. Their physical units remain unresolved; silently relabeling every column `kg/ha` would hide the conflict ([balance units](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/output_ls_pathogen_module.f90#L8); [state units](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/constituent_mass_module.f90#L81)).

The source establishes how these values relate to one another, even though it does not establish a common physical unit:

| Field | Unit evidence |
| --- | --- |
| `plant_kg/h` | Direct copy of the initial plant entry. The shared input-state declaration allows `ppm` or `cfu/m^2`, and the HRU reader and initializer apply no conversion. [Declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/constituent_mass_module.f90#L289-L295), [Reader](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/path_hru_aqu_read.f90#L41-L60), [Copy](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/pathogen_init.f90#L60-L84) |
| `surq_kg/h`, `perc_kg/h` | Both are capped at the surface-soil pool and subtracted from it directly, so they are on the soil pool's numerical basis. [Runoff](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/path_ls_runoff.f90#L22-L28), [Percolation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/path_ls_swrouting.f90#L18-L26) |
| `sed_kg/h` | Derived from the remaining soil pool, sediment yield, and HRU area. The equation uses a fixed scale factor (`0.0001`), without an input basis establishing a physical unit. [Sediment calculation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/path_ls_runoff.f90#L30-L38) |
| `decay_kg/h`, `wash_kg/h` | `die_off` combines changes in the foliage and soil pools. `wash` is transferred directly from foliage to soil. Neither operation converts between the pool bases. [Pool transfers and differences](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/path_ls_process.f90#L32-L68) |
| Unassigned diagnostics | Their zero defaults provide no independent evidence of a physical unit. [Record defaults](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/output_ls_pathogen_module.f90#L5-L19) |

The `plant` diagnostic is initialized from `path_soil_ini%plt` but is not subsequently refreshed from the evolving foliage state. No active producer exists in `9ad57fee` for `soil`, `latq`, `apply_sol`, `apply_plt`, or `regro`; these components retain their declared zero defaults. Because process routines update `cs_soil` and `cs_pl` directly, a zero or stale output diagnostic does not indicate an absent soil or foliage pathogen pool ([initialization](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/pathogen_init.f90#L71-L84); [process state](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/path_ls_process.f90#L32-L68)).

## Initialization and routing

- **Soil and foliage values at startup.** The reader loads the soil and plant entries from the configured `path_hru.ini` table directly into two arrays. The HRU resolves the named initialization record, and the initializer copies its plant entry only to the printed diagnostic while allocating the live foliage pool (`cs_pl%pl_on%path`) at zero. In the soil-layer loop, layer 1 receives the configured value and deeper layers are set to zero ([table reader](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/path_hru_aqu_read.f90#L41-L60); [name lookup](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_read.f90#L100-L106); [allocation and assignments](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/pathogen_init.f90#L54-L84)).
- **Which parameter record is used.** The daily process routines take each pathogen's own `pathogens.pth` record, `path_db(cs_db%path_num(ipath))`, matched by name from `constituents.cs` ([process routine](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/path_ls_process.f90#L32-L33); [runoff routine](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/path_ls_runoff.f90#L19-L22); [name match](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/constit_db_read.f90#L82)). SWAT+ dev before `f1fcdc5` (including `aa4179fe`) used the HRU's `soil_plant_init` record number instead, so all pathogens shared one parameter record.
- **Daily HRU diagnostics and hydrographs.** The HRU runs percolation (`path_ls_swrouting`) first, then surface runoff (`path_ls_runoff`), then the foliage and soil process (`path_ls_process`). The later process can change the pools after the runoff and percolation diagnostics have been set. The HRU hydrograph builder writes zero into its pathogen fields for surface runoff, percolation, lateral flow, tile flow, and total flow, so printed HRU diagnostics do not carry a pathogen payload downstream ([daily call order](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_control.f90#L582-L587); [component hydrographs](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_hyds.f90#L94-L148); [total hydrograph](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_hyds.f90#L176-L178)).

The sediment diagnostic is updated only inside `enratio > 0.` with no daily reset when that condition fails, so non-erosion days retain the previous day's `sed` value, and those repeated values are added into the monthly, yearly and average-annual totals ([runoff and sediment assignments](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/path_ls_runoff.f90#L22-L38)).

## Reporting periods and CSV format

- **Monthly accumulation and divisor:** Monthly accumulation (`hpathb_m = hpathb_m + hpath_bal`) runs on every simulated day after `nyskip`, regardless of `day_print`, `int_day`, or `pco%wb_hru%m`. At month-end the `//` operator divides only `plant` and `soil` by the calendar month's length (`ndays(time%mo + 1) - ndays(time%mo)`), giving monthly means; the nine flux fields stay as monthly totals. If the run begins after the first day of a month, the first monthly `plant` and `soil` mean still divides by the full month length ([daily accumulation and month divisor](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_pathogen_output.f90#L30-L45); [operators](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/output_ls_pathogen_module.f90#L77-L127)).
- **Partial-month omission:** The writer transfers each monthly record into the yearly accumulator only at calendar month-end (`time%end_mo == 1`). A final partial month (`time%end_mo == 0` on the last day) contributes to neither the yearly row nor the average-annual numerator, even when daily rows show those days ([month-end transfer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_pathogen_output.f90#L43-L64)).
- **Yearly values:** At `time%end_yr == 1`, `// 12.` divides `plant` and `soil` by `12.` even when fewer than 12 months contributed; fluxes are the sum of the monthly totals. The yearly accumulator is reset to zero after the row is written ([yearly scaling and reset](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_pathogen_output.f90#L66-L86)). SWAT+ dev before `fc3aa23` did not reset it, so each year carried the previous year's scaled values.
- **Average-annual (`_aa`) divisor:** At `time%end_sim == 1`, `hpathb_a` (the sum of the yearly records) is divided with `/` (`hruout_pathbal_div`, all 11 fields) by `time%yrs_prt`—accumulated printed days divided by `365. + num_leap / (nbyr - pco%nyskip)`—which includes any final partial month's days even though `hpathb_y` excluded that partial month ([annual accumulation and `_aa` write](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_pathogen_output.f90#L66-L96); [printed-year divisor](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/time_control.f90#L146-L189)).

### TXT vs CSV format comparison

Neither `.txt` nor `.csv` writes a separate units row; both begin with a one-line `bsn%name, prog` title followed by the 18-column `pathb_hdr` header ([opener](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/header_path.f90#L12-L69); [writers](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_pathogen_output.f90#L35-L94)).

| File variant | Title & header | Data row delimiter & format | Header / data columns |
| --- | --- | --- | --- |
| `hru_path_{day,mon,yr,aa}.txt` | List-directed space-delimited | Fixed-width space-delimited (`format 100`: `4i6,2i8,2x,a,11e12.3`) | `18` / `18` |
| `hru_path_{day,mon,yr}.csv` | Comma-delimited (`'(*(G0.6,:","))'`) | Comma-delimited (`'(*(G0.6,:","))'`) | `18` / `18` |
| `hru_path_aa.csv` | Comma-delimited (`'(*(G0.6,:","))'`) | Fixed-width space-delimited (`format 100`, not comma-separated) | `18` / `18` |

Pathogen hydrograph streams use `hydin_paths_*` and `hydout_paths_*`. Those constituent-stream reports remain documented with the other [Hydrologic Constituent Streams](../hydrologic-constituent-streams/README.md); this HRU review does not validate those separate writers.
