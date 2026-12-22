# Channel Characteristics

Bankfull depth is the depth at which water reaches the top of the channel banks. Below that depth, a trapezoid approximates the bed and banks with a flat bottom and two straight sides. At a given depth, this shape sets the area available for flow and the length of bed and bank in contact with the water.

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

If the specified dimensions leave no room for a flat bed, the bottom width is set to half the bankfull width, and the side slope is recalculated so that the bankfull width and depth are preserved:

$$
z_{\text{ch}} = \frac{W_{\text{bf}}-W_{\text{b}}}{2D_{\text{bf}}} \qquad \text{7:1.1.2}
$$

where:

- $z_{\text{ch}}$ is the horizontal run of each bank per unit vertical rise (m/m).
- $W_{\text{bf}}$ is the bankfull top width (m).
- $W_{\text{b}}$ is the bottom width (m).
- $D_{\text{bf}}$ is the bankfull depth (m).

At any depth below bankfull, each bank adds horizontal width in proportion to the depth:

$$
W = W_{\text{b}} + 2z_{\text{ch}}d \qquad \text{7:1.1.3}
$$

where:

- $W$ is the width at the water surface (m).
- $W_{\text{b}}$ is the bottom width (m).
- $z_{\text{ch}}$ is the horizontal run of each bank per unit vertical rise (m/m).
- $d$ is the water depth above the bed (m).

The wetted cross section is a central rectangle plus two triangles:

$$
A_{\text{ch}} = (W_{\text{b}} + z_{\text{ch}}d)d \qquad \text{7:1.1.4}
$$

where:

- $A_{\text{ch}}$ is the cross-sectional flow area (m²).
- $W_{\text{b}}$ is the bottom width (m).
- $z_{\text{ch}}$ is the horizontal run of each bank per unit vertical rise (m/m).
- $d$ is the water depth above the bed (m).

The wetted perimeter follows the bed and both submerged banks. Each submerged bank is the hypotenuse of a triangle whose vertical side equals the water depth:

$$
P_{\text{ch}} = W_{\text{b}} + 2d\sqrt{1 + z_{\text{ch}}^2} \qquad \text{7:1.1.5}
$$

where:

- $P_{\text{ch}}$ is the wetted perimeter (m).
- $W_{\text{b}}$ is the bottom width (m).
- $d$ is the water depth above the bed (m).
- $z_{\text{ch}}$ is the horizontal run of each bank per unit vertical rise (m/m).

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
- $A_{\text{ch}}$ is the cross-sectional flow area (m²).

### Overbank geometry

Above bankfull, water spreads laterally onto the floodplain, and a small rise in stage can flood a wide area when the floodplain sides are gently sloped. Figure 7:1-2 contrasts the SWAT+ overbank rating-curve cross section (no floodplain benches) with the historical SWAT 2009 compound cross section (with flat floodplain benches on both sides of the main channel).

![Figure 7:1-2: Overbank channel and floodplain cross-section geometry: (a) SWAT+ rating-curve section without benches and (b) historical SWAT 2009 compound section with floodplain benches.](../../../.gitbook/assets/Figure_7-1-2.svg)

The water depth measured from the channel bed is the bankfull depth plus the depth above the banks:

$$
d = D_{\text{bf}} + d_{\text{fp}} \qquad \text{7:1.1.8}
$$

where:

- $d$ is the water depth above the bed (m).
- $D_{\text{bf}}$ is the bankfull depth (m).
- $d_{\text{fp}}$ is the water depth above the banks (m).

The floodplain sides start at the bankfull width and rise at a gentle slope. The flow area above bankfull is therefore a shallow trapezoid:

$$
A = A_{\text{bf}} + W_{\text{bf}}d_{\text{fp}} + z_{\text{fp}}d_{\text{fp}}^2 \qquad \text{7:1.1.9}
$$

where:

- $A$ is the cross-sectional flow area (m²).
- $A_{\text{bf}}$ is the cross-sectional area at bankfull ($\text{m}^2$).
- $W_{\text{bf}}$ is the bankfull top width (m).
- $d_{\text{fp}}$ is the water depth above the banks (m).
- $z_{\text{fp}}$ is the horizontal run per unit rise of the floodplain sides (m/m).

The wetted boundary above bankfull adds the submerged floodplain sides. The channel opening at bank level is an internal boundary between in-bank and overbank water, so it does not add to the perimeter:

$$
P = P_{\text{bf}} + 2d_{\text{fp}}\sqrt{1 + z_{\text{fp}}^2} \qquad \text{7:1.1.10}
$$

where:

- $P$ is the wetted perimeter (m).
- $P_{\text{bf}}$ is the wetted perimeter at bankfull (m).
- $d_{\text{fp}}$ is the water depth above the banks (m).
- $z_{\text{fp}}$ is the horizontal run per unit rise of the floodplain sides (m/m).

