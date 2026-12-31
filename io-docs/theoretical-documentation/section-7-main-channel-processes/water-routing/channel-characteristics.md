# Channel Characteristics

A main channel, or reach, is represented with a trapezoidal cross section: a flat bottom and two straight banks. Bankfull depth is the depth at which water reaches the top of those banks. At a given depth, this shape sets the area available for flow and the length of bed and bank in contact with the water. The channel width and depth at bankfull, length, side slopes, longitudinal slope, and Manning's roughness are user inputs.

![Figure 7:1-1: Trapezoidal channel dimensions](../../../.gitbook/assets/new5.jpg)

### In-bank geometry

The bankfull top width includes the horizontal run of both banks. Subtracting those runs gives the bottom width:

$$
W_{\text{b}} = W_{\text{bf}} - 2z_{\text{ch}}D_{\text{bf}} \qquad \text{7:1.1.1}
$$

where:

- $W_{\text{b}}$ is the bottom width (m).
- $W_{\text{bf}}$ is the bankfull top width (m).
- $z_{\text{ch}}$ is the horizontal run of each bank per unit vertical rise (m/m).
- $D_{\text{bf}}$ is the bankfull depth (m).

If the specified dimensions give a bottom width of zero or less, the bottom width is set to half the bankfull width, and the side slope is recalculated so that the bankfull width and depth are preserved:

$$
z_{\text{ch}} = \frac{W_{\text{bf}}-W_{\text{b}}}{2D_{\text{bf}}} \qquad \text{7:1.1.2}
$$

where:

- $z_{\text{ch}}$ is the revised run per unit rise (m/m).
- $W_{\text{bf}}$ is the bankfull top width (m).
- $W_{\text{b}}$ is the replacement bottom width (m).
- $D_{\text{bf}}$ is the bankfull depth (m).

At any depth below bankfull, each bank adds horizontal width in proportion to the depth:

$$
W = W_{\text{b}} + 2z_{\text{ch}}d \qquad \text{7:1.1.3}
$$

where:

- $W$ is the width at the water surface (m).
- $W_{\text{b}}$ is the bottom width (m).
- $z_{\text{ch}}$ is the bank run per unit rise (m/m).
- $d$ is the water depth above the bed (m).

The wetted cross section is a central rectangle plus two triangles:

$$
A_{\text{ch}} = (W_{\text{b}} + z_{\text{ch}}d)d \qquad \text{7:1.1.4}
$$

where:

- $A_{\text{ch}}$ is the cross-sectional flow area (m²).
- $W_{\text{b}}$ is the bottom width (m).
- $z_{\text{ch}}$ is the bank run per unit rise (m/m).
- $d$ is the water depth (m).

The wetted perimeter follows the bed and both submerged banks. Each submerged bank is the hypotenuse of a triangle whose vertical side equals the water depth:

$$
P_{\text{ch}} = W_{\text{b}} + 2d\sqrt{1 + z_{\text{ch}}^2} \qquad \text{7:1.1.5}
$$

where:

- $P_{\text{ch}}$ is the wetted perimeter (m).
- $W_{\text{b}}$ is the bottom width (m).
- $d$ is the water depth (m).
- $z_{\text{ch}}$ is the bank run per unit rise (m/m).

The hydraulic radius is the flow area per unit length of wetted boundary. It enters the [Manning equation](flow-rate-and-velocity.md) for discharge and velocity:

$$
R = \frac{A}{P} \qquad \text{7:1.1.6}
$$

where:

- $R$ is the hydraulic radius (m).
- $A$ is the cross-sectional flow area (m²).
- $P$ is the wetted perimeter (m).

For a reach with a uniform cross section, the volume of water below bankfull is the flow area multiplied by the reach length:

$$
V_{\text{ch}} = 1000L_{\text{ch}}A_{\text{ch}} \qquad \text{7:1.1.7}
$$

where:

- $V_{\text{ch}}$ is the in-bank storage (m³).
- $L_{\text{ch}}$ is the reach length (km).
- $A_{\text{ch}}$ is the in-bank flow area (m²).
- 1000 converts kilometers to meters.

### Overbank geometry

Above bankfull, water spreads laterally onto the floodplain, and a small rise in stage can flood a wide area when the floodplain sides are gently sloped. The floodplain sides rise directly from the top of the channel banks, without flat benches. Figure 7:1-2 compares this cross section with the SWAT 2009 compound section.

