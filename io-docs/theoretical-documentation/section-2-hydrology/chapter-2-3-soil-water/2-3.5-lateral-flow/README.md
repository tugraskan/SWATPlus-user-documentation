# 2:3.5 Lateral Flow

Lateral flow is downslope drainage within the soil. For a layer that can drain, potential lateral flow increases with the depth of drainable water, saturated hydraulic conductivity and slope, and decreases with the length of the lateral flow path.

$$Q_{\rm lat}=0.024\,c_{\rm lat}H K\,\frac{S}{L}$$

where $Q_{\rm lat}$ is potential lateral flow in mm, $c_{\rm lat}$ is a dimensionless coefficient, $H$ is effective saturated thickness in mm, $K$ is saturated hydraulic conductivity in mm h$^{-1}$, $S$ is slope in m m$^{-1}$ and $L$ is the lateral flow length in m.

* [Lateral flow lag](2-3.5.1-lateral-flow-lag.md)

### Source Code Implementation

[swr_percmicro](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L55-L73) computes the effective saturated thickness from excess water and drainable porosity, excludes lateral flow from the first layer, and bounds the result by available water. Both lateral flow and matrix percolation are constrained to the layer excess ([swr_percmicro](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L105-L113)).

### Related literature

[Sloan and Moore (1984)](https://doi.org/10.1029/WR020i012p01815) compare hillslope subsurface stormflow formulations including storage–discharge models. The SWAT+ daily calculation includes its own layer exclusions, coefficients and storage limits.
