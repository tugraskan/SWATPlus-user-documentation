# Channel Characteristics

Bankfull depth is the depth at which water reaches the top of the channel banks. Below that depth, a trapezoid approximates the bed and banks with a flat bottom and two straight sides. At a given depth, this shape determines the area available for flow and the length of the bed and banks in contact with the water. The equations below describe the idealized geometry. The implementation section identifies where the rating curve departs from it.

![Figure 7:1-1: Trapezoidal channel dimensions](../../../.gitbook/assets/new5.jpg)

### In-bank geometry

The bankfull top width includes the horizontal run of both banks. Subtracting those runs gives the bottom width.

$$
W_{\text{b}} = W_{\text{bf}} - 2z_{\text{ch}}D_{\text{bf}} \qquad \text{7:1.1.1}
$$

where $W_{\text{b}}$ is bottom width (m), $W_{\text{bf}}$ is bankfull top width (m), $z_{\text{ch}}$ is horizontal run per unit vertical rise (m/m), and $D_{\text{bf}}$ is bankfull depth (m).

If the specified geometry implies a nonpositive bottom width, a fallback for a positive bankfull width is to use half that width for the bed. Solving for the new side ratio preserves the specified bankfull width and depth.

$$
z_{\text{ch}} = \frac{W_{\text{bf}}-W_{\text{b}}}{2D_{\text{bf}}} \qquad \text{7:1.1.2}
$$

where $z_{\text{ch}}$ is the revised run per unit rise (m/m), $W_{\text{bf}}$ is bankfull top width (m), $W_{\text{b}}$ is the replacement bottom width (m), and $D_{\text{bf}}$ is bankfull depth (m).

At any in-bank depth, each side adds horizontal width in proportion to the depth.

$$
W = W_{\text{b}} + 2z_{\text{ch}}d \qquad \text{7:1.1.3}
$$

where $W$ is width at the water surface (m), $W_{\text{b}}$ is bottom width (m), $z_{\text{ch}}$ is bank run per unit rise (m/m), and $d$ is water depth from the bed (m).

The wetted cross section comprises a central rectangle and two triangles.

$$
A_{\text{ch}} = (W_{\text{b}} + z_{\text{ch}}d)d
$$

where $A_{\text{ch}}$ is the ideal trapezoid's cross-sectional flow area (m²), $W_{\text{b}}$ is bottom width (m), $z_{\text{ch}}$ is bank run per unit rise (m/m), and $d$ is water depth (m).

The wetted perimeter follows the bed and both submerged banks. Each submerged bank is the hypotenuse of a triangle with vertical rise equal to water depth.

$$
P_{\text{ch}} = W_{\text{b}} + 2d\sqrt{1 + z_{\text{ch}}^2}
$$

where $P_{\text{ch}}$ is the ideal trapezoid's wetted perimeter (m), $W_{\text{b}}$ is bottom width (m), $d$ is water depth (m), and $z_{\text{ch}}$ is bank run per unit rise (m/m).

The hydraulic radius measures how much flow area is available per unit of wetted boundary. It enters the [Manning calculation](flow-rate-and-velocity.md) for discharge and velocity.

$$
R = \frac{A}{P} \qquad \text{7:1.1.6}
$$

where $R$ is hydraulic radius (m), $A$ is cross-sectional flow area (m²), and $P$ is wetted perimeter (m).

For a reach with a uniform cross section along its length, the volume below bankfull is the flow area multiplied by reach length.

$$
V_{\text{ch}} = 1000L_{\text{ch}}A_{\text{ch}} \qquad \text{7:1.1.7}
$$

where $V_{\text{ch}}$ is in-bank storage (m³), $L_{\text{ch}}$ is reach length (km), $A_{\text{ch}}$ is in-bank flow area (m²), and 1000 converts kilometres to metres.

### Overbank geometry

Above bankfull, water spreads laterally onto the floodplain. A shallow rise can inundate a wide area when the floodplain sides are gently sloped. The figure illustrates the historical compound cross section, with floodplain benches alongside the main channel.

![Figure 7:1-2: Illustration of flood plain dimensions.](../../../.gitbook/assets/new6.jpg)

The water depth measured from the channel bed includes the full bankfull depth and the overbank depth.

$$
d = D_{\text{bf}} + d_{\text{fp}} \qquad \text{7:1.1.8}
$$

where $d$ is total water depth measured from the channel bed (m), $D_{\text{bf}}$ is bankfull depth (m), and $d_{\text{fp}}$ is water depth above the banks (m).

