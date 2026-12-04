# Muskingum Routing Method

The Muskingum method estimates release from the current inflow and the previous routing interval's inflow and outflow. For each routing interval,

$$V_{\rm out}=C_1V_{\rm in}+C_2V_{\rm in,prev}+C_3V_{\rm out,prev}$$

where the $V$ terms are interval volumes in m$^3$ and $C_1$, $C_2$ and $C_3$ are routing coefficients.

* [Variable storage routing](variable-storage-routing-method.md)

### Source Code Implementation

[ch_rtmusk](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L89-L119) sets the routing interval and distributes sub-daily inflow. At basin routing option one, [ch_rtmusk](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L129-L148) applies the three coefficients, bounds the result between zero and available storage, and saves the interval inflow and outflow. Empty storage resets the previous-volume states.

### Related literature

Chow, Maidment, and Mays (1988), chapter 8, give the three-coefficient Muskingum routing form. The implementation above applies the bounds and timestep settings used in SWAT+.
