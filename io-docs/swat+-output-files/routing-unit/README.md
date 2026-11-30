---
description: "Routing unit hydrograph outputs (`ru_day`, `ru_mon`, `ru_yr`, `ru_aa`)"
---

# Routing Unit

The `ru_*` output family (`ru_day.txt`, `ru_mon.txt`, `ru_yr.txt`, `ru_aa.txt`, and their `.csv` counterparts) reports daily, monthly, yearly, and average-annual hydrograph totals for each routing unit (`ru`) object in the simulation. In SWAT+ `dev` (`aa4179fe`), this family covers only the main hydrograph files opened and written by [`header_write.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_write.f90#L558-L617) and [`ru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_output.f90#L1-L70); salt (`rout_unit_salt_*`), constituent (`rout_unit_cs_*`), and landscape-unit (`lsunit_*`) outputs belong to separate output families.

## Output Files and `print.prt` Gating

The routing-unit outputs are controlled by the `ru` print-code flags (`d`, `m`, `y`, `a`) in `print.prt` and the global `csvout` toggle, parsed in [`basin_print_codes_read.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L28-L36):

- **Row matching:** When `use_obj_labels == 1`, `ru` is matched by name in [`case("ru")`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L585-L592). When `use_obj_labels == 0`, the positional 37th print-code row is assigned to `pco%ru` ([`basin_print_codes_read.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L133-L135)). If omitted, `pco%ru` defaults to `"n"` for all intervals ([`basin_print_codes_read.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_print_codes_read.f90#L777-L782)).
- **File opening and `files_out.out`:** During initialization, [`proc_open.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/proc_open.f90#L29) calls [`header_write.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_write.f90#L558-L617), which opens `ru_day.txt`, `ru_mon.txt`, `ru_yr.txt`, and `ru_aa.txt` (units `2600`–`2603`) whenever `pco%ru%{d,m,y,a} == "y"`, opens the corresponding `.csv` files (units `2604`–`2607`) when `pco%csvout == "y"`, and unconditionally writes a `ROUTING_UNITS` block to `files_out.out` (unit `9000`) even when `sp_ob%ru == 0`.
- **Execution and timing gates:** Inside the daily routing loop ([`command.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L441)), [`ru_output`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/command.f90#L612-L620) runs for `j = 1, sp_ob%ru` only after warm-up (`time%yrs > pco%nyskip`). Daily records in `ru_day` are further gated by `pco%day_print == "y"` and the `int_day` / `day_start`–`yrc_start` to `day_end`–`yrc_end` window ([`time_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L193-L207)), whereas `ru_m(iru)` accumulation still runs every post-skip day ([`ru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_output.f90#L19)).

| File | Active Flags | Print Trigger | Notes |
| --- | --- | --- | --- |
| `ru_day.txt` / `ru_day.csv` | `pco%ru%d == "y"` (and `csvout == "y"`) | Daily when `time%yrs > pco%nyskip` and `pco%day_print == "y"` | Written in [`ru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_output.f90#L22-L29) |
| `ru_mon.txt` / `ru_mon.csv` | `pco%ru%m == "y"` (and `csvout == "y"`) | `time%end_mo == 1` | Trailing partial month at simulation end is not printed or added to `ru_y` ([`ru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_output.f90#L32-L41)) |
| `ru_yr.txt` / `ru_yr.csv` | `pco%ru%y == "y"` (and `csvout == "y"`) | `time%end_yr == 1` | On the final simulation day, `time%end_yr` is also set to `1`, printing the completed-months partial year ([`time_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L177-L190), [`ru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_output.f90#L44-L54)) |
| `ru_aa.txt` / `ru_aa.csv` | `pco%ru%a == "y"` (and `csvout == "y"`) | `time%end_sim == 1` | Divides `ru_a(iru)` by `time%yrs_prt` (`yr` column prints `time%yrs_prt` in `ru_aa`, see [yr](yr.md)) ([`ru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_output.f90#L57-L63)) |

## How Values Are Computed and Aggregated

For each routing unit `iru`, [`ru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L58-L70) zeros `ru_d(iru)` and the routing object hydrograph slots `ob(icmd)%hd(1:5)`, then loops over each constituent element `ise` defined in `rout_unit.ele`. For `hru` and `hru_lte` elements, all `1..ob(iob)%nhyds` hydrograph slots are multiplied by any applicable delivery ratio `delrto` (skipped for slot 2 recharge, where `ihtypno == 2`) and element factor `ef`, added slot-by-slot to `ob(icmd)%hd(ihtypno)`, and also summed across all slots into `ru_d(iru)` ([`ru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L120-L149)):

$$
\text{ru}_{d}(\text{iru}) = \sum_{\text{ise}} \sum_{k=1}^{N_{\text{hyd}}(\text{ise})} w_{k,\text{ise}} \, \text{ef}_{\text{ise}} \, \text{hd}_{\text{ise}}(k)
$$

where $\text{ru}_{d}(\text{iru})$ is the daily routing-unit output record in `ru_day`, $\text{ise}$ indexes the elements belonging to routing unit `iru`, $N_{\text{hyd}}(\text{ise})$ is `ob(iob)%nhyds` (`5` for full HRUs, `1` for `hru_lte`), $w_{k,\text{ise}}$ is the delivery-ratio factor (`1` when $k = 2$, and `delrto` otherwise), $\text{ef}_{\text{ise}}$ is the element scaling factor, and $\text{hd}_{\text{ise}}(k)$ is the element's slot-$k$ hydrograph from [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L65-L169) or [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_control.f90#L429-L448).

{% hint style="warning" %}
**Full-HRU double-counting and recharge mixing (`confirmed by run (aa4179fe)`):** For a full HRU (`ob(iob)%nhyds == 5`), [`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L166-L169) sets total slot `hd(1) = hd(3) + hd(4) + hd(5)` (surface + lateral + tile), while `hd(2)` holds groundwater recharge (`flo` and `no3` only, with `temp = 0.`). Because [`ru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L120-L149) sums **all** slots `1..5` into `ru_d(iru)`, every surface, lateral, and tile flux is counted **twice** in `ru_*` outputs (confirmed in `Osu_1hru`, where day-1 `ru_day.csv` `flo` equals `2 * hd_tot%flo`), and recharge (`hd(2)`) is mixed into `flo`, `no3`, and the volume-weighted water temperature denominator (diluting `temp` toward `0`). The downstream routed hydrograph slots `ob(icmd)%hd(1:5)` are accumulated slot-by-slot and are **not** double-counted.
{% endhint %}

{% hint style="warning" %}
**Unpopulated `da_km2` zeros fractional elements and skips `exc` (`source reading`):** [`ru_read.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_read.f90#L230) never populates `ru(iru)%da_km2` (which initializes to `0.` in [`ru_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_module.f90#L32-L39)). Consequently, for any `hru` or `hru_lte` element with `frac < 0.99999`, [`ru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L110-L117) multiplies `ef` by `ru(iru)%da_km2 / (ob(iob)%area_ha / 100.)` and produces `ef = 0.`. Furthermore, the `exc` branch ([`ru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_control.f90#L98-L107)) both multiplies `ef` by `da_km2 = 0.` and never adds `ht1` to `ob(icmd)%hd` or `ru_d(iru)`.
{% endhint %}

Across reporting periods, [`hydout_add`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L1337-L1363) adds daily volumes and constituent masses into `ru_m`, `ru_y`, and `ru_a` ([`ru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_output.f90#L19-L63)), while [`hydout_div_const`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L1478-L1500) divides `ru_a(iru)` at `time%end_sim == 1` by the printed-period length `time%yrs_prt` computed in [`time_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L177-L190):

$$
Y_{\text{prt}} = \frac{N_{\text{days,prt}}}{365 + N_{\text{leap}} / \max(1,\, N_{\text{byr}} - N_{\text{skip}})}
$$

where $Y_{\text{prt}}$ is `time%yrs_prt` (`yr`), $N_{\text{days,prt}}$ is the number of post-skip simulated days accumulated in [`time_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L146-L149), $N_{\text{leap}}$ is `time%num_leap`, $N_{\text{byr}}$ is `time%nbyr`, and $N_{\text{skip}}$ is `pco%nyskip`.

For any simulation that ends mid-month (`time%end_mo == 0` on the final day), `ru_m(iru)` is **not** copied into `ru_y(iru)` before `ru_yr` and `ru_aa` are written, so trailing partial-month days are omitted from `ru_mon`, `ru_yr`, and `ru_aa` even though `time%yrs_prt` includes every post-skip simulated day (`confirmed by run (aa4179fe)` in `Osu_1hru` `sim_partial_yr`, where 200 simulated days produce 6 full months in `ru_yr` and divide by $200/365 = 0.5479\text{ yr}$ in `ru_aa`).

Water temperature (`temp`, printed under heading [null](null.md)) is combined by flow-volume weighting in [`hydout_add`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L1361) and left unchanged by constant multiplication or division ([`hydout_mult_const`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L1463), [`hydout_div_const`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L1499)):

$$
T_{\text{sum}} = \frac{T_1 V_1 + T_2 V_2}{V_1 + V_2} \quad \text{when } V_1 + V_2 > 0
$$

where $T_{\text{sum}}$ is the combined temperature ($\text{deg C}$), $T_1, T_2$ are component temperatures ($\text{deg C}$), and $V_1, V_2$ are the corresponding water volumes (`flo`, $\text{m}^3$).

## TXT vs CSV Format Parity and Header Quirks

Both `.txt` and `.csv` variants write the exact same 24 columns per row using [`hyd_hdr_time`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L963-L971), [`hyd_hdr`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L546-L566), and [`hyd_hdr_units`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L902-L928), after a first title line containing `bsn%name` and `prog` ([`header_write.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_write.f90#L558-L617)):

{% hint style="warning" %}
**Header unit-label and TXT token mismatches (`confirmed by run (aa4179fe)`):**
1. **`flo` unit label (`m^3/s` vs `m^3`):** [`hyd_hdr_units%flo`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L909) prints `m^3/s` in both `.txt` and `.csv`, but `ru_*` records store water volume in $\text{m}^3$ per period ($\text{m}^3/\text{yr}$ in `ru_aa`) and perform no conversion to $\text{m}^3/\text{s}$.
2. **`temp` column header (`null` vs numeric `deg C`):** [`hyd_hdr%temp`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L564) prints `null`, while the data rows print the numeric water temperature (`%temp`) in $\text{deg C}$ (`degc` in `hyd_hdr_units`).
3. **TXT units-line token collapse (`18` vs `24`):** In [`header_write.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_write.f90#L563-L610), the `.txt` writers output `hyd_hdr_units` via list-directed `write`, collapsing the six blank identifier unit fields so the units header line contains 18 whitespace-delimited tokens instead of 24 columns (whereas `.csv` preserves all 6 leading commas for 24 fields).
{% endhint %}

## Output Fields

| Field | Description | Unit (Printed / Actual) |
| --- | --- | --- |
| [jday](jday.md) | Julian day of simulation year (`time%day`) | `---` / n/a |
| [mon](mon.md) | Calendar month (`time%mo`) | `---` / n/a |
| [day](day.md) | Day of month (`time%day_mo`) | `---` / n/a |
| [yr](yr.md) | Calendar year (`time%yrc`), or `time%yrs_prt` in `ru_aa` | `---` / n/a (`yr` in `ru_aa`) |
| [name](name.md) | Routing unit object name (`ob(iob)%name`) | `---` / n/a |
| [type](type.md) | Object type (`ob(iob)%typ`, `"ru"`) | `---` / n/a |
| [flo](flo.md) | Summed water volume across element hydrograph slots (2x surface/lateral/tile + recharge for HRUs) | `m^3/s` / `m^3` (`m^3/yr` in `ru_aa`) |
| [sed](sed.md) | Summed sediment load across element hydrograph slots (2x for HRUs) | `tons` / `t` (`t/yr` in `ru_aa`) |
| [orgn](orgn.md) | Summed organic nitrogen load across element hydrograph slots (2x for HRUs) | `kg N` / `kg N` (`kg N/yr` in `ru_aa`) |
| [sedp](sedp.md) | Summed sediment-bound phosphorus load across element hydrograph slots (2x for HRUs) | `kg P` / `kg P` (`kg P/yr` in `ru_aa`) |
| [no3](no3.md) | Summed nitrate-nitrogen load across element hydrograph slots (2x surface/lateral/tile + recharge for HRUs) | `kg N` / `kg N` (`kg N/yr` in `ru_aa`) |
| [solp](solp.md) | Summed soluble phosphorus load across element hydrograph slots (2x for HRUs) | `kg P` / `kg P` (`kg P/yr` in `ru_aa`) |
| [chla](chla.md) | Summed chlorophyll-*a* load across element hydrograph slots (2x for HRUs) | `kg` / `kg` (`kg/yr` in `ru_aa`) |
| [nh3](nh3.md) | Summed ammonium-nitrogen load (`0` for HRU and `hru_lte` elements) | `kg N` / `kg N` (`kg N/yr` in `ru_aa`) |
| [no2](no2.md) | Summed nitrite-nitrogen load (`0` for HRU and `hru_lte` elements) | `kg N` / `kg N` (`kg N/yr` in `ru_aa`) |
| [cbod](cbod.md) | Summed carbonaceous biochemical oxygen demand load across element hydrograph slots (2x for HRUs) | `kg` / `kg` (`kg/yr` in `ru_aa`) |
| [dox](dox.md) | Summed dissolved oxygen load across element hydrograph slots (2x for HRUs) | `kg` / `kg` (`kg/yr` in `ru_aa`) |
| [san](san.md) | Summed detached sand load across element hydrograph slots (2x for HRUs) | `tons` / `t` (`t/yr` in `ru_aa`) |
| [sil](sil.md) | Summed detached silt load across element hydrograph slots (2x for HRUs) | `tons` / `t` (`t/yr` in `ru_aa`) |
| [cla](cla.md) | Summed detached clay load across element hydrograph slots (2x for HRUs) | `tons` / `t` (`t/yr` in `ru_aa`) |
| [sag](sag.md) | Summed detached small-aggregate load across element hydrograph slots (2x for HRUs) | `tons` / `t` (`t/yr` in `ru_aa`) |
| [lag](lag.md) | Summed detached large-aggregate load across element hydrograph slots (2x for HRUs) | `tons` / `t` (`t/yr` in `ru_aa`) |
| [grv](grv.md) | Summed detached gravel load (`0` for HRU and `hru_lte` elements) | `tons` / `t` (`t/yr` in `ru_aa`) |
| [null](null.md) | Flow-weighted water temperature (`%temp`) printed under header `null` | `degc` / `deg C` |