The water stored on the floodplain is estimated from the top width of the flow and the depth above the banks:

$$
V_{\text{fp}} = 1000L_{\text{ch}}W_{\text{fp}}d_{\text{fp}} \qquad \text{7:1.1.11}
$$

where:

- $V_{\text{fp}}$ is the floodplain storage ($\text{m}^3$).
- $L_{\text{ch}}$ is the reach length (km).
- $W_{\text{fp}}$ is the top width of the overbank flow (m).
- $d_{\text{fp}}$ is the water depth above the banks (m).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:1.1.1 Bottom width | $W_{\text{b}} = W_{\text{bf}} - 2z_{\text{ch}}D_{\text{bf}}$ | **Direct**. Evaluated once for each channel during initialization. [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L27) |
| 7:1.1.2 Bank slope with the replacement bottom width | $z_{\text{ch}} = \frac{W_{\text{bf}}-W_{\text{b}}}{2D_{\text{bf}}}$ | **Direct**. The stored side slope is overwritten. [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L28-L33) |
| 7:1.1.3 Top width | $W = W_{\text{b}} + 2z_{\text{ch}}d$ | **Direct**. Evaluated at the two in-bank points. [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L47) |
| 7:1.1.4 In-bank flow area | $A_{\text{ch}} = (W_{\text{b}} + z_{\text{ch}}d)d$ | **Modified**. The side term is $d/z_{\text{ch}}$, which lacks a factor of depth (suspected bug). [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L43) |
| 7:1.1.5 In-bank wetted perimeter | $P_{\text{ch}} = W_{\text{b}} + 2d\sqrt{1 + z_{\text{ch}}^2}$ | **Modified**. The code reads the stored run per unit rise as rise per run (suspected bug). [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L42) |
| 7:1.1.6 Hydraulic radius | $R = \frac{A}{P}$ | **Direct**. Uses the implemented area and perimeter. [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L44) [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L75) |
| 7:1.1.7 In-bank storage | $V_{\text{ch}} = 1000L_{\text{ch}}A_{\text{ch}}$ | **Direct**. Uses the implemented area. Storage in the channel stays at the bankfull value above bankfull. [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L49-L50) [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L80) |
| 7:1.1.8 Total depth | $d = D_{\text{bf}} + d_{\text{fp}}$ | **Direct**. Evaluated with 0.2 and 1.0 times bankfull depth above the banks. [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L77) |
| 7:1.1.9 Overbank flow area | $A = A_{\text{bf}} + W_{\text{bf}}d_{\text{fp}} + z_{\text{fp}}d_{\text{fp}}^2$ | **Modified**. The base of the added area is the bottom width (suspected bug). [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L74) |
| 7:1.1.10 Overbank wetted perimeter | $P = P_{\text{bf}} + 2d_{\text{fp}}\sqrt{1 + z_{\text{fp}}^2}$ | **Direct**. The input is rise per run, so the code uses its reciprocal. [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L72) |
| 7:1.1.11 Floodplain storage | $V_{\text{fp}} = 1000L_{\text{ch}}W_{\text{fp}}d_{\text{fp}}$ | **SWAT+ addition**. A rectangle of top width times depth above the banks. It is larger than the volume implied by the flow area. [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L81) |

SWAT+ does not evaluate these equations at every time step. During initialization, [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L27-L88) builds a four-point rating curve for each channel at 0.1, 1.0, 1.2 and 2.0 times bankfull depth, and later routines interpolate it (see [Flow Rate and Velocity](flow-rate-and-velocity.md)).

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

[sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L131-L141) repeats the same check on local variables and stores the bottom width before calling the rating-curve routine. A zero side slope passes the check whenever the bankfull width is positive, and then reaches the divisions below.

**In-bank area and perimeter — modified.** The top width uses the side slope as run per rise, but the area and perimeter in [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L40-L49) evaluate an area of $W_{\text{b}}d + d/z_{\text{ch}}$ and a perimeter of $W_{\text{b}} + 2d\sqrt{1 + z_{\text{ch}}^{-2}}$. This is a suspected bug. Compared with the ideal trapezoid, the perimeter treats $z_{\text{ch}}$ as rise per run, and the area's side term is $d/z_{\text{ch}}$ instead of $z_{\text{ch}}d^2$, so it has units of length rather than area. For $z_{\text{ch}}=2$ and $d=1$ m, the side terms add 0.5 to the area and 2.24 m to the perimeter, instead of 2 m² and 4.47 m. In-bank storage then follows equation 7:1.1.7 from this area:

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

