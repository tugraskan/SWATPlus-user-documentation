---
description: "Groundwater exchange with canals"
---

# canal

**Code reference:** `canl_grid` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L597)); `gw_hyd_grid_mo%canl` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_module.f90#L135)).

Signed groundwater exchange with canals.

**Unit:** mm.

The daily diagnostic is summed over active cells and divided by the full basin area, then converted from m3 to mm. Monthly and yearly basin values sum these normalized daily diagnostics. Average-annual output divides the simulation accumulator by `real(time%nbyr)`, the configured simulation-year count, rather than `time%yrs_prt` or a separately counted set of reporting years.

Positive values indicate canal water entering groundwater. Negative values indicate groundwater leaving toward a canal. In SWAT+ `dev` (`aa4179fe`), two active routines add signed flow to this cell counter, while channel-linked canals never execute:

- **Recall-diversion canals:** Calculate exchange only when the canal has stored water (`gw_canl_div_info%stor > 0`). Positive seepage is capped at and deducted from that diverted storage ([`gwflow_canal_div.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_canal_div.f90#L77-L121)).
- **External canals:** Use a configured operating day range (`dayb..daye`). Positive seepage is treated as coming from an unlimited external supply ([`gwflow_canal_ext.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_canal_ext.f90#L39-L89)).
- **Channel-linked canals (dormant loop):** [`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_read.f90#L1308-L1324) allocates zero-length `gw_chan_canl_info(:)%canals(0)` arrays and nothing ever populates `gw_chan_canl_info(:)%ncanal`, so the canal loop in [`gwflow_canal.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_canal.f90#L90-L101) runs zero iterations.

Both active routines cap negative exchange (`Q < 0`) at available cell groundwater storage. Neither adds negative groundwater discharge back into `gw_canl_div_info%stor` (unlike `gwflow_canal_div` positive seepage) ([`gwflow_canal_div.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_canal_div.f90#L106-L121)).

The basin accumulators are updated independently of whether daily output is enabled ([normalization and accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L886); [average-annual divisor](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1985)).

[Back to the daily schema](daily-basin-water-balance.md) · [Back to the longer-period schema](longer-period-basin-water-balance.md).
