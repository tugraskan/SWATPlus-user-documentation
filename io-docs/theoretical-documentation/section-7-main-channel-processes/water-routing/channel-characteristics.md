# Channel Characteristics

SWAT+ idealizes every reach as a compound trapezoidal main channel flanked by a wide trapezoidal floodplain. Channel geometry determines storage capacity, flow depth, wetted perimeter, cross-sectional flow area, velocity, and travel time as discharge varies.

![Figure 7:1-1: Trapezoidal channel dimensions](../../../.gitbook/assets/new5.jpg)

For a trapezoidal channel with top bankfull width $W_{\text{bankfull}}$, bankfull depth $D_{\text{bankfull}}$, and channel side slope $z_{\text{ch}}$ (horizontal run per unit vertical rise, $\text{m/m}$), the bottom width $W_{\text{btm}}$ is:

$$W_{\text{btm}} = W_{\text{bankfull}} - 2 z_{\text{ch}} D_{\text{bankfull}}$$

where $W_{\text{btm}}$ is bottom width ($\text{m}$), $W_{\text{bankfull}}$ is bankfull top width ($\text{m}$), $z_{\text{ch}}$ is side slope ($\text{m/m}$), and $D_{\text{bankfull}}$ is bankfull depth ($\text{m}$).

For an in-bank flow depth $d \le D_{\text{bankfull}}$, the trapezoidal cross-sectional area $A_{\text{ch}}$ and wetted perimeter $P_{\text{ch}}$ are:

$$A_{\text{ch}} = \left(W_{\text{btm}} + z_{\text{ch}} d\right) d$$

where $A_{\text{ch}}$ is cross-sectional area ($\text{m}^2$), $W_{\text{btm}}$ is bottom width ($\text{m}$), $z_{\text{ch}}$ is channel side slope ($\text{m/m}$), and $d$ is flow depth ($\text{m}$).

$$P_{\text{ch}} = W_{\text{btm}} + 2 d \sqrt{1 + z_{\text{ch}}^2}$$

where $P_{\text{ch}}$ is wetted perimeter ($\text{m}$), $W_{\text{btm}}$ is bottom width ($\text{m}$), $d$ is flow depth ($\text{m}$), and $z_{\text{ch}}$ is channel side slope ($\text{m/m}$).

The hydraulic radius $R_{\text{ch}}$ is the ratio of cross-sectional area to wetted perimeter:

$$R_{\text{ch}} = \frac{A_{\text{ch}}}{P_{\text{ch}}}$$

where $R_{\text{ch}}$ is hydraulic radius ($\text{m}$), $A_{\text{ch}}$ is cross-sectional area ($\text{m}^2$), and $P_{\text{ch}}$ is wetted perimeter ($\text{m}$).

When water depth exceeds $D_{\text{bankfull}}$, flow spills onto the adjacent floodplain, which is represented with an effective bottom width equal to five times the bankfull top width and floodplain side slope $z_{\text{fp}}$.

![Figure 7:1-2: Illustration of flood plain dimensions.](../../../.gitbook/assets/new6.jpg)

For depth $d > D_{\text{bankfull}}$, excess depth $d_{\text{fp}} = d - D_{\text{bankfull}}$ conveys flow over an idealized floodplain strip characterized by floodplain side slope $z_{\text{fp}}$, floodplain Manning's roughness $n_{\text{fp}}$, and the main-channel longitudinal slope $S_{\text{ch}}$.

### Source Code Implementation

