# Measured Daily Outflow

Observed discharge can prescribe a reservoir release when reproducing a period of known operations. Daily records retain day-to-day changes. A monthly or annual average represents a constant daily rate within its period and smooths out peaks and short interruptions.

If observations are reported as mean discharge in cubic metres per second, convert them to a volume for one day.

$$
V_{\text{meas}} = 86400 q_{\text{obs}} \qquad \text{8:1.1.8}
$$

where $V_{\text{meas}}$ is prescribed release volume for one day ($\text{m}^3$), $q_{\text{obs}}$ is observed mean discharge ($\text{m}^3\,\text{s}^{-1}$), and 86400 is the number of seconds in a day.

With the prescribed release acting alone and no lag, actual release is bounded by available water.

$$
V_{\text{out}} = \min\!\bigl(V_{\text{avail}},\,\max(0,V_{\text{meas}})\bigr)
$$

where $V_{\text{out}}$ is actual outflow over the day ($\text{m}^3$), $V_{\text{avail}}$ is carried storage plus routed inflow and direct rain minus any prior withdrawals ($\text{m}^3$), and $V_{\text{meas}}$ is the prescribed daily release volume ($\text{m}^3$).

A reservoir can release less than prescribed on days when it runs short of water. The discharge record supplies water outflow only. Sediment and solute export are calculated from the reservoir's simulated constituent stores.

### Source Code Implementation

[`dtbl_res_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dtbl_res_read.f90#L90-L96) resolves `file_pointer` against the names in `recall_db.rec` and stores the matching row index as `act_typ`. The release action uses that index directly in the separate `recall.rec` time-series array. The desired series must have the numeric ID equal to the matching database row index. [`recall_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_read.f90#L163-L172) reads daily, monthly, and annual records into `recall%hd` without converting the flow field. Supply that field as a daily water volume for reservoir release. For monthly or annual totals, divide by the number of days represented before supplying an average daily volume.

[`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L229-L240) reads `flo` at the day-of-year index for `typ=1`, month for `typ=2`, or first record of the simulation year for `typ=3`. It adds one `nstep` share on each pass and floors the running release at zero. The action reads only the volume field. [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L146-L161) applies smoothing where configured, and [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L177-L185) caps the water release against storage following direct precipitation.

| Input | How SWAT+ uses it |
| --- | --- |
| [`option`](../../../../../introduction-1/decision-tables/res_rel.dtl/option.md) | Set to `meas` to read prescribed reservoir releases from a `recall` object |
| [`file_pointer`](../../../../../introduction-1/decision-tables/res_rel.dtl/file_pointer.md) | Matches a name in `recall_db.rec`. Its row index becomes the numeric ID of the release series in `recall.rec`. |
| [`recall_db.rec`](../../../../../introduction-1/point-sources-and-inlets/recall_db.rec/README.md) | Name and row position matched by `file_pointer` |
| [`recall.rec`](../../../../../introduction-1/point-sources-and-inlets/recall.rec/README.md) | Supplies daily (`typ=1`), monthly (`typ=2`), or annual (`typ=3`) release volumes ($\text{m}^3/\text{d}$) |
| [`rel`](../../../../../introduction-1/reservoirs/reservoir.res/rel.md) | Links the reservoir to the `res_rel.dtl` decision table invoking `meas` |

### Changes from SWAT 2009

SWAT 2009 configured separate daily and monthly measured-release methods and converted input discharge from cubic metres per second. SWAT+ uses the `meas` decision-table action for daily, monthly, or annual `recall` records and takes the daily volume directly from the record.
