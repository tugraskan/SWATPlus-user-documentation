# Wetland Precipitation

The wetland balance adds direct precipitation over the HRU area.

$$V_P=10\,P A_{\rm HRU}$$

where $V_P$ is precipitation volume in m$^3$, $P$ is precipitation in mm, and $A_{\rm HRU}$ is the HRU area in ha.

### Source Code Implementation

[wetland_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L55-L77) converts depth using the full HRU area and adds it to wetland storage. The computed inundated area is used separately in the wetland seepage pathway.
