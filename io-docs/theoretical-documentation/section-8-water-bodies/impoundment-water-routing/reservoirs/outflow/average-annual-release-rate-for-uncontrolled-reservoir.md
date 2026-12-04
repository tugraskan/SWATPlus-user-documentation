# Fixed-Rate and Uncontrolled Reservoir Releases

An uncontrolled release can be represented through a fixed-rate action, an overflow action, or a storage-dependent natural lake relation. The decision table determines when each action applies.

### Source Code Implementation

[res_hydro](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L102-L122) converts the fixed-rate action from m$^3$ s$^{-1}$ to daily volume and implements release above the emergency storage. [res_hydro](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L242-L251) calculates natural-lake release from effective storage above the specified inactive volume. The configured table controls combinations of actions.

### Changes from SWAT 2009

The former average annual release option is represented by the current decision-table rules. The table supplies the applicable rate and thresholds.
