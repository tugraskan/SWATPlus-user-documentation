# Flow Rate and Velocity

In steady, uniform open-channel flow, gravity drives the current and friction along the wetted boundary resists it. A deeper flow carries more water because it has a larger cross section and, usually, more flow area per meter of wetted boundary. That ratio is the [hydraulic radius](channel-characteristics.md).

Manning's equation gives the discharge:

$$
Q = \frac{A R^{2/3} S^{1/2}}{n} \qquad \text{7:1.2.1}
$$

where:

- $Q$ is the discharge (m³/s).
- $A$ is the wetted cross-sectional area (m²).
- $R$ is the hydraulic radius (m).
- $S$ is the longitudinal slope (m/m), used as the energy slope for uniform flow.
- $n$ is the Manning roughness coefficient ($\text{s}\,\text{m}^{-1/3}$).

Dividing discharge by flow area gives the cross-sectional mean velocity:

$$
v = \frac{R^{2/3} S^{1/2}}{n} \qquad \text{7:1.2.2}
$$

where:

- $v$ is the mean velocity (m/s).
- $R$ is the hydraulic radius (m).
- $S$ is the longitudinal slope (m/m), used as the energy slope for uniform flow.
- $n$ is the Manning roughness coefficient ($\text{s}\,\text{m}^{-1/3}$).

The travel time is how long water moving at the mean velocity takes to traverse the reach:

$$
T = \frac{L}{3.6 v} \qquad \text{7:1.2.3}
$$

where:

- $T$ is the reach travel time (h).
- $L$ is the reach length (km).
- $v$ is the mean velocity (m/s).

The factor 3.6 converts m/s to km/h.

SWAT+ evaluates these relationships at a few depths, two within the banks and two above them, and interpolates between the results. See [Channel Characteristics](channel-characteristics.md) for the cross-sectional geometry at each depth.

A daily mean inflow rate smooths short peaks that matter for sediment movement and [overbank flow](floodplain-exchange.md). The daily peak inflow is estimated by scaling the mean with a ratio that depends on drainage area; the area term raises the peak more for a small drainage area than for a large one:

$$
Q_{\text{peak}} = r_{\text{peak}} \left[1 + 2.66 \left(\frac{A_{\text{drain}}}{1\,\text{km}^2}\right)^{-0.3}\right] \frac{V_{\text{in}}}{\Delta t} \qquad \text{7:1.2.4}
$$

where:

- $Q_{\text{peak}}$ is the estimated daily peak inflow rate (m³/s).
- $r_{\text{peak}}$ is a dimensionless reach multiplier.
- $A_{\text{drain}}$ is the drainage area of the reach (km²).
- $V_{\text{in}}$ is the daily volume entering the reach (m³).
- $\Delta t$ is the length of the day (86,400 s).