For an ideal compound section with flat floodplain benches, the area above bankfull is a shallow trapezoid. Its bottom spans the channel opening and the floodplain benches.

$$
A = A_{\text{bf}} + B_{\text{fp}}d_{\text{fp}} + z_{\text{fp}}d_{\text{fp}}^2
$$

where

- $A$ is total cross-sectional flow area (m²).
- $A_{\text{bf}}$ is the cross-sectional area at bankfull (m²).
- $B_{\text{fp}}$ is the full horizontal width at bank level, including the channel opening (m).
- $d_{\text{fp}}$ is water depth above the banks (m).
- $z_{\text{fp}}$ is the horizontal run per unit rise of the outer floodplain sides (m/m).

The wetted boundary above bankfull includes the submerged benches and the outer floodplain sides. The width of the channel opening at bank level is an internal boundary between the in-bank and overbank water.

$$
P = P_{\text{bf}} + B_{\text{bench}} + 2d_{\text{fp}}\sqrt{1 + z_{\text{fp}}^2}
$$

where

- $P$ is the total wetted perimeter (m).
- $P_{\text{bf}}$ is the wetted perimeter at bankfull (m).
- $B_{\text{bench}}$ is the combined horizontal width of the floodplain benches outside the bankfull channel (m).
- $d_{\text{fp}}$ is water depth above the banks (m).
- $z_{\text{fp}}$ is the horizontal run per unit rise of the outer floodplain sides (m/m).

### Source Code Implementation

#### Reading and initialization

