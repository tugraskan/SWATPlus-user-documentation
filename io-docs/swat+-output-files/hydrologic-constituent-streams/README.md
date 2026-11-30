# Hydrologic Constituent Streams

{% hint style="warning" %}
In SWAT+ `dev` (`aa4179fe`), **none** of the 64 `hydin_*` or `hydout_*` constituent files are produced. [`header_cs.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_cs.f90#L1-L458) is never called in [`proc_open.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/proc_open.f90#L1-L33), the incoming writer call is commented out in [`command.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L626-L627) (`!call hcsin_output  gives allocate error`), and [`hcsout_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hcsout_output.f90#L1-L222) has no call site. Even if enabled, the dormant routines have header/data column mismatches, unallocated salt headings, and broken period accumulation. Active water/sediment/nutrient hydrograph reports are documented under [Hydrographs](../hydrographs/README.md), and `hydcon.out` / `hydcon.csv` connectivity diagnostics are documented under [Debugging Outputs](../debugging-outputs.md).
{% endhint %}

The `hydin_*` and `hydout_*` constituent layouts below come from dormant routines in SWAT+ `dev` (`aa4179fe`). The active [`hydin_output`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L626-L627) call handles only the separate [water hydrograph reports](../hydrographs/README.md). [Startup openers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/proc_open.f90#L1-L33)

## Activation, `print.prt` gating, and TXT vs CSV format

The dormant opener defines four constituent groups (`pests`, `paths`, `metals`, and `salts`), four intervals (`day`, `mon`, `yr`, and `aa`), and TXT (`2708`–`2723`, `2740`–`2755`) and CSV (`2724`–`2739`, `2756`–`2771`) variants for both directions. It does **not** define output files for conservative constituents (`cs_db%num_cs`). Opening and writing are gated by:

- **Interval flags:** `d`, `m`, `y`, and `a` on the `hyd` row of [`print.prt`](../../introduction-1/simulation-settings/print.prt/README.md) (`pco%hyd`, read positionally or by `hyd` label in [`basin_print_codes_read.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L131) and [`#L577-L584`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L577-L584)).
- **CSV switch:** `csvout = y` (`pco%csvout`) opens the `.csv` companions.
- **Constituent counts:** positive counts in [`constituents.cs`](../../introduction-1/constituents/constituents.cs.md) (`cs_db%num_pests > 0`, `cs_db%num_paths > 0`, `cs_db%num_metals > 0`, `cs_db%num_salts > 0`) read by [`constit_db_read.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/constit_db_read.f90#L36-L65).
- **Warm-up and print windows:** the commented `hcsin_output` call sits inside `time%yrs > pco%nyskip` ([`command.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L441)); daily prints additionally require `pco%day_print == "y"` and `pco%int_day_cur == pco%int_day` ([`time_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L193-L207)).
- **TXT vs CSV formatting:** both `.txt` and `.csv` openers write a 2-line preamble (`bsn%name, prog` followed by list-directed `write (unit,*)` headings, with **no units row**). Consequently, `.csv` headers are space-delimited rather than comma-delimited, whereas `.csv` data writes use `'(*(G0.6,:","))'` (comma-delimited with a trailing comma after the last value). Six outgoing CSV files (`hydout_{pests,paths,metals,salts}_day.csv`, `hydout_paths_mon.csv`, and `hydout_metals_mon.csv`) omit the `recl = 800` argument used on all other files. [Incoming openers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_cs.f90#L15-L234) · [Outgoing openers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_cs.f90#L237-L455) · [Daily data format and print gate](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hcsin_output.f90#L19-L217)

## Incoming streams

The intended filenames start with `hydin_pests_`, `hydin_paths_`, `hydin_metals_`, and `hydin_salts_` (`_day`, `_mon`, `_yr`, `_aa`). The header supplies 14 fixed entries (12 identifiers plus `sol_in` and `sor_in`), followed by two entries (`sol_out`, `sor_out`) per configured constituent from `cs_*_solsor`. The data write supplies the 12 identifiers followed by one scalar per configured constituent. For $N$ configured constituents, the header has $14 + 2N$ entries and each data row has $12 + N$ values (for eight salts, **30 header entries vs 20 data values**). Positions 13 and 14 hold constituent 1 and, when present, constituent 2. [Salt header write](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_cs.f90#L55-L66) · [Salt data write](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hcsin_output.f90#L54-L63)

| Field | Description | Unit |
| --- | --- | --- |
| [jday](jday-incoming-streams.md) | Day of year | n/a |
| [mon](mon-incoming-streams.md) | Month | n/a |
| [day](day-incoming-streams.md) | Day of month | n/a |
| [yr](yr-incoming-streams.md) | Calendar year | n/a |
| [iob](iob-incoming-streams.md) | Receiving object identifier | n/a |
| [gis_id](gis_id-incoming-streams.md) | GIS identifier | n/a |
| [type](type-incoming-streams.md) | Receiving object type | n/a |
| [num](num-incoming-streams.md) | Receiving object number | n/a |
| [obtypin](obtypin.md) | Contributing object type | n/a |
| [obtyp_noin](obtyp_noin.md) | Contributing object number | n/a |
| [htyp_in](htyp_in.md) | Incoming hydrograph type | n/a |
| [frac_in](frac_in.md) | Fraction of the incoming hydrograph | fraction |
| [sol_in](sol_in.md) | Printed heading over the first configured scalar | constituent-dependent |
| [sor_in](sor_in.md) | Printed heading over the second configured scalar when present | constituent-dependent |

The routing code scales the upstream constituent record by the incoming fraction and stores that result in `hcsin_d(in)` only on the branch used for objects other than HRUs, HRU-LTEs, and routing units; HRU, HRU-LTE, and routing-unit receivers use separate inflow members (`hin_sur`, `hin_lat`, `hin_til`, `hin_aqu`) and leave `hcsin_d(in)` unassigned. Setup allocates only the outer `hcsin_d/m/y/a` arrays without allocating their inner constituent arrays (`%pest`, `%path`, `%hmet`, `%salt`, `%cs`), so calling `hcsin_output` fails with an allocation error when [`hydcsout_add`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/constituent_mass_module.f90#L632-L663) executes. [Routing branch selection](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L109-L215) · [Incoming diagnostic assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L206-L214) · [Outer record allocation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hyd_connect.f90#L349-L352)

## Outgoing streams

The intended filenames start with `hydout_pests_`, `hydout_paths_`, `hydout_metals_`, and `hydout_salts_` (`_day`, `_mon`, `_yr`, `_aa`). The header supplies 12 identifying entries followed by two entries (`sol_out`, `sor_out`) per configured constituent from `cs_*_solsor`. The data write supplies the 12 identifiers followed by one scalar per configured constituent starting at position 13. For $N$ configured constituents, the header has $12 + 2N$ entries and each data row has $12 + N$ values (for eight salts, **28 header entries vs 20 data values**), leaving the paired headings out of alignment with the scalar values. [Salt header write](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_cs.f90#L278-L288) · [Header declarations](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/constituent_mass_module.f90#L579-L620) · [Salt data write](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hcsout_output.f90#L54-L63)

| Field | Description | Unit |
| --- | --- | --- |
| [jday](jday-outgoing-streams.md) | Day of year | n/a |
| [mon](mon-outgoing-streams.md) | Month | n/a |
| [day](day-outgoing-streams.md) | Day of month | n/a |
| [yr](yr-outgoing-streams.md) | Calendar year | n/a |
| [iob](iob-outgoing-streams.md) | Source object identifier | n/a |
| [gis_id](gis_id-outgoing-streams.md) | GIS identifier | n/a |
| [type](type-outgoing-streams.md) | Source object type | n/a |
| [num](num-outgoing-streams.md) | Source object number | n/a |
| [obtypout](obtypout.md) | Receiving object type | n/a |
| [obtyp_noout](obtyp_noout.md) | Receiving object number | n/a |
| [htyp_out](htyp_out.md) | Outgoing hydrograph type | n/a |
| [frac_out](frac_out.md) | Fraction of the outgoing hydrograph | fraction |

The outgoing routine loops over all objects and their outgoing connections (`iiout = 1, ob(iob)%src_tot`). Daily rows and monthly additions read the single shared scratch record `hcs1` ([`constituent_mass_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/constituent_mass_module.f90#L182)) and print `frac_out` alongside it; the routine neither reads `obcs(iob)%hd` nor scales by `frac_out`. [Connection loop and daily writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hcsout_output.f90#L16-L67)

## Constituent units and populated fields

Constituent scalars written by both routines come directly from `constituent_mass` records ([`constituent_mass_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/constituent_mass_module.f90#L79-L90)):

- **Pesticides (`pest`) and salts (`salt`):** Although the derived-type comments say `kg/ha`, [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L91-L102) multiplies HRU runoff/leaching fluxes by HRU area (`cnv_kg`), and routed aquifer, reservoir, channel, and recall objects store and route hydrograph loads in **kg**.
- **Pathogens (`path`):** [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L94-L96) sets all HRU pathogen hydrographs to `0`, and aquifer, reservoir, and SWAT-DEG channel controllers do not populate `obcs%hd%path`.
- **Heavy metals (`hmet`):** [`hyd_read_connect.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hyd_read_connect.f90#L187-L189) initializes `obcs%hd%hmet` to `0.`, and HRU hydrograph setup contains no heavy-metal assignment.

## Period calculations and file exceptions

Daily writes check `pco%day_print == "y"` and `pco%int_day_cur == pco%int_day`. Monthly, yearly, and average-annual writes check `time%end_mo == 1`, `time%end_yr == 1`, and `time%end_sim == 1`, respectively. However, both routines add `hcsin_m`/`hcsout_m` to `hcsin_y`/`hcsout_y` and `hcsin_y`/`hcsout_y` to `hcsin_a`/`hcsout_a` on **every daily call**, outside the month-end and year-end blocks, and never zero the daily, monthly, or yearly accumulators after printing. In addition, the average-annual block divides the water hydrograph `ob(iob)%hin_a` by `time%yrs_prt` instead of dividing `obcs(iob)%hcsin_a(iin)` or `obcs(iob)%hcsout_a(iiout)` (in `hcsout_output`, indexing `hin_a(iiout)` with outgoing index `iiout` can also exceed `rcv_tot`). [Incoming accumulation and division](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hcsin_output.f90#L67-L174) · [Outgoing accumulation and division](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hcsout_output.f90#L67-L174)

| Intended variant | Source exception |
| --- | --- |
| `hydin_metals_yr.csv` | The opener opens unit `2734`, then sends its title and heading writes to yearly metals TXT unit `2718` (giving the TXT file duplicate preambles and leaving the CSV file headerless), while the data write targets CSV unit `2734`. [Header routing](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_cs.f90#L155-L165) · [Data routing](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hcsin_output.f90#L145-L154) |
| `hydout_pests_yr.csv` | The opener uses unit `2758`. The yearly pesticide CSV data write instead targets unit `2752`, which the opener assigns to `hydout_salts_day.txt`. [Pesticide opener](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_cs.f90#L350-L360) · [Salt opener](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_cs.f90#L278-L288) · [Data routing](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hcsout_output.f90#L123-L132) |
| `hydout_paths_yr.txt`, `hydout_paths_yr.csv` | Both header writes use the pesticide heading array `cs_pest_solsor` with the pathogen loop counter and count `cs_db%num_paths`. [Yearly pathogen headings](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_cs.f90#L362-L373) |
| `hydout_paths_aa.txt`, `hydout_paths_aa.csv` | Both header writes use `ipest` to index `cs_path_solsor` while the implied loop increments `ipath`. [Final pathogen headings](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_cs.f90#L417-L428) |
| Incoming and outgoing salt variants | The opener references `cs_salt_solsor`. The pinned source declares this allocatable heading array, and neither [`salt_hru_read.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/salt_hru_read.f90#L48-L52) nor any other reader allocates it. [Heading arrays](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/constituent_mass_module.f90#L613-L620) · [Salt heading write](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_cs.f90#L55-L66) |

These are static source findings for the dormant report code.
