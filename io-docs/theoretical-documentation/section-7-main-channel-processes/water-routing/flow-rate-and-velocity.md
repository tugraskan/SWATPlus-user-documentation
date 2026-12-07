# Flow Rate and Velocity

A reach rating curve relates water depth to discharge, velocity, storage, and travel time. In steady, uniform open-channel flow, gravity drives the current and friction along the wetted boundary resists it. A deeper flow can carry more water because it has a larger cross section and usually more flow area per metre of wetted boundary.

$$
R = \frac{A}{P}
$$

where $R$ is hydraulic radius (m), $A$ is the cross-sectional area occupied by water (m²), and $P$ is the wetted perimeter along the bed and banks (m).

Manning's equation gives the discharge. Dividing discharge by flow area gives the cross-sectional mean velocity.

$$
Q = \frac{A R^{2/3} S^{1/2}}{n} \qquad \text{7:1.2.1}
$$

where

- $Q$ is discharge (m³/s).
- $A$ is wetted cross-sectional area (m²).
- $R$ is hydraulic radius (m).
- $S$ is the longitudinal slope (m/m), used as the energy slope for uniform flow.
- $n$ is the Manning roughness coefficient in SI units ($\text{s}\,\text{m}^{-1/3}$).

$$
v = \frac{R^{2/3} S^{1/2}}{n} \qquad \text{7:1.2.2}
$$

where $v$ is mean velocity (m/s), $R$ is hydraulic radius (m), $S$ is slope (m/m), and $n$ is Manning roughness ($\text{s}\,\text{m}^{-1/3}$).

At the two in-bank rating points, water volume is the wetted area multiplied by reach length. Rearranging gives the area for a uniform in-bank section.

$$
A = \frac{V}{1000 L} \qquad \text{7:1.2.3}
$$

where $A$ is wetted cross-sectional area (m²), $V$ is in-bank storage (m³), and $L$ is reach length (km). The factor 1000 converts kilometres to metres.

At each rating point the travel time represents how long water moving at the calculated mean velocity would take to traverse the reach.

$$
T = \frac{L}{3.6 v}
$$

where $T$ is reach travel time (h), $L$ is reach length (km), and $v$ is mean velocity (m/s). The factor 3.6 converts m/s to km/h.

The curve uses two in-bank depths, one-tenth of bankfull and bankfull, and two overbank depths, 1.2 and 2 times bankfull. The overbank points combine the channel and floodplain flow areas, with floodplain roughness applied to the combined section. Values between points are interpolated. See [Channel Characteristics](channel-characteristics.md) for the cross-sectional geometry.

The daily mean inflow rate smooths short peaks that matter for sediment movement and [overbank flow](floodplain-exchange.md). The reach peak estimate scales the mean with an area-dependent ratio. All else equal, the area term increases the estimated peak more in a small drainage area than in a large one.

$$
Q_{\text{peak}} = r_{\text{peak}} \left[1 + 2.66 \left(\frac{A_{\text{drain}}}{1\,\text{km}^2}\right)^{-0.3}\right] \frac{V_{\text{in}}}{\Delta t}
$$

where

- $Q_{\text{peak}}$ is the estimated daily peak inflow rate (m³/s).
- $r_{\text{peak}}$ is a dimensionless reach multiplier.
- $A_{\text{drain}}$ is the positive contributing drainage area assigned to the reach (km²).
- $V_{\text{in}}$ is the volume entering the reach before direct channel rainfall and wetland diversion (m³).
- $\Delta t$ is the daily interval (86,400 s).

### Source Code Implementation

