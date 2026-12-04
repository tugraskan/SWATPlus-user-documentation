# Sediment in Water Bodies

Reservoirs and wetland surface stores receive sediment with inflow. Some sediment settles, and part of the remaining suspended load leaves in released water.

* [Sediment mass balance](mass-balance.md)
* [Sediment settling](settling.md)
* [Sediment outflow](sediment-outflow.md)

### Source Code Implementation

[res_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L139-L161) calls the sediment routine in the reservoir decision-table pathway. [wetland_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L180-L210) calls the same sediment routine after evaluating wetland release.