![Figure 7:1-2: Overbank channel and floodplain cross-section geometry: (a) SWAT+ rating-curve section without benches and (b) historical SWAT 2009 compound section with floodplain benches.](../../../.gitbook/assets/Figure_7-1-2.svg)

The water depth measured from the channel bed is the bankfull depth plus the depth above the banks:

$$
d = D_{\text{bf}} + d_{\text{fp}} \qquad \text{7:1.1.8}
$$

where:

- $d$ is the total water depth above the channel bed (m).
- $D_{\text{bf}}$ is the bankfull depth (m).
- $d_{\text{fp}}$ is the water depth above the banks (m).

The flow area above bankfull adds a trapezoid whose base is the bankfull top width:

$$
A = A_{\text{bf}} + W_{\text{bf}}d_{\text{fp}} + z_{\text{fp}}d_{\text{fp}}^2 \qquad \text{7:1.1.9}
$$

where:

- $A$ is the total cross-sectional flow area (m²).
- $A_{\text{bf}}$ is the cross-sectional area at bankfull (m²).
- $W_{\text{bf}}$ is the bankfull top width (m).
- $d_{\text{fp}}$ is the water depth above the banks (m).
- $z_{\text{fp}}$ is the horizontal run per unit rise of the floodplain sides (m/m).

The wetted perimeter adds the two submerged floodplain sides:

$$
P = P_{\text{bf}} + 2d_{\text{fp}}\sqrt{1 + z_{\text{fp}}^2} \qquad \text{7:1.1.10}
$$

where:

- $P$ is the total wetted perimeter (m).
- $P_{\text{bf}}$ is the wetted perimeter at bankfull (m).
- $d_{\text{fp}}$ is the water depth above the banks (m).
- $z_{\text{fp}}$ is the horizontal run per unit rise of the floodplain sides (m/m).

The water surface widens on both sides as the water rises:

$$
W = W_{\text{bf}} + 2z_{\text{fp}}d_{\text{fp}} \qquad \text{7:1.1.11}
$$

where:

- $W$ is the width at the water surface (m).
- $W_{\text{bf}}$ is the bankfull top width (m).
- $z_{\text{fp}}$ is the horizontal run per unit rise of the floodplain sides (m/m).
- $d_{\text{fp}}$ is the water depth above the banks (m).

The input file gives the floodplain side slope as rise per unit run, which is the reciprocal of $z_{\text{fp}}$.

### Source Code Implementation

SWAT+ does not evaluate these equations at every time step. During initialization, [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L27-L88) builds a four-point rating curve for each channel at 0.1, 1.0, 1.2 and 2.0 times bankfull depth, and later routines interpolate it (see [Flow Rate and Velocity](flow-rate-and-velocity.md)).

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Bottom width | 7:1.1.1 | Direct. |
| Bottom-width fallback | 7:1.1.2 | Direct. Half the bankfull width is bounded below by zero, and the stored side slope is overwritten. |
| In-bank top width | 7:1.1.3 | Direct at the two in-bank points. |
| In-bank area and perimeter | 7:1.1.4, 7:1.1.5 | Transformed; see known implementation issues below. |
| Hydraulic radius | 7:1.1.6 | Direct, using the implemented area and perimeter. |
| In-bank storage | 7:1.1.7 | Direct, using the implemented area. |
| Total depth | 7:1.1.8 | Direct at the two overbank points, with depth above the banks of 0.2 and 1.0 times bankfull depth. |
| Overbank area | 7:1.1.9 | Transformed; see known implementation issues below. |
| Overbank perimeter and top width | 7:1.1.10, 7:1.1.11 | Direct, with the side slope read as rise per run. |

**Bottom width — direct.** [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L27-L33) applies equations 7:1.1.1 and 7:1.1.2 and saves the revised side slope in the channel record:

```fortran
      b = sd_ch(i)%chw - 2. * sd_ch(i)%chd * sd_ch(i)%chss
      !! check if bottom width (b) is < 0
      if (b <= 0.) then
        b = .5 * sd_ch(i)%chw
        b = Max(0., b)
        sd_ch(i)%chss = (sd_ch(i)%chw - b) / (2. * sd_ch(i)%chd)
      end if
```

[sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L131-L141) repeats the same check on local variables and stores the bottom width before calling the rating-curve routine.

**In-bank area and perimeter — transformed.** The top width uses the side slope as run per rise, but the area and perimeter in [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L40-L49) evaluate

