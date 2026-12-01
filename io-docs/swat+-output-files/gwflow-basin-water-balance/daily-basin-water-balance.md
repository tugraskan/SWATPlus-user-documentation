# Daily GWFlow Basin Water Balance

`gwflow_basin_wb_day.txt` contains a title, column headings, units, and one 31-column basin-wide row per reported day. See the [GWFlow Basin Water Balance index](README.md#how-to-produce-these-files) for activation and print settings.

| Field | Description | Unit |
| --- | --- | --- |
| [jday](jday.md) | Day of year | n/a |
| [mon](mon.md) | Month | n/a |
| [day](day.md) | Day of month | n/a |
| [yr](yr.md) | Calendar year | n/a |
| [unit](unit.md) | Basin identifier, printed as 1 | n/a |
| [gis_id](gis_id.md) | Basin placeholder, printed as 1 | n/a |
| [name](name.md) | Basin name | n/a |
| [ts](ts.md) | Groundwater flow-solution time step | days |
| [vbef](vbef.md) | Groundwater storage at the before-solution checkpoint | mm |
| [vaft](vaft.md) | Groundwater storage after the daily balance | mm |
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
| [error](error.md) | Balance residual relative to ending storage | % |
| [sat_frac](sat_frac.md) | Saturation-excess connection-event count divided by the number of active and boundary cells | fraction |
| [wt_depth](wt_depth.md) | Average depth from ground surface to the water table | m |
| [pump_def](pump_def.md) | Unmet groundwater pumping demand | mm |

The model's units row prints `---` for `ts`, while `gw_time_step` is in days ([header and units](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L82-L89)).

## Signs, normalization, and daily diagnostic limits

Positive exchange values add groundwater and negative values remove it. In particular, `gw_sw`, `gw_et`, `sat_excess`, `soil`, external pumping (`pump_ext`), tile drainage, wetland discharge, and phreatophyte uptake are removal terms in their producers. `sw_gw`, recharge, and pond seepage add groundwater. Reservoir, canal, floodplain, boundary, and lateral exchanges retain their signed directions. `pump_allo` and `pump_def` always print `0` in SWAT+ `dev` (`aa4179fe`) because `gwflow_pump_allo` has no callers (`case ("gwf")` in [`wallo_withdraw.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wallo_withdraw.f90#L126-L129) is empty). The wetland component records groundwater entering wetlands, not a two-way net wetland exchange; seepage into groundwater can follow other source components.

Daily storage and exchange volumes are summed only over cells with `gw_state%stat == 1` and converted to equivalent basin depth in [`gwflow_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L870-L889):

$$d_{\text{mm}} = \frac{\sum_{i:\,\text{stat}(i)=1} V_i}{A_{\text{bsn}} \times 10000} \times 1000$$

where $d_{\text{mm}}$ is the printed depth (`mm`), $V_i$ is the active cell volume (`m3`), and $A_{\text{bsn}}$ is the total basin area `bsn%area_tot_ha` (`ha`, not the sum of active GWFlow cell areas).

The daily mass-balance residual is calculated in m3 before conversion to mm ([`gwflow_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L863-L866)):

$$\text{error} = 100 \times \left(1 - \frac{V_{\text{bef}} + \sum F_{\text{signed}}}{V_{\text{aft}}}\right)$$

where $\text{error}$ is the printed residual (`%`), $V_{\text{bef}}$ is `vbef_grid` (`m3`), $\sum F_{\text{signed}}$ is the sum of all 18 signed exchange volumes excluding `pump_def` (`m3`), and $V_{\text{aft}}$ is `vaft_grid` (`m3`). There is no zero-denominator guard at this division; the percentage is undefined if $V_{\text{aft}} = 0$.

Several source details limit stronger interpretations:

- `vbef` is computed at the start of the lateral-solution section after `gwflow_channel_exch` has already updated cell heads and storage ([checkpoint](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_simulate.f90#L308-L313); [channel head update](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_channel_exch.f90#L102-L105)). The solver excludes `gw_sw` and `sw_gw` from its source/sink sum ([solver sum](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_simulate.f90#L217-L221)), while `error` includes both (`gwsw_grid + swgw_grid`), making `error` nonzero whenever channel–groundwater exchange occurs.
- `pump_allo` and `pump_def` are always `0` because `gwflow_pump_allo` is uncalled ([`wallo_withdraw.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wallo_withdraw.f90#L126-L129)).
- In the HRU-cell branch of `gwflow_gwet`, `max_gwet` is initialized outside the cell loop and overwritten inside it, reducing potential GW ET on subsequent cells connected to the same HRU ([`gwflow_gwet.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_gwet.f90#L87-L90)).
- Saturation-excess and tile diagnostics use per-cell assignment (`=`) rather than accumulation (`+`), so repeated qualifying calls on a cell replace earlier daily values ([saturation excess](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_satexcess.f90#L55); [tile](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_tile.f90#L59)).
- `sat_frac` divides the count of qualifying active channel-cell connection events by `num_active`, which counts cells with `stat > 0` (including `stat = 2` boundary cells). A cell can count more than once, and the ratio can exceed 1 if events outnumber cells in the denominator ([event counter](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_satexcess.f90#L51); [denominator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_read.f90#L533-L538)).
- Daily rows ignore `pco%nyskip`, `pco%day_print`, `pco%int_day`, and `pco%csvout` ([output dispatch](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_simulate.f90#L460)).

The [soil](soil.md), [reservoir](reservoir.md), [wetland](wetland.md), [canal](canal.md), [floodplain](floodplain.md), and [pond](pond.md) pages trace each exchange to its source. In particular, `canal` receives flows only from Recall-diversion and external canals (channel-linked canals never iterate because `gw_chan_canl_info(:)%ncanal` stays `0`), and `pond` measures bed seepage from stored pond water after rainfall and evaporation.

These are static source findings. Numerical effects and comparisons with cell/group reports have not been validated by a model run.

[Back to the GWFlow Basin Water Balance index](README.md).
