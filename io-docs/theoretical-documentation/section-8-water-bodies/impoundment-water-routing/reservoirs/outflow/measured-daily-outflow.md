# Measured Reservoir Outflow

A measured release can be supplied as a daily, monthly or annual recall series. The release action uses the active date to select the corresponding record.

### Source Code Implementation

The measured release action in [res_hydro](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L229-L240) selects the daily index, monthly index, or first record for the simulation year according to recall type. The selected stored volume is divided by the number of simulation steps and added at each step. The final reservoir balance bounds the total release by available storage ([res_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L178-L185)).

See [Recall input](../../../../../introduction-1/point-sources-and-inlets/recall.rec/README.md) for setup.

### Changes from SWAT 2009

Daily, monthly and annual measured values are handled by the same release action and documented together.
