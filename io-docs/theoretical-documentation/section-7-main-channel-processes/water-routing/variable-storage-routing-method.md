# Variable Storage Routing Method

Variable storage routing releases a fraction of water stored in the reach. The fraction uses routing-interval duration and travel time from the previous outflow.

$$f=\min\left(1,\frac{2 c_s\Delta t}{2T_{\rm prev}+\Delta t}\right)$$

where $f$ is the released fraction, $c_s$ is the routing coefficient, $\Delta t$ is the routing interval in hours and $T_{\rm prev}$ is previous outflow travel time in hours.

### Source Code Implementation

[ch_rtmusk](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L139-L155) uses variable storage when the routing option is outside the Muskingum branch. The executable expression using the previous outflow travel time overwrites an earlier expression using both inflow and outflow travel times. [ch_rtmusk](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L159-L186) routes the resulting release and updates travel-time and storage states.

See [Variable-storage coefficient](../../../introduction-1/basin-1/parameters.bsn/scoef.md) for setup.