The stored surface area multiplies a width in meters by a length in kilometers without the factor 1000, although the field is declared in square meters ([sd_channel_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_module.f90#L229)). The same area and perimeter expressions set the Muskingum storage constants in [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L150-L166).

**Overbank geometry — modified.** At the two overbank points, [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L72-L84) treats the floodplain side slope $s_{\text{fp}}$ as rise per run and evaluates an area of $A_{\text{bf}} + W_{\text{b}}d_{\text{fp}} + d_{\text{fp}}^2/s_{\text{fp}}$, a perimeter of $P_{\text{bf}} + 2d_{\text{fp}}\sqrt{1 + s_{\text{fp}}^{-2}}$ and a top width of $W_{\text{bf}} + 2d_{\text{fp}}/s_{\text{fp}}$. The run per unit rise is therefore $z_{\text{fp}}=1/s_{\text{fp}}$. The perimeter follows the equation above. The area uses the bottom width $W_{\text{b}}$ as its base where the trapezoid requires the bankfull width $W_{\text{bf}}$ (a suspected bug), while the top width grows from $W_{\text{bf}}$. Channel storage stays at the bankfull value, and floodplain storage is the top width times the depth above the banks times the reach length:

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

During initialization, [sd_hydsed_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L99-L101) caps the floodplain side slope at the channel's longitudinal slope and then replaces values at or below 10⁻⁶ with 10⁻⁵, so the floodplain sides are usually very flat and a small rise above bankfull adds a large top width. The second step can leave the side slope above the longitudinal slope, for example when the longitudinal slope is 10⁻⁶.

The hydraulic record is selected by [cha_hyd](../../../introduction-1/channels/channel-lte.cha/cha_hyd.md), and [sd_channel_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_read.f90#L275-L289) uses the same name to select the [sed_nut.cha](../../../introduction-1/channels/sed_nut.cha/README.md) record.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Bankfull top width $W_{\text{bf}}$ | `sd_ch(i)%chw` | [wd](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) in `hyd-sed-lte.cha` |
| Bankfull depth $D_{\text{bf}}$ | `sd_ch(i)%chd` | [dp](../../../introduction-1/channels/hyd-sed-lte.cha/dp.md) |
| Bank run per rise $z_{\text{ch}}$ | `sd_ch(i)%chss` | [side_slp](../../../introduction-1/channels/hyd-sed-lte.cha/side_slp.md); overwritten by equation 7:1.1.2 when the bottom width is not positive |
| Bottom width $W_{\text{b}}$ | `b`; also stored as `sd_ch_vel(i)%wid_btm` | Calculated by equations 7:1.1.1 and 7:1.1.2 |
| Water depth $d$ | `ch_rcurv(i)%elev(1:4)%dep` | Built-in multiples 0.1, 1.0, 1.2 and 2.0 of $D_{\text{bf}}$ |
| Depth above the banks $d_{\text{fp}}$ | `dep` in the overbank loop | Built-in fractions 0.2 and 1.0 of $D_{\text{bf}}$ |
| Top width $W$, $W_{\text{fp}}$ | `top_wid` | Calculated result |
| Flow area $A$, $A_{\text{ch}}$, $A_{\text{bf}}$ and perimeter $P$, $P_{\text{ch}}$, $P_{\text{bf}}$ | `a`, `p`; stored as `xsec_area`, `wet_perim` | Calculated results; bankfull values saved as `a_bf`, `p_bf` |
| Hydraulic radius $R$ | `rh` | Calculated result passed to Manning's equation |
| Reach length $L_{\text{ch}}$ | `sd_ch(i)%chl` | [len](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) (km) |
| In-bank storage $V_{\text{ch}}$ | `vol`, `vol_ch` | Calculated; held at the bankfull value above bankfull |
| Floodplain storage $V_{\text{fp}}$ | `vol_fp` | Calculated at the two overbank points |
| Floodplain side slope $z_{\text{fp}}$ | `1. / sd_ch(i)%fps` | [fps](../../../introduction-1/channels/hyd-sed-lte.cha/fps.md) (rise per run), capped and floored at initialization |

### Changes from SWAT 2009

SWAT 2009 assumed a 2:1 run-to-rise ratio for the channel banks, a 4:1 ratio for the outer floodplain sides, and a floodplain bottom width five times the bankfull width, and evaluated the area and perimeter of that compound section (its equations 7:1.1.9 and 7:1.1.10) from the depth of water in storage. SWAT+ takes both side slopes from input, has no floodplain benches, and evaluates the geometry only at the four rating-curve depths, as shown in Figure 7:1-2. The five-width assumption remains in the floodplain area used for overbank sediment trapping ([sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L145)).

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:1.1, Eq. 7:1.1.1–7:1.1.10 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Chow, V.T. 1959. Open-channel hydraulics. McGraw-Hill, New York.
