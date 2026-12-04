# Reservoirs

A reservoir exchanges water with connected objects, the atmosphere and the underlying soils or groundwater. Its storage balance is

$$V_t=V_{t-1}+I+P-Q-E-L-W$$

where $V$ is storage and $I$, $P$, $Q$, $E$, $L$ and $W$ are inflow, precipitation, release, evaporation, seepage and withdrawal volumes in m$^3$.

* [Surface area](surface-area.md)
* [Precipitation](precipitation.md)
* [Evaporation](evaporation.md)
* [Seepage](seepage.md)
* [Outflow](outflow/README.md)

### Source Code Implementation

[res_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L39-L68) checks the activation date, adds routed inflow and invokes any water allocation. [res_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L138-L205) determines release, then updates storage with precipitation and the bounded outflow, evaporation and seepage deductions. Output area is recalculated from the resulting volume.
