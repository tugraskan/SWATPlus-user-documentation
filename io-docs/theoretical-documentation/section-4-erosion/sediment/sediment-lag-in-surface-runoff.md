# Sediment Lag in Surface Runoff

In large HRUs with a time of concentration greater than 1 day, only a fraction of generated surface runoff and detached sediment reaches the main channel on the day it is produced. SWAT+ applies a first-order storage-and-release lag to hold back part of the daily sediment load and release it over subsequent days:

$$sed = \left(sed' + sed_{stor,i-1}\right)\left(1 - \exp\!\left[-\frac{surlag}{t_{conc}}\right]\right) \qquad \text{4:1.4.1}$$

where:
* $sed$ is the amount of sediment discharged from the HRU on day $i$ (metric tons),
* $sed'$ is the sediment yield generated on day $i$ (metric tons),
* $sed_{stor,i-1}$ is the sediment stored in surface runoff lag from the previous day (metric tons),
* $surlag$ is the surface runoff lag coefficient (days),
* $t_{conc}$ is the time of concentration for the HRU (hr).

The release fraction $\left(1 - \exp[-surlag / t_{conc}]\right)$ is identical to the surface runoff lag fraction, documented in [Surface Runoff Lag](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.4-surface-runoff-lag.md). Figure 4:1-1 illustrates how decreasing $surlag$ at a given $t_{conc}$ retains a larger fraction of sediment in storage.

![](../../../.gitbook/assets/sed5.jpg)

Figure 4:1-1: Daily surface sediment release fraction as a function of $surlag$ and time of concentration $t_{conc}$.

### Source Code Implementation

**Classification: Direct implementation.** Daily and sub-daily sediment lag routing executes in `stor_surfstor` using the precomputed HRU release fraction `brt(j)`. Particle-size yields (`sanyld`, `silyld`, `clayld`, `sagyld`, `lagyld`) are lagged separately using the same `brt(j)` factor (`L124-L128`, `L190-L194`).

Sediment storage and release routing occur in [`stor_surfstor.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L96-L122):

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

Notice two implementation details from source reading: first, both daily (`Max(1.e-9, ...)`) and sub-daily paths impose a minimum storage floor of `1.e-9` metric tons (daily routing retains `1.e-9` tons on dry days, whereas sub-daily resets `1.e-9` to `0.0`); second, inside the sub-daily loop (`L104-L118`), `surf_bs(2,j)` is incremented repeatedly by daily `sedyld(j)` at every time step `k = 1..time%step` (`L117`).

Table 4:1-7: SWAT+ input variables that pertain to sediment lag calculations.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $sed$ (metric tons) | `sedyld(j)` | Released daily or summed from sub-daily `hhsedy(j,:)` |
| $sed_{stor,i-1}$ (metric tons) | `surf_bs(2,j)` (`hhsurf_bs(2,j,k)`) | Lag storage array carried across days/sub-daily steps |
| $1 - \exp(-surlag / t_{conc})$ | `brt(j)` | Computed from [surq\_lag](../../../introduction-1/basin-1/parameters.bsn/surq_lag.md) in `time_conc_init`; see [Surface Runoff Lag](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.4-surface-runoff-lag.md) |

### Related literature

Equation 4:1.4.1 follows the SWAT surface runoff storage lag formulation (Arnold et al., 1995), extended to sub-daily routing in SWAT+.

### Changes from SWAT 2009

Daily sediment lag matches SWAT 2009 Equation 4:1.4.1; SWAT+ adds explicit sub-daily sediment lag storage (`hhsurf_bs`) and shifts the `surlag` input to `parameters.bsn`.
