# Sediment Lag in Surface Runoff

In large HRUs with a time of concentration greater than 1 day, only a fraction of the surface runoff and detached sediment reaches the main channel on the day it is generated. SWAT+ incorporates a surface runoff storage feature to lag a portion of the sediment release over subsequent days:

$$sed = \left(sed' + sed_{\text{stor},i-1}\right)\left(1 - \exp\!\left[-\frac{surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:1.4.1}$$

where:

* $sed$ is the amount of sediment discharged from the HRU on day $i$ (metric tons),
* $sed'$ is the sediment yield generated in the HRU on day $i$ (metric tons),
* $sed_{\text{stor},i-1}$ is the sediment stored or lagged from the previous day (metric tons),
* $surlag$ is the surface runoff lag coefficient (days), and
* $t_{\text{conc}}$ is the time of concentration for the HRU (hr).

The expression $1 - \exp(-surlag / t_{\text{conc}})$ represents the fraction of total available sediment allowed to leave the HRU on any one day, identical to the surface runoff lag fraction documented in [Surface Runoff Lag](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.4-surface-runoff-lag.md). Figure 4:1-1 plots values for this expression at different values of $surlag$ and $t_{\text{conc}}$; for a given time of concentration, decreasing $surlag$ retains more sediment in storage.

<figure><img src="../../../.gitbook/assets/sed5.jpg" alt="Curves showing fraction of surface runoff storage reaching the stream from 0 to 1.0 versus time of concentration from 0 to 20 hours for surface runoff lag coefficients (surlag) from 1 to 12"><figcaption><p>Figure 4:1-1: Influence of $surlag$ and $t_{\text{conc}}$ on fraction of surface runoff and sediment released.</p></figcaption></figure>

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Surface sediment lag and release | 4:1.4.1 | Direct (with source discrepancies). Evaluates daily and sub-daily storage release using `brt(j)` in [`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L96-L122), with a post-loop duplicate subtraction of `sedyld(j)` at line 254 and a sub-daily `surf_bs(2,j)` accumulation inside the step loop at line 117. |

Daily and sub-daily sediment lag routing executes in [`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L96-L122) using the precomputed HRU release fraction `brt(j)` ([`time_conc_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_conc_init.f90#L70-L75) scales `tconc` by `time%dtm / 60.` when `time%step > 1`). Particle-size yields (`sanyld`, `silyld`, `clayld`, `sagyld`, `lagyld`) are lagged separately once using the same `brt(j)` factor (added at [`stor_surfstor.f90#L124-L128`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L124-L128), released at [`#L190-L194`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L190-L194), and subtracted once at [`#L255-L259`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L255-L259)).

[`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L96-L122)

```fortran
      if (time%step == 1) then
         surf_bs(2,j) = Max(1.e-9, surf_bs(2,j) + sedyld(j))
         sedyld(j) = surf_bs(2,j) * brt(j)
         surf_bs(2,j) = surf_bs(2,j) - sedyld(j)

      else !subdaily time steps, Jaehak Jeong 2011
        sedprev = hhsurf_bs(2,j,time%step)

        do k=1,time%step
          !! Left-over (previous timestep) + inflow (current  timestep)
          ! hhsurf_bs(2,j,k) = Max(0., sedprev + hhsedy(j,k))
          hhsurf_bs(2,j,k) = Max(1.e-9, sedprev + hhsedy(j,k))
          if (hhsurf_bs(2,j,k) == 1.e-9) hhsurf_bs(2,j,k) = 0.0


          !! new estimation of sediment reaching the main channel
          hhsedy(j,k) = hhsurf_bs(2,j,k) * brt(j)! tons
          hhsurf_bs(2,j,k) = hhsurf_bs(2,j,k) - hhsedy(j,k)

          !! lagged at the end of time step
          sedprev = hhsurf_bs(2,j,k)
          surf_bs(2,j) = Max(1.e-9, surf_bs(2,j) + sedyld(j))
        end do

        !! daily total sediment yield from the HRU
        sedyld(j) = sum(hhsedy(j,:))
      endif
```

Three implementation details apply from source reading: first, both daily (`Max(1.e-9, ...)`) and sub-daily paths impose a minimum storage floor of `1.e-9` metric tons (daily routing retains `1.e-9` tons on dry days, whereas sub-daily resets `1.e-9` to `0.0`); second, inside the sub-daily loop (`#L104-L118`), `surf_bs(2,j)` is incremented repeatedly by daily `sedyld(j)` at every time step `k = 1..time%step` (`#L117`); and third, after nutrient lag routing, [`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L254) subtracts `sedyld(j)` from `surf_bs(2,j)` a second time (left over after line 188's release statement was commented out), reducing carried-over daily sediment storage below Equation 4:1.4.1.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $sed$ (metric tons) | `sedyld(j)` | Released daily or summed from sub-daily `hhsedy(j,:)` in [`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L98-L121) |
| $sed'$ (metric tons) | `sedyld(j)` (`hhsedy(j,k)`) entering `stor_surfstor` | Generated by [MUSLE](musle/README.md) (`ero_ysed`), plus lateral/tile sediment from [swr\_latsed](sediment-in-lateral-and-groundwater-flow.md), or `ero_ovrsed` (`hhsedy`) |
| $sed_{\text{stor},i-1}$ (metric tons) | `surf_bs(2,j)` (`hhsurf_bs(2,j,k)`) | Lag storage array carried across days or sub-daily steps |
| $surlag$ (days) | `bsn_prm%surlag` | [surq\_lag](../../../introduction-1/basin-1/parameters.bsn/surq_lag.md) in `parameters.bsn` (values `< 1.e-6` reset to `4.0`) |
| $t_{\text{conc}}$ (hr) | `tconc(j)` | HRU time of concentration folded into `brt(j)`; see [Surface Runoff Lag](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.4-surface-runoff-lag.md) |

### Changes from SWAT 2009

* Daily sediment lag preserves SWAT 2009 Equation 4:1.4.1 in theoretical form.
* Adds explicit sub-daily sediment lag storage and moves the surface runoff lag coefficient into the basin parameters file (Table 4:1-7).

Table 4:1-7: SWAT+ input variables that pertain to sediment lag calculations.

| SWAT 2009 variable | SWAT+ field | Origin |
| --- | --- | --- |
| `SURLAG` | `bsn_prm%surlag` | [surq\_lag](../../../introduction-1/basin-1/parameters.bsn/surq_lag.md) in `parameters.bsn` |
| `OV_N`, `SLSUBBSN`, `HRU_SLP` | `hru(j)%luse%ovn`, `hru(j)%topo%slope_len`, `hru(j)%topo%slope` | Used in `time_conc_init` for `tconc(j)` and `brt(j)` |

### Related literature

* Arnold, J. G., J. R. Williams, and D. R. Maidment. (1995). Continuous-time water and sediment-routing model for large basins. *Journal of Hydraulic Engineering*, 121(2), 171–183.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:1.4, Eq. 4:1.4.1, Fig. 4:1-1, Table 4:1-7, pp. 263–264. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=288)
