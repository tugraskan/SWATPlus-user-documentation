# Sediment Lag in Surface Runoff

In large land areas with a time of concentration greater than 1 day, only a portion of the surface runoff will reach the main channel on the day it is generated. SWAT+ incorporates a surface runoff storage feature to lag a portion of the surface runoff release to the main channel. Sediment in the surface runoff is lagged as well.

Once the sediment load in surface runoff is calculated, the amount of sediment released is calculated:

$$sed = \left(sed' + sed_{\text{stor},i-1}\right)\left(1 - \exp\!\left[-\frac{surlag}{t_{\text{conc}}}\right]\right) \qquad \text{4:1.4.1}$$

where:

* $sed$ is the amount of sediment discharged from the HRU on day $i$ (metric tons),
* $sed'$ is the sediment yield generated in the HRU on day $i$ (metric tons),
* $sed_{\text{stor},i-1}$ is the sediment stored or lagged from the previous day (metric tons),
* $surlag$ is the surface runoff lag coefficient, and
* $t_{\text{conc}}$ is the time of concentration for the HRU (hr).

The expression $1 - \exp(-surlag / t_{\text{conc}})$ represents the fraction of the total available sediment that will be allowed to leave the HRU on any one day. It is the same fraction used for [Surface Runoff Lag](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.4-surface-runoff-lag.md). Figure 4:1-1 plots values for this expression at different values of $surlag$ and $t_{\text{conc}}$; for a given time of concentration, decreasing $surlag$ retains more sediment in storage.

<figure><img src="../../../.gitbook/assets/sed5.jpg" alt="Curves showing fraction of surface runoff storage reaching the stream from 0 to 1.0 versus time of concentration from 0 to 20 hours for surface runoff lag coefficients (surlag) from 1 to 12"><figcaption><p>Figure 4:1-1: Influence of $surlag$ and $t_{\text{conc}}$ on fraction of surface runoff and sediment released.</p></figcaption></figure>

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Sediment lag in surface runoff | 4:1.4.1 | Direct; see known implementation issues below. |

The release fraction `brt` is [calculated at startup](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_conc_init.f90#L70-L75) for each HRU. On each day, the sediment load from [MUSLE](musle/README.md), upslope, urban areas, wetlands, and [lateral and tile flow](sediment-in-lateral-and-groundwater-flow.md) enters storage, and the fraction is released. Filter strips and other conservation practices are applied afterward.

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

With a sub-daily time step, the same calculation is made in each time step with a fraction adjusted for its length. The sediment entering storage is then the splash and overland flow erosion calculated for that time step.

The sand, silt, clay, and aggregate loads are [lagged separately](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L190-L194) with the same fraction.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $sed$ (metric tons) | `sedyld(j)` after release | Calculated from the equation above |
| $sed'$ (metric tons) | `sedyld(j)` before release, or `hhsedy(j,k)` with a sub-daily time step | Sediment load generated in the HRU |
| $sed_{\text{stor},i-1}$ (metric tons) | `surf_bs(2,j)`, or `hhsurf_bs(2,j,k)` with a sub-daily time step | Carried over from the previous day or time step |
| $surlag$ | `bsn_prm%surlag` | Input: [surq\_lag](../../../introduction-1/basin-1/parameters.bsn/surq_lag.md) in `parameters.bsn` |
| $t_{\text{conc}}$ (hr) | `tconc(j)` | Calculated at startup; see [Time of Concentration](../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.3-peak-runoff-rate/2-1.3.1-time-of-concentration/README.md) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Daily runs lose up to half of the sediment:** the released sediment is subtracted from storage [once](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L99) and then [a second time](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L254) at the end of the routine. When the release fraction is 0.5 or less, half of the sediment is never delivered over the length of a run. With the default lag coefficient of 4, this applies to every HRU with a time of concentration longer than about 5.8 hours. In HRUs with a larger fraction, the loss is smaller but can still reach half when sediment is produced on consecutive days. The particle-size loads are not affected (from source reading).
* **Sub-daily runs discard most sediment sources:** the [sub-daily calculation](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stor_surfstor.f90#L101-L122) replaces the sediment load with splash and overland flow erosion, which is [calculated only with the Green & Ampt option](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ovrsed.f90#L133). Sediment from MUSLE, upslope, wetlands, and lateral and tile flow is lost. With the curve number method, the HRU sediment yield is zero (from source reading).

</details>

### Changes from SWAT 2009

* The equation is the same. It can also be applied at a sub-daily time step.
* The lag coefficient is entered in the basin parameters file.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:1.4, Eq. 4:1.4.1, Fig. 4:1-1, pp. 263–264. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=288)
