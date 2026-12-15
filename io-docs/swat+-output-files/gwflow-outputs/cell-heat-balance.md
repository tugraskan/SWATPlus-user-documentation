# GWFlow Cell Heat Balance

`gwflow_cell_heat_day.txt`, `gwflow_cell_heat_mon.txt`, `gwflow_cell_heat_yr.txt`, and `gwflow_cell_heat_aa.txt` were added in SWAT+ dev commit 14bb35b. They give one row per active cell (`stat == 1`) with the cell's heat storage, temperature, and heat exchanges.

## How to produce these files

Mark the periods with `y` on the `gwflow_cell` row of [print.prt](../../introduction-1/simulation-settings/print.prt/object.md). The same row opens the [cell water balance](cell-water-balance.md) and [cell solute](cell-solute-balance.md) files. The heat files are opened even when heat transport is off, but rows are written only with `heat = 1` in [codes.gw](../../introduction-1/gwflow/codes.gw/README.md). Without heat, the files keep only their title and heading lines ([cell flags](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L306-L312); [file openers](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L397-L444); [daily rows](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L1217-L1241)). Like the other GWFlow outputs, these files are plain text and ignore `nyskip`, `csvout`, and the `print.prt` date window.

## Columns

| Column | Value written |
| --- | --- |
| [jday](jday.md), [mon](mon.md), [day](day.md), [yr](yr.md) | Date of the row (end of the period for monthly, yearly, and average-annual rows) |
| [unit](unit.md), [gis_id](gis_id.md), [name](name.md) | Cell index, `cell_gis_id`, and the first 12 characters of the cell name |
| `heat` | Heat stored in the cell at the time of writing, J, for every period |
| `temp` | Groundwater temperature, °C: the day's value, or the period mean |
| `recharge`, `gwet`, `gw_sw`, `sw_gw`, `sat_excess`, `soil`, `lateral`, `disp`, `pump_allo`, `pump_ext`, `tile`, `reservoir`, `wetland`, `floodplain`, `canal`, `pond` | Heat carried by the same exchanges as in the [daily basin heat balance](daily-basin-heat-balance.md#heat-storage-and-flux-fields), for this cell. Negative values leave the aquifer |
| `phreat` | Heat removed with phreatophyte uptake: cell temperature × water density × specific heat × uptake volume |

## Units and period treatment

The second title line says fluxes are in MJ/day. That is true for the monthly, yearly, and average-annual rows, not the daily rows:

- **Daily rows** print the day's heat terms in J, without conversion to MJ ([daily writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L1219-L1240)).
- **Monthly rows** divide each monthly sum by 1,000,000 and by `time%day_mo`, giving MJ/day ([monthly conversion](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L1348-L1367)).
- **Yearly rows** do the same with `time%day_end_yr` ([yearly conversion](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L1789-L1810)).
- **Average-annual rows** sum the yearly MJ/day values and the yearly mean temperatures and divide by `real(time%nbyr)` ([AA sums](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L1941-L1963); [AA rows](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L2336-L2360)).

Some period columns are incomplete in SWAT+ dev (`5d5a7a53`):

- Monthly `lateral` and `disp` are always 0, because the heat solver adds lateral and dispersive heat only to the daily and yearly arrays ([lateral heat](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_heat.f90#L69-L74), [dispersion](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_heat.f90#L113-L114)).
- Monthly, yearly, and average-annual `sw_gw` are always 0. The channel exchange adds heat in both directions to the monthly and yearly `gw_sw` sums, so those `gw_sw` values are the net exchange ([channel heat exchange](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_channel_exch.f90#L116-L142)).
- `pond` is 0 in every period, because no routine assigns pond heat ([recharge pond routine](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_pond.f90)).
- Yearly `phreat` is neither converted nor reset each year, so it is a running total in J since the start of the simulation; average-annual `phreat` is never accumulated and prints 0.

Phreatophyte heat is reported only. It is not part of the cell heat total used by the heat solver, so it does not change the cell's heat or temperature ([heat source/sink total](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_simulate.f90#L247-L266)). The heat solver sets a cell's temperature to 0 °C when its saturated thickness is 1 m or less ([temperature update](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_heat.f90#L116-L124)).

These are source findings; no model run checked them.

[Back to the GWFlow Outputs index](README.md).
