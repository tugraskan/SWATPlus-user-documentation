---
description: "Manure allocation source and demand output writers and unallocated units in SWAT+ dev"
---

# Manure allocation records

SWAT+ includes two manure-allocation output subroutines, [`manure_source_output`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/manure_source_output.f90#L1-L92) and [`manure_demand_output`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/manure_demand_output.f90#L1-L124), called once per manure-allocation object (`db_mx%mallo_db`) in [`command.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L461-L464).

{% hint style="warning" %}
At source revision `aa4179fe`, neither [`proc_open`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/proc_open.f90#L1-L33) nor [`header_water_allocation`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_water_allocation.f90#L1-L15) opens Fortran units `3200`–`3207` or `3210`–`3217`, so no named `.txt`/`.csv` files or headers are created for these outputs. If `db_mx%mallo_db > 0` and `water_allo` print codes are enabled, Fortran writes unheaded records to compiler-default unit files (such as `fort.3200`–`fort.3217`) and TXT units use a mismatched format string. These findings come from source reading.
{% endhint %}

## How to produce and gating

Both subroutines run at the end of each printed day (after `pco%nyskip`) whenever `db_mx%mallo_db > 0` ([`command.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L461-L464)). They reuse the `water_allo` daily (`d`), monthly (`m`), yearly (`y`), and average-annual (`a`) switches in [print.prt](../../introduction-1/simulation-settings/print.prt/README.md) (`"using region water balance print codes for now"`, [`manure_source_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/manure_source_output.f90#L19)), plus `csvout` for the odd-numbered CSV units. Average-annual outputs divide accumulated sums by `time%yrs_prt` ([`manure_source_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/manure_source_output.f90#L74), [`manure_demand_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/manure_demand_output.f90#L101)).

## Source output (`manure_source_output`)

Loops over each manure source `isrc = 1..mallo(imallo)%src_obs` and writes to units `3200`/`3201` (daily), `3202`/`3203` (monthly), `3204`/`3205` (yearly), and `3206`/`3207` (average annual) ([`manure_source_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/manure_source_output.f90#L14-L87), [`source_manure_output`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/manure_allocation_module.f90#L17-L21)):

| Position | Source expression | Meaning | Unit |
| ---: | --- | --- | --- |
| 1–4 | `time%day`, `time%mo`, `time%day_mo`, `time%yrc` | Julian day, month, day of month, calendar year | `---` |
| 5 | `itrn` | Local demand counter (always `0` in source writer) | `---` |
| 6 | `mallo(imallo)%src(isrc)%num` | Source object number | `---` |
| 7 | `mallo(imallo)%src(isrc)%mois_typ` | Manure moisture type (`wet` or `dry`) | `---` |
| 8 | `mallo(imallo)%src(isrc)%manure_typ` | Manure fertilizer name in `fertilizer.frt` | `---` |
| 9 | `bal_*%stor` | Manure stored | tons |
| 10 | `bal_*%prod` | Manure produced | tons |
| 11 | `bal_*%withdr` | Manure withdrawn across all demand objects | tons |

## Demand output (`manure_demand_output`)

Loops over each manure demand object `itrn = 1..mallo(imallo)%trn_obs` and writes to units `3210`/`3211` (daily), `3212`/`3213` (monthly), `3214`/`3215` (yearly), and `3216`/`3217` (average annual) ([`manure_demand_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/manure_demand_output.f90#L14-L119)):

| Position | Source expression | Meaning | Unit |
| ---: | --- | --- | --- |
| 1–4 | `time%day`, `time%mo`, `time%day_mo`, `time%yrc` | Julian day, month, day of month, calendar year | `---` |
| 5 | `itrn` | Demand object index | `---` |
| 6 | `mallo(imallo)%trn(itrn)%ob_typ` | Demand object type (`hru`, `muni`, `divert`) | `---` |
| 7 | `mallo(imallo)%trn(itrn)%ob_num` | Demand object number | `---` |
| 8+ | `(src(isrc)%num, src(isrc)%mois_typ, src(isrc)%manure_typ, trn(itrn)%withdr*(isrc), isrc = 1, src_obs)` | Repeating 4-field block per source (`num`, moisture type, manure type, withdrawal) | `---` / kg/ha |

Note that [`mallo_control`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mallo_control.f90#L56-L67) stores `trn(itrn)%withdr(isrc) = frt_kg` (taken from `app_t_ha` and passed to `pl_fert` as kg/ha) and assigns the same `frt_kg` to `src(isrc)%bal_d%withdr`.

## Source caveats at `aa4179fe`

- **Mismatched TXT `format 100`:** Both [`manure_source_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/manure_source_output.f90#L91) and [`manure_demand_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/manure_demand_output.f90#L123) reuse `format (4i6,i8,5x,a,5x,i8,5x,i8,3(7x,a,5x,i8,3f15.1))`, whose field types (`i`/`a`/`f`) do not match their write lists (`manure_source_output` supplies character strings at items 7–8 where the format expects `i8, i8` and only 11 items total; `manure_demand_output` supplies `ob_num` as integer where the format expects `a` and repeats 4 items per source instead of 5).
- **Storage aggregation:** In [`mallout_add`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/manure_allocation_module.f90#L133-L140), `+` copies `mallo1%stor` (which starts at `0.` after each period reset to `malloz`) rather than carrying forward current storage, and [`mallo_div_const`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/manure_allocation_module.f90#L142-L149) leaves `stor` undivided on average-annual output.
- **Upstream allocation loop issues:** On `time%day_mo == 1`, [`mallo_control`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mallo_control.f90#L25-L36) indexes `src(0)` (`isrc = 0`) and reads `prod_mon(time%day_mo)` (always month 1). In the application loop ([`mallo_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mallo_control.f90#L52-L75)), the condition tests `frt_kg > mallo(imallo)%src(isrc)%bal_d%stor` while `isrc` and `frt_kg` are still `0.` from the previous iteration or initialization, blocking application and `MANU` logging whenever `bal_d%stor >= 0`.

See [Management](README.md) and [Management operation records](operation-records.md) for the `MANU` row in `mgt_out.txt`.