Channel parameters are read in [`sd_hydsed_read.f90#L1-L107`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_read.f90#L1-L107) and [`sd_channel_read.f90#L280-L305`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_read.f90#L280-L305), then initialized and validated in [`sd_hydsed_init.f90#L78-L155`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L78-L155) and [`sd_rating_curve.f90#L1-L91`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L1-L91).

Important runtime clamps and overrides in [`sd_hydsed_init.f90#L91-L146`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L91-L146) and [`sd_rating_curve.f90#L27-L45`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L27-L45):
- **Minimum bounds:** `chs` $< 10^{-9}$ is raised to $10^{-6}$, `chn` $< 0.01$ to $0.01$, `sinu` $< 1.05$ to $1.05$, `bankfull_flo` $\le 10^{-6}$ to `0.`, `fps` $> \text{chs}$ is clamped to `chs`, and `fps` $\le 10^{-6}$ is set to $10^{-5}$.
- **Bottom width fallback and `chss` overwrite:** Both [`sd_hydsed_init.f90#L131-L140`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L131-L140) and [`sd_rating_curve.f90#L27-L33`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L27-L33) test $b = \text{chw} - 2 \cdot \text{chd} \cdot \text{chss}$. When $b \le 0$, `sd_hydsed_init` resets $b = 0.5 \cdot \text{chw}$ and updates only a local `chside` variable, then calls `sd_rating_curve(i)` at [`sd_hydsed_init.f90#L146`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L146), where [`sd_rating_curve.f90#L32`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L32) **overwrites `sd_ch(i)%chss`** with $(\text{chw} - b) / (2 \cdot \text{chd})$ before [`sd_hydsed_init.f90#L154-L155`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L154-L155) computes Muskingum geometry.
- **Inverse side-slope convention in rating curve:** In [`sd_rating_curve.f90#L40-L41`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L40-L41), the 4-point rating curve evaluates $p = b + 2 \sqrt{d^2 (1 + 1/z^2)}$ (treating `chss` as vertical/horizontal run-to-rise reciprocal) and computes area as $a = b \cdot d + d / z$, omitting a second $d$ factor in the side-triangle term ($d^2 / z$). This inconsistency is documented in `MODEL_ISSUES.md`.
- **Headcut parameters:** `hc_kh`, `hc_hgt`, and `hc_ini` are assigned from `gully(0)` defaults (`0.`) rather than read from `hyd-sed-lte.cha`.

```fortran
      b = sd_ch(i)%chw - 2. * sd_ch(i)%chd * sd_ch(i)%chss
      !! check if bottom width (b) is < 0
      if (b <= 0.) then
        b = .5 * sd_ch(i)%chw
        b = Max(0., b)
        sd_ch(i)%chss = (sd_ch(i)%chw - b) / (2. * sd_ch(i)%chd)
      end if
      
      !! compute rating curve at 0.1 and 1.0 times bankfull depth
      do i_dep = 1, 2
        if (i_dep == 1) dep = 0.1 * sd_ch(i)%chd
        if (i_dep == 2) dep = sd_ch(i)%chd
        !! c^2=a^2+b^2 - a=dep; a/b=slope; b^2=a^2/slope^2
        p = b + 2. * Sqrt(dep ** 2 * (1. + 1. / (sd_ch(i)%chss ** 2)))
        a = b * dep + dep / sd_ch(i)%chss
        rh = a / p
        ch_rcurv(i)%elev(i_dep)%dep = dep
        ch_rcurv(i)%elev(i_dep)%wet_perim = p
        ch_rcurv(i)%elev(i_dep)%xsec_area = a
```

| Input | How SWAT+ uses it |
| --- | --- |
| [`wd`](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) | Top bankfull channel width $W_{\text{bankfull}}$ ($\text{m}$) |
| [`dp`](../../../introduction-1/channels/hyd-sed-lte.cha/dp.md) | Bankfull channel depth $D_{\text{bankfull}}$ ($\text{m}$) |
| [`side_slp`](../../../introduction-1/channels/hyd-sed-lte.cha/side_slp.md) | Side slope $z_{\text{ch}}$; overwritten if $W_{\text{bankfull}} - 2 z_{\text{ch}} D_{\text{bankfull}} \le 0$ |
| [`len`](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) | Channel length $L$ ($\text{km}$); reaches $\le 10^{-3}\text{ km}$ skip routing |
| [`slp`](../../../introduction-1/channels/hyd-sed-lte.cha/slp.md) | Longitudinal channel slope $S_{\text{ch}}$ ($\text{m/m}$; floored at $10^{-6}$) |
| [`mann`](../../../introduction-1/channels/hyd-sed-lte.cha/mann.md) | Main-channel Manning's roughness $n$ (floored at $0.01$) |
| [`wd_rto`](../../../introduction-1/channels/hyd-sed-lte.cha/wd_rto.md) | Actually reads channel sinuosity (`sinu`, floored at `1.05` in [`sd_hydsed_init.f90#L86-L87`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L86-L87)); used in bank erosion (`vel_bend`/`vel_rch`/`ebank_m` in [`sd_channel_sediment3.f90#L217-L222`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L217-L222)) rather than hydraulic geometry |
| [`fps`](../../../introduction-1/channels/hyd-sed-lte.cha/fps.md) | Floodplain cross-sectional side slope $z_{\text{fp}}$ used for floodplain `p`, `a`, and `top_wid` (`#L72-L80`, clamped to $[10^{-5}, S_{\text{ch}}]$) |
| [`fpn`](../../../introduction-1/channels/hyd-sed-lte.cha/fpn.md) | Floodplain Manning's roughness $n_{\text{fp}}$ used at depths $> D_{\text{bankfull}}$ |
| [`bankfull_flo`](../../../introduction-1/channels/hyd-sed-lte.cha/bankfull_flo.md) | Multiplier scaling bankfull rating-curve discharge for overbank flow |
| [`cha_hyd`](../../../introduction-1/channels/channel-lte.cha/cha_hyd.md) | Points each channel to its record in `hyd-sed-lte.cha` |
| [`sed_nut.cha`](../../../introduction-1/channels/sed_nut.cha/README.md) | Matched by the `hydc` name string in `sd_channel_read` |
