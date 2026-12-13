# GWFlow Basin Solute Balance

`gwflow_basin_sol_<solute>_day.txt`, `gwflow_basin_sol_<solute>_mon.txt`, `gwflow_basin_sol_<solute>_yr.txt`, and `gwflow_basin_sol_<solute>_aa.txt` report basin-wide groundwater solute mass balances for each active GWFlow solute.

## Activation and file naming

Enable solute transport with `solute = 1` in `codes.gw` and supply `solute.gw`. The reporting periods follow the `gwflow_solute` row in `print.prt` (`d`, `m`, `y`, `a`), or inherit all four effective `gwflow_wb` / `codes.gw` (`write_day`, `write_mon`, `write_yr`, `write_aa`) flags when the `gwflow_solute` row is absent ([Print overrides](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L271-L300); [Init openers](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L217-L339)). Like other GWFlow outputs, these files are plain-text only (`pco%csvout` is ignored) and do not respect `pco%nyskip`, `pco%day_print`, `pco%int_day`, or `print.prt` date-window settings ([Dispatch](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/command.f90#L295-L300); [Period calls](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_simulate.f90#L447-L463)).

The total simulated solute count is $2$ (`no3`, `p`) plus `cs_db%num_salts` and `cs_db%num_cs` when `constituents.cs` exists ([Solute count](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L1620-L1672)). Output filenames are assigned by solute index `n`:

- `n = 1..2`: `gwflow_basin_sol_no3_<period>.txt`, `gwflow_basin_sol_p_<period>.txt`
- `n = 3..10` (when `cs_db%num_salts > 0`): `so4`, `ca`, `mg`, `na`, `k`, `cl`, `co3`, `hco3`
- `n = 11..12` (when `cs_db%num_cs > 0`): `seo4`, `seo3`

{% hint style="warning" %}
In SWAT+ dev (`9ad57fee`), `seo4` and `seo3` filenames are hardcoded to `file_name(11)` and `file_name(12)` in all four period blocks, and index `13` (boron when `cs_db%num_cs == 3`) is never assigned ([Daily](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L220-L236); [Monthly](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L252-L268); [Yearly](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L283-L299); [AA](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L314-L330)). If `cs_db%num_cs > 0` without salts (`cs_db%num_salts == 0`), `file_name(3..4)` stay empty strings; if `cs_db%num_cs == 3`, `file_name(13)` stays an empty string, causing an invalid `open(..., file="")`.
{% endhint %}

## Daily schema (`gwflow_basin_sol_<solute>_day.txt`)

The daily file writes a title line, 30 column headings, a matching 30-entry units line (`---` for `ts`, `kg` for all 21 mass terms, and `%` for `error`), and one row per simulated day ([Daily header](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L237-L246); [Daily writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1112-L1121)).

| Field | Description | Unit |
| --- | --- | --- |
| [jday](basin-solute-balance/jday.md) | Day of year | n/a |
| [mon](basin-solute-balance/mon.md) | Month | n/a |
| [day](basin-solute-balance/day.md) | Day of month | n/a |
| [yr](basin-solute-balance/yr.md) | Calendar year | n/a |
| [unit](basin-solute-balance/unit.md) | Constant literal `"       1"` | n/a |
| [gis\_id](basin-solute-balance/gis_id.md) | Constant literal `"       1"` | n/a |
| [name](basin-solute-balance/name.md) | SWAT+ basin name | n/a |
| [ts](basin-solute-balance/ts.md) | Groundwater flow-solution time step (`gw_time_step`) | days (printed `---`) |
| [mbef](basin-solute-balance/mbef.md) | Active-cell solute mass before transport | kg |
| [maft](basin-solute-balance/maft.md) | Active-cell solute mass after transport | kg |
| [recharge](basin-solute-balance/recharge.md) | Recharge solute mass entering groundwater | kg |
| [gw\_sw](basin-solute-balance/gw_sw.md) | Solute mass discharged from groundwater to channels | kg |
| [sw\_gw](basin-solute-balance/sw_gw.md) | Solute mass entering groundwater from channel seepage | kg |
| [sat\_excess](basin-solute-balance/sat_excess.md) | Solute mass removed by saturation-excess runoff | kg |
| [soil](basin-solute-balance/soil.md) | Solute mass transferred to the soil profile | kg |
| [advection](basin-solute-balance/advection.md) | Net lateral advective solute exchange across cell faces | kg |
| [dispersion](basin-solute-balance/dispersion.md) | Net lateral dispersive solute exchange across cell faces | kg |
| [react\_in](basin-solute-balance/react_in.md) | Solute mass produced by chemical reactions | kg |
| [react\_out](basin-solute-balance/react_out.md) | Solute mass consumed by chemical reactions | kg |
| [mineral](basin-solute-balance/mineral.md) | Net mineral precipitation/dissolution mass | kg |
| [sorption](basin-solute-balance/sorption.md) | Sorption mass adjustment | kg |
| [pump\_allo](basin-solute-balance/pump_allo.md) | Solute mass removed by allocation pumping | kg |
| [pump\_ext](basin-solute-balance/pump_ext.md) | Solute mass removed by specified external pumping | kg |
| [tile](basin-solute-balance/tile.md) | Solute mass discharged through tile drains | kg |
| [reservoir](basin-solute-balance/reservoir.md) | Solute exchange with reservoirs | kg |
| [wetland](basin-solute-balance/wetland.md) | Solute mass leaving groundwater for wetlands | kg |
| [canal](basin-solute-balance/canal.md) | Solute exchange with canals | kg |
| [floodplain](basin-solute-balance/floodplain.md) | Solute exchange with floodplains | kg |
| [pond](basin-solute-balance/pond.md) | Solute mass entering groundwater from recharge ponds | kg |
| [error](basin-solute-balance/error.md) | Daily solute mass-balance residual | % |

## Longer-period schema (`_mon`, `_yr`, `_aa`)

`gwflow_basin_sol_<solute>_mon.txt`, `gwflow_basin_sol_<solute>_yr.txt`, and `gwflow_basin_sol_<solute>_aa.txt` share a 27-column layout that replaces `ts`, `mbef`, `maft`, and `error` with [delm](basin-solute-balance/delm.md). All 20 value fields have units of `kg` (`kg/yr` in `_aa`).

| Field | Description | Unit |
| --- | --- | --- |
| [jday](basin-solute-balance/jday.md) | Day of year at period end | n/a |
| [mon](basin-solute-balance/mon.md) | Month at period end | n/a |
| [day](basin-solute-balance/day.md) | Day of month at period end | n/a |
| [yr](basin-solute-balance/yr.md) | Calendar year | n/a |
| [unit](basin-solute-balance/unit.md) | Constant literal `"       1"` | n/a |
| [gis\_id](basin-solute-balance/gis_id.md) | Constant literal `"       1"` | n/a |
| [name](basin-solute-balance/name.md) | SWAT+ basin name | n/a |
| [delm](basin-solute-balance/delm.md) | Cumulative daily change in stored solute mass | kg (kg/yr in `_aa`) |
| [recharge](basin-solute-balance/recharge.md) – [pond](basin-solute-balance/pond.md) | Accumulated solute mass terms in the same column order as the daily file | kg (kg/yr in `_aa`) |

## Mass-balance equations, signs, and source caveats

Basin sums include only interior active cells (`gw_state(i)%stat == 1`) converted from `g` to `kg` by dividing by `1000` ([Basin sums](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1076-L1101)). Positive flux values represent solute mass entering groundwater and negative values represent mass leaving groundwater; for sorption, `sol_grid_sorb` is multiplied by `-1` before printing and accumulating so mass sorbed onto aquifer solids during a net mass increase appears negative ([Sign flip](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1101); [Retardation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_solute.f90#L102-L112)).

In `_mon`, `_yr`, and `_aa`, storage change sums the daily difference:

$$\Delta M = \sum_{d} \left(M_{\text{aft},d} - M_{\text{bef},d}\right)$$

where $\Delta M$ is `delm` (`kg` for monthly and yearly sums, divided by `real(time%nbyr)` for `kg/yr` in `_aa`), and $M_{\text{bef},d}$ and $M_{\text{aft},d}$ are the daily before- and after-transport active-cell solute masses (`kg`) ([Accumulation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1124-L1185); [AA division](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L2484-L2503)).

The daily residual `error` is evaluated when $M_{\text{aft}} > 0$ as ([Error calculation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1103-L1110)):

$$\text{error} = 100 \times \left(1 - \frac{M_{\text{bef}} + \sum F_{\text{sol,\,excl.\,sorb}}}{M_{\text{aft}}}\right)$$

where $\text{error}$ is the printed mass-balance residual (`%`), $M_{\text{bef}}$ is `mbef` (`kg`), $M_{\text{aft}}$ is `maft` (`kg`), and $\sum F_{\text{sol,\,excl.\,sorb}}$ sums all printed flux columns except `sorption` (`kg`).

Several verified source behaviors affect interpretation:

- **Omitted `sorption` in `error`:** Because `gwflow_solute` scales `m_change` by `1 / gwsol_sorb(s)` while `mass_error` omits `sol_grid_sorb`, `error` is nonzero whenever retardation differs from `1` (`gwsol_sorb(s) /= 1`) and sorption is nonzero ([Error formula](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1105-L1109); [Solute update](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_solute.f90#L102-L112)).
- **Always-zero columns:** `soil` stays `0` because `gwflow_soil` never populates local `solmass` or writes `gw_sol_ss%soil` ([`gwflow_soil.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_soil.f90#L24)); `mineral` stays `0` because `gwflow_minl` is stubbed ([`gwflow_chem.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_chem.f90#L177-L199)); and `pump_allo` stays `0` because `gwflow_pump_allo` has no callers ([`wallo_withdraw.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wallo_withdraw.f90#L126-L129)).
- **Boundary cell zeroing:** For `stat == 2` constant-head cells, `gwflow_solute` sets `cnew = 0.` at every transport substep, overwriting any initial boundary concentration after substep 1 ([`gwflow_solute.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_solute.f90#L173-L176)).
- **Daily assignment overwrites and negative-clamp check:** `gwsw`, `swgw`, `satx`, `tile`, `resv`, `wetl`, `fpln`, and `pond` assign daily `gw_sol_ss` slots with `=` rather than `+`, so repeated cell events on a single day overwrite earlier values; in addition, outflow clamps in `gwflow_channel_exch`, `gwflow_reservoir`, and `gwflow_floodplain` test `solmass(s) > mass` while `solmass(s) < 0` (dev commit 14bb35b corrected this test in the canal routines) ([Channel solute](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_channel_exch.f90#L149-L157); [Pond solute](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_pond.f90#L317-L319)).
- **Period boundaries and `nbyr`:** Monthly rows write only when `time%end_mo == 1` (`_yr` and `_aa` include a final partial month), yearly rows write when `time%end_yr == 1`, and `_aa` divides cumulative simulation totals (including `nyskip` warm-up years) by `real(time%nbyr)` ([Monthly](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1658-L1705); [Yearly](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L2193-L2240); [AA](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L2482-L2529)).

[Back to the GWFlow Outputs index](README.md).
