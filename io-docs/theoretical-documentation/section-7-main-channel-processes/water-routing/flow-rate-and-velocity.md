# Flow Rate and Velocity

Open-channel flow rate and cross-sectional average velocity are governed by Manning's equation for steady uniform flow. Because reach depth, wetted perimeter, and cross-sectional area vary continuously with discharge, channel hydraulics are evaluated across fixed depth stages to relate storage volume, flow rate, velocity, and reach travel time.

According to Manning's equation, volumetric discharge $q_{\text{ch}}$ and flow velocity $v_c$ are:

$$q_{\text{ch}} = \frac{A_{\text{ch}} \, R_{\text{ch}}^{2/3} \, S_{\text{ch}}^{1/2}}{n}$$

where $q_{\text{ch}}$ is channel flow rate ($\text{m}^3/\text{s}$), $A_{\text{ch}}$ is cross-sectional flow area ($\text{m}^2$), $R_{\text{ch}}$ is hydraulic radius ($\text{m}$), $S_{\text{ch}}$ is longitudinal channel slope ($\text{m/m}$), and $n$ is Manning's roughness coefficient.

$$v_c = \frac{R_{\text{ch}}^{2/3} \, S_{\text{ch}}^{1/2}}{n}$$

where $v_c$ is flow velocity ($\text{m/s}$), $R_{\text{ch}}$ is hydraulic radius ($\text{m}$), $S_{\text{ch}}$ is channel slope ($\text{m/m}$), and $n$ is Manning's roughness coefficient.

Given reach length $L$ ($\text{km}$) and velocity $v_c$ ($\text{m/s}$), the hydraulic travel time $TT$ ($\text{hr}$) through the reach is:

$$TT = \frac{L}{3.6 \, v_c}$$

where $TT$ is travel time ($\text{hr}$), $L$ is reach length ($\text{km}$), $v_c$ is velocity ($\text{m/s}$), and $3.6$ converts $\text{km} / (\text{m/s})$ to hours.

For sub-daily peak-flow-driven processes (such as overbank inundation and bank erosion), instantaneous peak discharge $q_{\text{pk}}$ is scaled from daily mean inflow rate using a reach peak-to-mean factor and drainage area attenuation:

$$q_{\text{pk}} = r_{\text{pk}} \left(1 + 2.66 \, A_{\text{ws}}^{-0.3}\right) \frac{V_{\text{in}}}{86400}$$

where $q_{\text{pk}}$ is peak flow rate ($\text{m}^3/\text{s}$), $r_{\text{pk}}$ is the reach peak-flow multiplier, $A_{\text{ws}}$ is contributing watershed area ($\text{km}^2$), $V_{\text{in}}$ is daily reach inflow volume ($\text{m}^3/\text{d}$), and $86400$ is $\text{s/d}$.

### Source Code Implementation

Manning's discharge and velocity are implemented in [`qman.f90#L1-L24`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/qman.f90#L1-L24), which adds `0.001` to the roughness coefficient `x3` as a zero-division guard (`x1 * x2 ** (2./3.) * sqrt(x4) / (x3 + 0.001)`). Precomputed 4-point rating curves are constructed during initialization in [`sd_rating_curve.f90#L36-L88`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_rating_curve.f90#L36-L88) at depths $0.1 D$, $1.0 D$ (bankfull, using `chn` and `chs`), $1.2 D$, and $2.0 D$ (compound channel + floodplain using `fpn`, floodplain side slope `fps`, and main-channel longitudinal slope `chs`).

```fortran
      function qman(x1,x2,x3,x4)
      
!!    ~ ~ ~ PURPOSE ~ ~ ~
!!    this subroutine calculates flow rate or flow velocity using Manning"s
!!    equation. If x1 is set to 1, the velocity is calculated. If x1 is set to
!!    cross-sectional area of flow, the flow rate is calculated.
!!    ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ 
!!    ~ ~ ~ SUBROUTINES/FUNCTIONS CALLED ~ ~ ~
!!    Intrinsic: Sqrt

!!    ~ ~ ~ ~ ~ ~ END SPECIFICATIONS ~ ~ ~ ~ ~ ~

      implicit none 

      real, intent (in) :: x1       !m^2 or none   |cross-sectional flow area or 1.
      real, intent (in) :: x2       !m             |hydraulic radius
      real, intent (in) :: x3       !none          |Manning"s "n" value for channel
      real, intent (in) :: x4       !m/m           |average slope of channel
      real :: qman                  !m^3/s or m/s  |flow rate or flow velocity

      qman = x1 * x2 ** .6666 * Sqrt(x4) / (x3 + .001)

      return
      end function qman
```

At runtime, [`rcurv_interp_flo.f90#L1-L42`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rcurv_interp_flo.f90#L1-L42) and [`rcurv_interp_dep.f90#L1-L42`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rcurv_interp_dep.f90#L1-L42) interpolate velocity, depth, wetted perimeter, travel time, and water surface area linearly between the four rating-curve nodes (or extrapolate linearly above $2.0 D$). Daily peak discharge is calculated in [`sd_channel_sediment3.f90#L85-L97`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_sediment3.f90#L85-L97) and used immediately to interpolate `rcurv` for overbank partitioning and sediment transport.

```fortran
      pk_rto = sd_ch(ich)%pk_rto * (1. + 2.66 * (ob(icmd)%area_ha / 100.) ** (-.3))
      peakrate = pk_rto * ht1%flo / 86400.     !m3/s

      !! interpolate rating curve using peak rate
      call rcurv_interp_flo (ich, peakrate)
      
      !! channel velocity from the interpolated rating curve
      !! (rating-curve vel avoids the unrealistically high velocities at low flow from continuity Q/A)
      vel = rcurv%vel

      rttime = sd_ch(ich)%chl / (3.6 * vel)
      sd_ch_vel(ich)%vel = vel       !store for ch_temp
```

| Input | How SWAT+ uses it |
| --- | --- |
| [`mann`](../../../introduction-1/channels/hyd-sed-lte.cha/mann.md) | In-bank Manning's $n$ in `qman` (with `+ 0.001` safety offset) |
| [`slp`](../../../introduction-1/channels/hyd-sed-lte.cha/slp.md) | Channel slope $S_{\text{ch}}$ in `qman` for points 1 and 2 ($0.1D, 1.0D$) |
| [`len`](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) | Channel length $L$ used to compute stage travel times $TT$ |
| [`wd`](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) | Top bankfull width defining stage volumes and compound floodplain width |
| [`dp`](../../../introduction-1/channels/hyd-sed-lte.cha/dp.md) | Bankfull depth $D$ anchoring the 4 rating-curve depth stages |
| [`fps`](../../../introduction-1/channels/hyd-sed-lte.cha/fps.md) | Floodplain cross-sectional side slope determining `p`, `a`, `rh`, and `top_wid` at stages 3 and 4 (`Qman` passes `chs`) |
| [`fpn`](../../../introduction-1/channels/hyd-sed-lte.cha/fpn.md) | Floodplain Manning's roughness used at rating-curve stages 3 and 4 |
| [`pk_rto`](../../../introduction-1/channels/sed_nut.cha/pk_rto.md) | Base peak-to-mean discharge factor scaling $q_{\text{pk}}$ in `sd_channel_sediment3` |
| [`adj_pkrt_sed`](../../../introduction-1/basin-1/parameters.bsn/adj_pkrt_sed.md) | Basin sediment peak-rate adjustment factor (stored on `bsn_prm`; not applied in `sd_channel_sediment3`) |