$$
A_{\text{code}} = W_{\text{b}}d + \frac{d}{z_{\text{ch}}}, \qquad P_{\text{code}} = W_{\text{b}} + 2d\sqrt{1 + z_{\text{ch}}^{-2}}
$$

where:

- $A_{\text{code}}$ is the implemented flow area.
- $P_{\text{code}}$ is the implemented wetted perimeter (m).
- $W_{\text{b}}$ is the bottom width (m).
- $d$ is the water depth (m).
- $z_{\text{ch}}$ is the stored side slope (m/m).

 In-bank storage then follows equation 7:1.1.7 from this area:

```fortran
        p = b + 2. * Sqrt(dep ** 2 * (1. + 1. / (sd_ch(i)%chss ** 2)))
        a = b * dep + dep / sd_ch(i)%chss
        rh = a / p
        ch_rcurv(i)%elev(i_dep)%dep = dep
        ch_rcurv(i)%elev(i_dep)%wet_perim = p
        ch_rcurv(i)%elev(i_dep)%xsec_area = a

        ch_rcurv(i)%elev(i_dep)%top_wid = b + 2. * dep * sd_ch(i)%chss
        ch_rcurv(i)%elev(i_dep)%surf_area = ch_rcurv(i)%elev(i_dep)%top_wid * sd_ch(i)%chl
        ch_rcurv(i)%elev(i_dep)%vol = a * sd_ch(i)%chl * 1000.
```

The same area and perimeter expressions set the Muskingum storage constants in [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L150-L166).

**Overbank geometry — transformed.** At the two overbank points, [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L72-L84) treats the floodplain side slope $s_{\text{fp}}$ as rise per run and evaluates

$$
A_{\text{code}} = A_{\text{bf}} + W_{\text{b}}d_{\text{fp}} + \frac{d_{\text{fp}}^2}{s_{\text{fp}}}, \qquad P_{\text{code}} = P_{\text{bf}} + 2d_{\text{fp}}\sqrt{1 + s_{\text{fp}}^{-2}}, \qquad W_{\text{code}} = W_{\text{bf}} + \frac{2d_{\text{fp}}}{s_{\text{fp}}}
$$

where:

- $A_{\text{code}}$ is the implemented flow area above bankfull (m²).
- $P_{\text{code}}$ is the implemented wetted perimeter (m).
- $W_{\text{code}}$ is the implemented top width (m).
- $A_{\text{bf}}$, $P_{\text{bf}}$, and $W_{\text{bf}}$ are the bankfull area (m²), perimeter (m), and top width (m).
- $W_{\text{b}}$ is the bottom width (m).
- $d_{\text{fp}}$ is the water depth above the banks (m).
- $s_{\text{fp}}$ is the floodplain side slope (m/m, rise per run).

The perimeter and top width match the equations above. Channel storage stays at the bankfull value, and floodplain storage is the top width times the depth above the banks times the reach length:

```fortran
        p = p_bf + 2. * Sqrt(dep ** 2 * (1. + 1. / (sd_ch(i)%fps ** 2)))
        !! flood plain cross section area - dep*width = dep^2 / slope (slope = dep/width)
        a = a_bf + b * dep + dep ** 2 / sd_ch(i)%fps
        rh = a / p
        ifp_dep = i_dep + 2
        ch_rcurv(i)%elev(ifp_dep)%dep = (1. + frac_abov) * sd_ch(i)%chd
        ch_rcurv(i)%elev(ifp_dep)%wet_perim = p
        ch_rcurv(i)%elev(ifp_dep)%xsec_area = a
        ch_rcurv(i)%elev(ifp_dep)%top_wid = sd_ch(i)%chw + 2. * dep / sd_ch(i)%fps
        ch_rcurv(i)%elev(ifp_dep)%surf_area = ch_rcurv(i)%elev(ifp_dep)%top_wid * sd_ch(i)%chl
        ch_rcurv(i)%elev(ifp_dep)%vol_ch = vol_bf
        ch_rcurv(i)%elev(ifp_dep)%vol_fp = ch_rcurv(i)%elev(ifp_dep)%top_wid * dep * sd_ch(i)%chl * 1000.
        ch_rcurv(i)%elev(ifp_dep)%vol = vol_bf + ch_rcurv(i)%elev(ifp_dep)%vol_fp
```

