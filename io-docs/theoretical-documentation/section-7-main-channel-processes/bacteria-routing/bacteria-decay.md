# Bacteria Decay

Bacteria in stream water die off at a rate that is proportional to their number. The concentration therefore decreases exponentially during travel through the reach. Each pathogen has its own rate:

$$
bact_{\text{ch},i} = bact_{\text{ch},i-1}\,\exp\left(-\mu_{\text{die}}\,TT\right) \qquad \text{7:5.1.1}
$$

where:

- $bact_{\text{ch},i}$ is the amount of bacteria in the reach after die-off on day $i$ (cfu).
- $bact_{\text{ch},i-1}$ is the amount of bacteria before die-off (cfu).
- $\mu_{\text{die}}$ is the die-off rate in the stream (1/day).
- $TT$ is the travel time through the reach (days).

Warm water increases the die-off rate:

$$
\mu_{\text{die}} = \mu_{\text{die},20}\,\theta_{\text{bact}}^{\left(T_{\text{water}} - 20\right)} \qquad \text{7:5.1.2}
$$

where:

- $\mu_{\text{die}}$ is the die-off rate in the stream (1/day).
- $\mu_{\text{die},20}$ is the die-off rate at 20 °C (1/day).
- $\theta_{\text{bact}}$ is the dimensionless temperature adjustment factor.
- $T_{\text{water}}$ is the water temperature (°C).

The bacteria before die-off combine the incoming load with the bacteria already in the reach. Dividing the remaining amount by the volume of water gives the concentration. SWAT+ contains this calculation, but it does not yet take effect in the channel network.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:5.1.1 Die-off in the reach | $bact_{\text{ch},i} = bact_{\text{ch},i-1}\,\exp\left(-\mu_{\text{die}}\,TT\right)$ | **Not implemented**. The equation is in the code, with a travel time of at most one day. It does not run because its flow condition is never met (suspected bug). [ch_rtpath.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpath.f90#L75) [ch_rtpath.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpath.f90#L84-L91) |
| 7:5.1.2 Temperature adjustment | $\mu_{\text{die}} = \mu_{\text{die},20}\,\theta_{\text{bact}}^{\left(T_{\text{water}} - 20\right)}$ | **Not implemented**. Part of the same inactive block. [ch_rtpath.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpath.f90#L77-L78) [ch_rtpath.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpath.f90#L90) |

Reach temperature estimation, total pathogen mass assembly, exponential `Theta` die-off over `tday`, and reach concentration calculation execute in [`ch_rtpath.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpath.f90#L75-L105):

```fortran
      if (rtwtr > 0. .and. rchdep > 0.) then

        wtmp = 5.0 + 0.75 * wst(iwst)%weat%tave
        if (wtmp <= 0.) wtmp = 0.1

        do ipath = 1, cs_db%num_paths
          !isp_ini = hru(ihru)%dbs%soil_plant_init
          !ipath_db = sol_plt_ini(isp_ini)%path

          !! total pathogen mass in reach
          path_tot = obcs(iob)%hd(1)%path(ipath) * ob(icmd)%hin%flo + ch(jrch)%bactp * rchwtr

          !! compute pathogen die-off
          tday = rttime / 24.0            !! calculate flow duration
          if (tday > 1.0) tday = 1.0
          path_tot = path_tot * Exp(-Theta(path_db(ipath)%do_stream, path_db(ipath)%t_adj,wtmp) * tday)
          path_tot = Max(0., path_tot)

          !! new concentration
          netwtr = ob(icmd)%hin%flo  + rchwtr

          !! change made by CS while running region 4; date 2 jan 2006
          if (path_tot < 1.e-6) path_tot = 0.0
          if (netwtr >= 1.) then
            ch_water(jrch)%path(ipath) = path_tot / netwtr
          else
            ch_water(jrch)%path(ipath) = 0.
          end if

        end do
      end if
```

The block runs only when the module variable `rtwtr` is positive. Only `ch_rtday` assigns a positive value to it ([ch_rtday.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtday.f90#L205-L207)), and SWAT+ does not call that routine. The local reach, object, and weather indices also stay at zero ([ch_rtpath.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpath.f90#L68-L73)). The parameters are read by position in the simulation list and not by matched database record.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Bacteria $bact_{\text{ch},i-1}$, $bact_{\text{ch},i}$ (cfu) | `path_tot` | Before and after die-off |
| Rate $\mu_{\text{die},20}$ (1/day) | `path_db(ipath)%do_stream` | [do\_stream](../../../introduction-1/databases/pathogens.pth/do_stream.md) in `pathogens.pth` |
| Factor $\theta_{\text{bact}}$ | `path_db(ipath)%t_adj` | [t\_adj](../../../introduction-1/databases/pathogens.pth/t_adj.md) in `pathogens.pth` |
| Adjusted rate $\mu_{\text{die}}$ (1/day) | `Theta(path_db(ipath)%do_stream, path_db(ipath)%t_adj, wtmp)` | Calculated |
| Travel time $TT$ (days) | `tday` | At most one day |
| Water temperature $T_{\text{water}}$ (°C) | `wtmp` | Air-temperature regression, at least 0.1 °C |

### Changes from SWAT 2009

SWAT 2009 used separate equations for persistent and less persistent bacteria and applied a daily rate. SWAT+ uses one equation for each pathogen and scales the rate by the travel time. The calculation does not yet take effect.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:5.1, Eq. 7:5.1.1–7:5.1.4 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Bowie, G.L. W.B. Mills, D.B. Porcella, C.L. Campbell, J.R. Pagenkopt, G.L. Rupp, K.M. Johnson, P.W.H. Chan, and S.A. Gherini. 1985. Rates, constants, and kinetic formulations in surface water quality modeling, 2nd ed. EPA/600/3-85/040, U.S. Environmental Protection Agency, Athens, GA.
