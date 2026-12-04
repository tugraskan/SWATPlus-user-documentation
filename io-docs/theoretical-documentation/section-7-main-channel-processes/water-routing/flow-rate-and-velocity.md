# Flow Rate and Velocity

The rating curve uses the Manning formula to estimate flow rate and velocity.

$$Q=\frac{A R_h^{2/3}\sqrt{S}}{n},\qquad v=\frac{Q}{A}$$

where $Q$ is discharge in m$^3$ s$^{-1}$, $A$ is wetted cross-sectional area in m$^2$, $R_h$ is hydraulic radius in m, $S$ is slope in m m$^{-1}$, $n$ is Manning roughness and $v$ is velocity in m s$^{-1}$.

### Source Code Implementation

[sd_rating_curve](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L45-L55) evaluates discharge with cross-sectional area and evaluates velocity using unit area and the same hydraulic radius. Travel time in hours is reach length in km divided by 3.6 times velocity. Above bankfull, [sd_rating_curve](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L77-L87) uses the floodplain roughness. [ch_rtmusk](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L129-L161) interpolates the stored curve for inflow and outflow rates.