During initialization, [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L99-L101) caps the floodplain side slope at the channel's longitudinal slope and then replaces values at or below 10⁻⁶ with 10⁻⁵, so the floodplain sides are usually very flat and a small rise above bankfull adds a large top width.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $W_{\text{bf}}$ | `sd_ch(i)%chw` | [wd](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) in `hyd-sed-lte.cha` |
| $D_{\text{bf}}$ | `sd_ch(i)%chd` | [dp](../../../introduction-1/channels/hyd-sed-lte.cha/dp.md) |
| $z_{\text{ch}}$ | `sd_ch(i)%chss` | [side\_slp](../../../introduction-1/channels/hyd-sed-lte.cha/side_slp.md); overwritten by equation 7:1.1.2 when the bottom width is not positive |
| $W_{\text{b}}$ | `b`; also stored as `sd_ch_vel(i)%wid_btm` | Calculated by equations 7:1.1.1 and 7:1.1.2 |
| $d$ | `ch_rcurv(i)%elev(1:4)%dep` | Built-in multiples 0.1, 1.0, 1.2, and 2.0 of $D_{\text{bf}}$ |
| $d_{\text{fp}}$ | `dep` in the overbank loop | Built-in fractions 0.2 and 1.0 of $D_{\text{bf}}$ |
| $W$ | `top_wid` | Calculated result |
| $A$, $A_{\text{ch}}$, $A_{\text{bf}}$ | `a`, `a_bf`; stored as `xsec_area` | Calculated results |
| $P$, $P_{\text{ch}}$, $P_{\text{bf}}$ | `p`, `p_bf`; stored as `wet_perim` | Calculated results |
| $R$ | `rh` | Calculated result passed to Manning's equation |
| $L_{\text{ch}}$ | `sd_ch(i)%chl` | [len](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) (km) |
| $V_{\text{ch}}$ | `vol`, `vol_ch` | Calculated; held at the bankfull value above bankfull |
| $z_{\text{fp}}$, $s_{\text{fp}}$ | `sd_ch(i)%fps` | [fps](../../../introduction-1/channels/hyd-sed-lte.cha/fps.md) is $s_{\text{fp}} = 1/z_{\text{fp}}$, capped and floored at initialization |

The hydraulic record is selected by [cha\_hyd](../../../introduction-1/channels/channel-lte.cha/cha_hyd.md).

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (6)</summary>

* **In-bank area and perimeter:** [`sd_rating_curve.f90#L40-L49`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L40-L49) reads the side slope as run per rise for the top width but not for the area and perimeter, and the area's side term lacks a factor of depth. For a side slope of 2 and a depth of 1 m, the side terms add 0.5 to the area and 2.24 m to the perimeter instead of 2 m² and 4.47 m (from source reading).
* **Overbank area base:** [`sd_rating_curve.f90#L72-L84`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L72-L84) uses the bottom width, not the bankfull width, as the base of the floodplain rectangle (from source reading).
* **Surface area units:** The stored surface area multiplies width in meters by length in kilometers without the factor 1000, although [`sd_channel_module.f90#L229`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_module.f90#L229) declares square meters (from source reading).
* **Zero side slope:** A zero side slope passes the bottom-width check in [`sd_hydsed_init.f90#L131-L141`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L131-L141) and then reaches the divisions by the side slope (from source reading).
* **Floodplain slope can exceed the channel slope:** The floor applied after the cap in [`sd_hydsed_init.f90#L99-L101`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L99-L101) can leave the floodplain side slope above the longitudinal slope (from source reading).
* **Calibrated dimensions do not rebuild the curve:** The rating curve is built once, before calibration changes are applied ([`main.f90.in#L72-L121`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/main.f90.in#L72-L121)), so calibrating roughness or side slopes does not change routing, and calibrating width, depth, slope, or length does not change the curve (from source reading).

</details>

### Changes from SWAT 2009

- Bank and floodplain side slopes come from input. SWAT 2009 assumed 2:1 (run to rise) for the banks and 4:1 for the floodplain sides.
- The floodplain has no flat benches. SWAT 2009 used a floodplain bottom width five times the bankfull width (its equations 7:1.1.9 and 7:1.1.10). SWAT+ still uses that factor for the floodplain area in overbank sediment trapping.
- Geometry is calculated at four depths when the run starts and then interpolated, not from the depth of water in storage.

### Related literature

- Chow, V. T. (1959). *Open-Channel Hydraulics*. McGraw-Hill.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:1.1, equations 7:1.1.1–7:1.1.10, pp. 429–430. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=457)