The bracketed term is the peak-to-mean flow relation of Fuller (1914). Its original coefficient of 2 applies to a drainage area in square miles and becomes 2.66 when the area is in square kilometers. The reach multiplier is an additional SWAT+ adjustment to that relation.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:1.2.1 Manning discharge | $Q = \frac{A R^{2/3} S^{1/2}}{n}$ | **Modified**. The exponent is 0.6666 and 0.001 is added to the roughness. [qman.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/qman.f90#L21) [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L53) |
| 7:1.2.2 Mean velocity | $v = \frac{R^{2/3} S^{1/2}}{n}$ | **Modified**. The same function with an area of 1. [qman.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/qman.f90#L21) [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L54) |
| 7:1.2.3 Travel time | $T = \frac{L}{3.6 v}$ | **Direct**. Evaluated at each rating-curve point and again from the interpolated velocity at the daily peak. [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L55) [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L84-L95) |
| 7:1.2.4 Daily peak inflow | $Q_{\text{peak}} = r_{\text{peak}} \left[1 + 2.66 \left(\frac{A_{\text{drain}}}{1\,\text{km}^2}\right)^{-0.3}\right] \frac{V_{\text{in}}}{\Delta t}$ | **SWAT+ addition**. The drainage area is converted from hectares to square kilometers. [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L84-L95) |
| Intermediate values | Not an equation | **SWAT+ addition**. Linear interpolation by discharge between the four rating-curve points. |

**Manning's equation — direct, with numerical changes.** [qman.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/qman.f90#L21) evaluates $x_1 R^{0.6666} S^{1/2}/(n + 0.001)$, where $x_1$ is the flow area for discharge or 1 for velocity. The exponent 0.6666 truncates 2/3, and the offset 0.001 slightly lowers discharge and velocity; with the minimum roughness of 0.01, it lowers them by about 9%.

```fortran
      qman = x1 * x2 ** .6666 * Sqrt(x4) / (x3 + .001)
```

**Rating-curve points — direct.** At each in-bank point, [sd_rating_curve.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L53-L55) evaluates discharge, velocity and travel time with the channel roughness:

```fortran
        ch_rcurv(i)%elev(i_dep)%flo_rate = Qman(a, rh, sd_ch(i)%chn, sd_ch(i)%chs)
        ch_rcurv(i)%elev(i_dep)%vel = Qman(1., rh, sd_ch(i)%chn, sd_ch(i)%chs)
        ch_rcurv(i)%elev(i_dep)%ttime = sd_ch(i)%chl / (3.6 * ch_rcurv(i)%elev(i_dep)%vel)
```

The two overbank points use the [same expressions](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L85-L87) with the floodplain roughness applied to the whole cross section. All four points use the channel's longitudinal slope. In-bank storage is $1000LA$. Above bankfull, storage is the bankfull channel volume plus a floodplain volume ([Channel Characteristics](channel-characteristics.md)).

**Interpolation — linear by discharge.** [rcurv_interp_flo.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rcurv_interp_flo.f90#L16-L39) finds the first point with a larger discharge and interpolates every property between it and the point below:

```fortran
        do ielev = 1, ch_rcurv(icha)%npts
          if (flo_rate < ch_rcurv(icha)%elev(ielev)%flo_rate) then
            if (ielev == 1) then
              rto = flo_rate / ch_rcurv(icha)%elev(ielev)%flo_rate
              rcurv = ch_rcurv(icha)%elev(ielev) * rto
              rcurv%ttime = ch_rcurv(icha)%elev(ielev)%ttime
              exit
            end if
            if (ielev > 1) then
              rto = (flo_rate - ch_rcurv(icha)%elev(ielev-1)%flo_rate) /     &
                (ch_rcurv(icha)%elev(ielev)%flo_rate - ch_rcurv(icha)%elev(ielev-1)%flo_rate)
              call chrc_interp (ch_rcurv(icha)%elev(ielev-1), ch_rcurv(icha)%elev(ielev), rto, rcurv)
              exit
            end if
          end if
          if (ielev == 4) then
            rto = 1. + (flo_rate - ch_rcurv(icha)%elev(ielev)%flo_rate) / ch_rcurv(icha)%elev(ielev)%flo_rate
            rcurv = ch_rcurv(icha)%elev(ielev) * rto
            !! keep max travel time at max bankfull
            rcurv%ttime = rcurv%ttime / rto
            exit
          end if

        end do
```

The [multiplication and interpolation](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_module.f90#L948-L981) apply to every property. Below the first point and above the last, all properties, including velocity and depth, scale in proportion to discharge, while travel time is held at the endpoint value. [rcurv_interp_dep.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rcurv_interp_dep.f90#L16-L39) does the same with depth, for example when [initial channel storage](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L219-L228) is set.

**Daily peak and travel time — direct.** When the daily inflow exceeds 10⁻⁶ m³, [sd_channel_sediment3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L84-L95) estimates the peak rate, interpolates the rating curve at that rate, and recalculates travel time from the interpolated velocity:

```fortran
      !! peak daily flow rate - m3/s using the Fuller and Peck (1974) equation for peak to mean flow ratio
      pk_rto = sd_ch(ich)%pk_rto * (1. + 2.66 * (ob(icmd)%area_ha / 100.) ** (-.3))
      peakrate = pk_rto * ht1%flo / 86400.     !m3/s

      !! interpolate rating curve using peak rate
      call rcurv_interp_flo (ich, peakrate)

      !! channel velocity from the interpolated rating curve
      !! (rating-curve vel avoids the unrealistically high velocities at low flow from continuity Q/A)
      vel = rcurv%vel

      rttime = sd_ch(ich)%chl / (3.6 * vel)
```

The source comment credits this ratio to "Fuller and Peck (1974)". The expression is the metric form of Fuller's (1914) relation, and dividing the area in hectares by 100 supplies the square kilometers that the coefficient 2.66 requires.

The recalculated travel time can differ from the travel time interpolated from the curve. Direct rainfall on the channel is added to the inflow [after these calculations](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L99-L106), so it does not affect the peak estimate.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Discharge $Q$, $Q_{\text{peak}}$ | `flo_rate` at each point; `peakrate` at the daily peak | Calculated results |
| Flow area $A$ and hydraulic radius $R$ | `a`, `rh` | Rating-curve geometry ([Channel Characteristics](channel-characteristics.md)) |
| Slope $S$ | `sd_ch(i)%chs` | [slp](../../../introduction-1/channels/hyd-sed-lte.cha/slp.md); values below 10⁻⁹ become 10⁻⁶ |
| Roughness $n$, in bank | `sd_ch(i)%chn` | [mann](../../../introduction-1/channels/hyd-sed-lte.cha/mann.md); values below 0.01 become 0.01 |
| Roughness $n$, above bankfull | `sd_ch(i)%fpn` | [fpn](../../../introduction-1/channels/hyd-sed-lte.cha/fpn.md) |
| Mean velocity $v$ | `vel` | Calculated result |
| Reach length $L$ | `sd_ch(i)%chl` | [len](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) (km) |
| Travel time $T$ | `ttime`; `rttime` at the daily peak | Calculated results (h) |
| Reach multiplier $r_{\text{peak}}$ | `sd_ch(ich)%pk_rto` | [pk_rto](../../../introduction-1/channels/sed_nut.cha/pk_rto.md) in `sed_nut.cha` |
| Drainage area $A_{\text{drain}}$ | `ob(icmd)%area_ha / 100.` | [area](../../../introduction-1/connectivity/hru.con/area.md) of the channel object in its connectivity file (ha), converted to km² |
| Daily inflow $V_{\text{in}}$ | `ht1%flo` | Incoming daily hydrograph, including transfers and linked aquifer flow, before direct rainfall (m³); set in [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L62-L128) |
| Day length $\Delta t$ (s) | `86400.` | Seconds in a day |

### Changes from SWAT 2009

SWAT 2009 calculated flow depth by inverting the channel geometry from stored volume (its equations 7:1.2.4 and 7:1.2.5), then evaluated Manning's equation at that depth. SWAT+ keeps Manning's equations but evaluates them only at the four rating-curve depths and interpolates by discharge between them. SWAT 2009 scaled the mean flow by a single peak rate adjustment factor for sediment routing; the drainage-area term in the peak estimate is new in SWAT+.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:1.2, Eq. 7:1.2.1–7:1.2.5 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Chow, V.T. 1959. Open-channel hydraulics. McGraw-Hill, New York.
- Fuller, W.E. 1914. Flood flows. _Transactions of the American Society of Civil Engineers_ 77:564–617.
