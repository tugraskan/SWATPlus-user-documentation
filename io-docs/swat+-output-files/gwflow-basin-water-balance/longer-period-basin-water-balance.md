# Longer-Period GWFlow Basin Water Balance

`gwflow_basin_wb_mon.txt`, `gwflow_basin_wb_yr.txt`, and `gwflow_basin_wb_aa.txt` share a 26-column schema. They report the change in groundwater storage and aggregated exchanges instead of the daily before/after storage and diagnostic fields. See the [GWFlow Basin Water Balance index](README.md#how-to-produce-these-files) for activation and print settings.

| Field | Description | Unit |
| --- | --- | --- |
| [jday](jday.md) | Day of year at the reporting boundary | n/a |
| [mon](mon.md) | Month at the reporting boundary | n/a |
| [day](day.md) | Day of month at the reporting boundary | n/a |
| [yr](yr.md) | Calendar year | n/a |
| [unit](unit.md) | Basin identifier, printed as 1 | n/a |
| [gis_id](gis_id.md) | Basin placeholder, printed as 1 | n/a |
| [name](name.md) | Basin name | n/a |
| [dvol](dvol.md) | Change in groundwater storage during the reporting period | mm |
| [recharge](recharge.md) | Recharge entering groundwater | mm |
| [gw_et](gw_et.md) | Groundwater evapotranspiration | mm |
| [gw_sw](gw_sw.md) | Groundwater discharge to channels | mm |
| [sw_gw](sw_gw.md) | Channel seepage to groundwater | mm |
| [sat_excess](sat_excess.md) | Saturation-excess groundwater discharge | mm |
| [soil](soil.md) | Groundwater transferred to the soil profile | mm |
| [lateral](lateral.md) | Net lateral flow between groundwater cells | mm |
| [boundary](boundary.md) | Groundwater exchange across model boundaries | mm |
| [pump_allo](pump_allo.md) | Groundwater pumping for allocation demand | mm |
| [pump_ext](pump_ext.md) | Specified external groundwater pumping | mm |
| [tile](tile.md) | Groundwater discharge through tile drains | mm |
| [reservoir](reservoir.md) | Groundwater exchange with reservoirs | mm |
| [wetland](wetland.md) | Groundwater discharge to wetlands | mm |
| [canal](canal.md) | Groundwater exchange with canals | mm |
| [floodplain](floodplain.md) | Groundwater exchange with floodplains | mm |
| [pond](pond.md) | Recharge-pond seepage to groundwater | mm |
| [phytorem](phytorem.md) | Groundwater uptake by phreatophytes | mm |
| [pump_def](pump_def.md) | Unmet groundwater pumping demand | mm |

## Signs, periods, and limitations

Positive exchange values add groundwater and negative values remove it. `pump_allo` and `pump_def` always print `0` in SWAT+ `dev` (`aa4179fe`) because `gwflow_pump_allo` has no callers ([`wallo_withdraw.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wallo_withdraw.f90#L126-L129)). The wetland component records groundwater entering wetlands, not a two-way net wetland exchange.

The basin records sum normalized daily diagnostics on every simulation day (including `nyskip` warm-up years). Daily values are divided by `bsn%area_tot_ha * 10000` and multiplied by 1000 before accumulation; the denominator is not the sum of active-cell areas. Monthly and yearly accumulators reset at their reporting boundaries. Accumulation runs even when daily file output is disabled ([daily aggregation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L870-L889); [monthly reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1463-L1481); [yearly reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1842-L1860)).

Average annual divides the simulation accumulators by `real(time%nbyr)`, the configured total simulation-year count, rather than `time%yrs_prt` or an independently counted number of printed years ([divisor](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1985); [basin division](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L2051-L2069)). None of the three files are gated by `pco%nyskip` or produce `.csv` variants.

The daily routine adds all 19 numeric terms directly to the yearly and average-annual accumulators. Both include a final partial month. A monthly row requires calendar month end (`time%end_mo == 1`), so the available monthly rows omit those days when summed ([daily accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L900-L959); [period dispatch](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_simulate.f90#L460-L476)).

The longer-period totals inherit daily assignment limitations: repeated per-cell saturation-excess and tile events replace earlier daily values before the basin accumulators receive them, and `dvol` (`vaft_grid - vbef_grid`) excludes channel-exchange (`gw_sw` and `sw_gw`) storage changes because `vbef` is computed after `gwflow_channel_exch` updates cell heads ([`gwflow_channel_exch.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_channel_exch.f90#L102-L105); [`gwflow_simulate.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_simulate.f90#L308-L313)).

These are static source findings. Numerical effects and comparisons with cell/group reports have not been validated by a model run.

[Back to the GWFlow Basin Water Balance index](README.md).