[`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L76-L107) copies the hydraulic and sediment parameters and applies initialization limits. [`sd_rating_curve.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L27-L63) constructs the in-bank points and [`sd_rating_curve.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L65-L88) constructs the overbank points. Both use `chs` as the longitudinal slope. At each point, [`qman.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/qman.f90#L15-L24) evaluates the Manning form with an exponent of `.6666` and a denominator of `n + .001`. Passing an area of `1.` gives velocity.

The in-bank area and perimeter in [`sd_rating_curve.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L27-L49) use different side-slope conventions from the in-bank top width, and the area expression is missing a factor of depth in its side term. Above bankfull, the added cross-sectional area uses the channel bottom width as its base, while the top width expands from the bankfull top width. Overbank storage is computed from top width times excess depth times reach length, plus bankfull channel storage. The stored `surf_area` field multiplies width in metres by length in kilometres without converting the latter. These details affect how the numerical rating points compare with ideal trapezoidal geometry.

[`rcurv_interp_flo.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rcurv_interp_flo.f90#L15-L37) looks up hydraulic properties by discharge. [`rcurv_interp_dep.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rcurv_interp_dep.f90#L15-L37) uses the same approach with depth, including when initializing storage in [`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L214-L228). [`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_module.f90#L948-L981) scales entries from the first point below the tabulated range and linearly blends adjacent entries within the range. At or above the last point it scales entries in proportion to the requested discharge or depth relative to that point. Both lookup routines hold travel time at the nearest endpoint outside the tabulated range.

[`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L81-L106) estimates `peakrate` from `ht1%flo` when incoming flow exceeds `1.e-6` m³, using `ob(icmd)%area_ha / 100.` for area in km². It interpolates `rcurv%vel` at the estimated peak and separately recalculates `rttime` as length divided by that velocity with the unit conversion in the travel-time equation. This recalculated time can differ from the time interpolated from the curve. Direct rainfall is added after the peak and velocity calculations.

| Input | How SWAT+ uses it |
| --- | --- |
| [`mann`](../../../introduction-1/channels/hyd-sed-lte.cha/mann.md) | In-bank Manning coefficient `chn`. Values below `.01` are raised to `.01` at initialization, before the Manning denominator offset. |
| [`slp`](../../../introduction-1/channels/hyd-sed-lte.cha/slp.md) | Longitudinal slope at all four points. Values below `1.e-9` become `1.e-6`. |
| [`len`](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) | Reach length in km for rating-curve storage and travel time. |
| [`wd`](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) | Bankfull top width for the rating-curve geometry. |
| [`dp`](../../../introduction-1/channels/hyd-sed-lte.cha/dp.md) | Bankfull depth anchoring all four rating points. |
| [`side_slp`](../../../introduction-1/channels/hyd-sed-lte.cha/side_slp.md) | Main-channel side-slope input. The rating-curve builder can replace `chss` if the calculated bottom width is nonpositive. |
| [`fps`](../../../introduction-1/channels/hyd-sed-lte.cha/fps.md) | Controls overbank geometry. Initialization first caps it at `chs` and then replaces values at or below `1.e-6` with `1.e-5`. |
| [`fpn`](../../../introduction-1/channels/hyd-sed-lte.cha/fpn.md) | Manning coefficient for the entire wetted cross section at the two overbank points. |
| [`pk_rto`](../../../introduction-1/channels/sed_nut.cha/pk_rto.md) | Reach multiplier applied in the daily peak estimate. |
| [`adj_pkrt_sed`](../../../introduction-1/basin-1/parameters.bsn/adj_pkrt_sed.md) | Supplies the basin NRCS peak-runoff factor `bsn_prm%prf`. The main-channel peak estimate here uses the reach multiplier. |

### Changes from SWAT 2009

SWAT 2009 derived flow depth by inverting the channel geometry from stored volume, then evaluated Manning's equation at that depth. SWAT+ retains the Manning relationships and the in-bank volume-to-area relation at the tabulated points. It obtains intermediate hydraulic properties from the four-point rating curve, so the analytical depth inversions from equations 7:1.2.4 and 7:1.2.5 do not describe that lookup.

### Related literature

- Chow, V. T. (1959). *Open-Channel Hydraulics*. McGraw-Hill. Background on uniform flow, hydraulic radius, and Manning's equation.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*, TR-406, section 7:1.2. The earlier formulation for Manning flow and depth. [SWAT 2009 theory](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=460)