[`sd_hydsed_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_read.f90#L54-L64) reads each hydraulic and sediment row into the ordered `swatdeg_hydsed_data` type in [`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_module.f90#L18-L42). The column labelled `wd_rto` occupies the `sinu` position. [`sd_channel_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_read.f90#L275-L296) resolves both hydraulic and sediment/nutrient records against `hydc`, and the nutrient record against `nutc`.

[`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L75-L105) replaces `chs < 1.e-9` with `1.e-6`, raises `chn < 0.01` to `0.01` and raises `sinu < 1.05` to `1.05`. It caps `fps` at `chs` first, then replaces the result with `1.e-5` if it is at or below `1.e-6`. The second assignment can therefore leave `fps` above `chs`. For example, with `chs = 1.e-6`, the final `fps` is `1.e-5`. The local `fps = 4.` assignment in [`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L127-L146) does not set the stored floodplain slope.

The headcut fields `hc_kh`, `hc_hgt`, and `hc_ini` initialize from the zero-valued `gully(0)` record allocated in [`sd_channel_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_read.f90#L38-L49) and defined in [`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_module.f90#L112-L118). With these defaults, `hc_co` is set to zero ([`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L103-L125)). Calibration has separate assignments for the three stored fields in [`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L747-L757).

#### Rating curve

[`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L131-L146) applies the bottom-width fallback to its local geometry and saves the bottom width. [`sd_rating_curve.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L27-L33) repeats the check and overwrites the stored `chss` when the calculated bottom width is zero or negative. It uses half the bankfull width bounded below by zero, then solves equation 7:1.1.2.

```fortran
      b = sd_ch(i)%chw - 2. * sd_ch(i)%chd * sd_ch(i)%chss
      !! check if bottom width (b) is < 0
      if (b <= 0.) then
        b = .5 * sd_ch(i)%chw
        b = Max(0., b)
        sd_ch(i)%chss = (sd_ch(i)%chw - b) / (2. * sd_ch(i)%chd)
      end if
```

The curve has four points at 0.1, 1.0, 1.2 and 2.0 times bankfull depth. At the two in-bank points, [`sd_rating_curve.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L35-L63) treats `chss` as run per rise when computing top width. The wetted perimeter uses its reciprocal. Its area assignment is `a = b * dep + dep / sd_ch(i)%chss`. Under the reciprocal convention, the triangular term would require depth squared, so the implemented side term also has inconsistent units. These are departures from the ideal area and perimeter equations above. A zero `chss` can reach both divisions because it passes the bottom-width check when `chw` is positive. [`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L148-L171) repeats the same area and perimeter expressions to initialize Muskingum's storage time constant.

At the two overbank points, [`sd_rating_curve.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L65-L87) uses `fps` as rise per run. It adds the two outer side lengths to the stored bankfull perimeter and adds a rectangle of width `b` and two triangles to the stored bankfull flow area. The top width grows from bankfull top width, so the reported flow area and width use different base widths. Channel storage remains at the bankfull value and floodplain storage is computed as overbank top width times excess depth times reach length, with a kilometre-to-metre conversion. At all four points the stored `surf_area` multiplies width in metres by reach length in kilometres without that conversion, despite being declared in square metres ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_module.f90#L225-L232)). Discharge and velocity use channel roughness at the in-bank points and floodplain roughness at the overbank points. Both use the channel's longitudinal slope in [`qman.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/qman.f90#L1-L24).

[`rcurv_interp_flo.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rcurv_interp_flo.f90#L15-L36) obtains hydraulic properties from discharge by interpolating between curve points and applying endpoint scaling outside the tabulated range. The overbank sediment routine separately scales the bankfull discharge by `bankfull_flo` ([`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L108-L138)). A value at or below `1.e-6` becomes zero at initialization, and an earlier calculation in that routine divides peak discharge by the scaled bankfull discharge before a later expression sets the operative overbank fraction.

| Input | How SWAT+ uses it |
| --- | --- |
| [`wd`](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) | Bankfull top width (m), stored as `chw`. |
| [`dp`](../../../introduction-1/channels/hyd-sed-lte.cha/dp.md) | Bankfull depth (m), stored as `chd`. |
| [`side_slp`](../../../introduction-1/channels/hyd-sed-lte.cha/side_slp.md) | Stored as `chss` and used as run per rise in bottom and top widths. The rating curve overwrites it if the implied bottom width is nonpositive and reads it reciprocally in the in-bank perimeter calculation. |
| [`len`](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) | Reach length (km), stored as `chl`. The daily dispatcher bypasses reach routing at or below 0.001 km ([`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L374-L382)). |
| [`slp`](../../../introduction-1/channels/hyd-sed-lte.cha/slp.md) | Longitudinal channel slope (m/m), stored as `chs`. Values strictly below `1.e-9` become `1.e-6`. |
| [`mann`](../../../introduction-1/channels/hyd-sed-lte.cha/mann.md) | In-bank Manning roughness `chn`, raised to `0.01` if lower. |
| [`wd_rto`](../../../introduction-1/channels/hyd-sed-lte.cha/wd_rto.md) | Read as sinuosity `sinu`, a dimensionless ratio of channel length to straight-line length, with a minimum of `1.05`. It affects the bend-velocity term in bank erosion ([`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L217-L230)). |
| [`fps`](../../../introduction-1/channels/hyd-sed-lte.cha/fps.md) | Floodplain side slope (rise/run), used in the overbank area, perimeter and top-width equations. The channel-slope cap and small-value replacement are applied in that order. |
| [`fpn`](../../../introduction-1/channels/hyd-sed-lte.cha/fpn.md) | Manning roughness used at the two rating-curve points above bankfull. |
| [`bankfull_flo`](../../../introduction-1/channels/hyd-sed-lte.cha/bankfull_flo.md) | Dimensionless multiplier on rating-curve bankfull discharge for the overbank sediment calculation. Values at or below `1.e-6` become zero. |
| [`cha_hyd`](../../../introduction-1/channels/channel-lte.cha/cha_hyd.md) | Names the hydraulic record and also supplies the name used for the sediment/nutrient lookup. |
| [`sed_nut.cha`](../../../introduction-1/channels/sed_nut.cha/README.md) | Supplies the peak-flow ratio and sediment/nutrient properties. Names are matched against `hydc`. The `cha_sed` column does not select this record. |

### Changes from SWAT 2009

SWAT 2009 assumed a 2:1 run-to-rise ratio for the channel banks, a 4:1 ratio for the outer floodplain sides, and a floodplain bottom width five times the bankfull channel width. The pinned SWAT+ rating curve takes both side slopes from input and uses the expressions described above. The illustrated floodplain benches and the historical compound-section area and perimeter equations 7:1.1.9 and 7:1.1.10 describe the earlier geometry. The five-width assumption still appears in a separate floodplain area estimate for overbank sediment processes ([`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L137-L153)).

The ideal in-bank area and perimeter shown here correspond to historical equations 7:1.1.4 and 7:1.1.5. The numbered displays above identify historical relationships that still hold in the pinned calculation.

### Related literature

- Chow, V. T. (1959). *Open-Channel Hydraulics*. McGraw-Hill. Defines cross-sectional geometry and hydraulic radius for open-channel flow.
- Neitsch, S. L., et al. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*, TR-406, pp. 429–431. Documents the inherited cross-section figures and historical equations. [SWAT 2009 channel characteristics](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=457).
