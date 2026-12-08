# Soil Moisture and Percolation

Suspended solids and dead biomass accumulate as plaque in the biozone. As plaque occupies pore space, it lowers the amount of water the layer can hold at saturation.

$$
\theta_{s}=\theta_{si}-\frac{M_{\text{plaque}}}{\rho_{\text{bio}}} \qquad \text{(8)}
$$

where $\theta_{s}$ and $\theta_{si}$ are the saturated water depths with and without plaque (mm), $M_{\text{plaque}}$ is plaque mass per unit area (kg/m²), and $\rho_{\text{bio}}$ is biomass density (kg/m³). The quotient is converted from metres to millimetres.

The daily biozone water balance adds septic tank effluent and subtracts percolation, evapotranspiration, and lateral flow.

$$
\theta^{t}=\theta^{t-1}+\frac{Q_{\text{STE}}}{10 A_{d}}-I_{p}-ET-Q_{\text{lat}} \qquad \text{(9)}
$$

where:

- $\theta^{t}$ and $\theta^{t-1}$ are biozone water depths at the end and start of day $t$ (mm).
- $Q_{\text{STE}}$ is the daily septic tank effluent volume (m³).
- $A_{d}$ is the drainfield area (ha). One millimetre over one hectare equals 10 m³.
- $I_{p}$ is percolation to the next layer (mm over the day).
- $ET$ is evapotranspiration from the biozone (mm over the day).
- $Q_{\text{lat}}$ is lateral drainage (mm over the day).

Conductivity sets the upper limit on percolation.

$$
I_{\text{pot}}=K_{\text{bz}}\Delta t \qquad \text{(10)}
$$

where $I_{\text{pot}}$ is the conductivity limit (mm), $K_{\text{bz}}$ is biozone hydraulic conductivity (mm/h), and $\Delta t$ is the time step (24 h for daily routing).

$$
TT_{\text{perc}}=\frac{\theta_{s}-\theta_{f}}{K_{\text{bz}}}
$$

where $TT_{\text{perc}}$ is the travel time (h), $\theta_{s}$ is the saturated water depth (mm), $\theta_{f}$ is the water depth at field capacity (mm), and $K_{\text{bz}}$ is biozone hydraulic conductivity (mm/h).

Storage routing releases water only above field capacity.

$$
I_{\text{excess}}=\begin{cases}
(\theta-\theta_{f})[1-\exp(-\Delta t/TT_{\text{perc}})] & \theta>\theta_{f},\\
0 & \theta\le\theta_{f}.
\end{cases} \qquad \text{(11)}
$$

where:

- $I_{\text{excess}}$ is the depth released by storage routing during the time step (mm).
- $\theta$ is the water depth before drainage (mm).
- $\theta_{f}$ is the water depth at field capacity (mm).
- $\Delta t$ is the time step (h).
- $TT_{\text{perc}}$ is the percolation travel time (h).

$$
I_{p}=\min(I_{\text{pot}},I_{\text{excess}}) \qquad \text{(12)}
$$

where $I_{p}$ is actual percolation (mm), $I_{\text{pot}}$ is the conductivity limit (mm), and $I_{\text{excess}}$ is the storage-routing release (mm).

As saturation capacity approaches field capacity, the space available for gravity drainage disappears. Continued loading can saturate the overlying layers and bring water to the surface.

### Source Code Implementation

#### Inputs used in biozone water routing

| Input | How SWAT+ uses it |
| --- | --- |
| [dp_bioz](../../../../introduction-1/structural-practices/septic.str/dp_bioz.md) and [thk_bioz](../../../../introduction-1/structural-practices/septic.str/thk_bioz.md) | Locate and size the biozone in [soils_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L316-L347). Thickness also scales the initial saturation depth. |
| [bm_dens](../../../../introduction-1/structural-practices/septic.str/bm_dens.md), [fc_lin](../../../../introduction-1/structural-practices/septic.str/fc_lin.md), and [fc_exp](../../../../introduction-1/structural-practices/septic.str/fc_exp.md) | Biomass density converts plaque mass to a depth deduction and scales the field-capacity update. The two coefficients shape that update in [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L191-L199). |
| [soil_k](../../../../introduction-1/soils/soils.sol/soil_k.md) | Layer saturated conductivity controls the baseline travel time and scales and caps the effective biozone conductivity. |
| [operation](../../../../introduction-1/structural-practices/septic.str/operation.md), [yr](../../../../introduction-1/structural-practices/septic.str/yr.md), and [t_fail](../../../../introduction-1/structural-practices/septic.str/t_fail.md) | Biozone reactions require an operating system at or after its start year and soil above freezing. The failure-duration input sets the recovery threshold. |
| [q_rate](../../../../introduction-1/databases/septic.sep/q_rate.md) | The per-capita effluent rate is read into the database. The pinned source has no consumer of the stored rate. The [Osu_1hru database](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/refdata/Osu_1hru/septic.sep#L2-L4) supplies 0.227 m³ per person per day for both generic rows. |

#### Effluent inflow and soil-water routing

[allocate_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L49-L56) initializes the effluent depth `qstemm` and the failure counter to zero. The whole-tree search at `43ce5456` found only zero initialization and reset for `qstemm`. This is a suspected missing-inflow bug. The soil-water branch adds zero even in an operating, unfrozen septic layer, and the biozone converts the same zero depth into an effluent volume.

[zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L46-L51)

```fortran
      bz_perc = 0.
      plqm = 0.
      qstemm = 0
      i_sep = 0
      sep_opt= 1
      sep_tsincefail = 0
```

[sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L117-L125)

```fortran
    ! initial water volume
    qi = (soil(j)%phys(bz_lyr)%st + soil(j)%ly(bz_lyr-1)%prk + qstemm(j)) *   &
                                              bza * 10. !m3
    ! STE volume
    qin = qstemm(j) * bza * 10. ! m^3
    ! leaching to septic layer
    qout = bz_perc(j) * bza * 10. !m3/d
    ! final volume
    hvol = soil(j)%phys(bz_lyr)%st * bza * 10.
```

[hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L359-L360) calls soil-water routing before the biozone update in [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L414-L419). [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L86-L127) adds water from the overlying layer, conditionally adds effluent, and deducts percolation, lateral flow, and any layer tile flow. A separate call handles evapotranspiration earlier in [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L307-L307). Micropore routing requires more than `1.e-5` mm above field capacity and exits immediately for frozen layers, as shown in [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L53-L58).

[swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L75-L102)

```fortran
      soil(j)%phys(ly1)%hk = (soil(j)%phys(ly1)%ul - soil(j)%phys(ly1)%fc) / soil(j)%phys(ly1)%k

      !! septic changes 1/28/09 
      if (ly1 == i_sep(j)) then
         if (sep(isep)%opt  == 1) then !active system
           sol_k_sep = soil(j)%phys(ly1)%k * (soil(j)%phys(ly1)%st - soil(j)%phys(ly1)%fc) /     &
                                              (soil(j)%phys(ly1)%ul - soil(j)%phys(ly1)%fc)
           sol_k_sep = Max(1.e-6, sol_k_sep)
           sol_k_sep = Min(soil(j)%phys(ly1)%k, sol_k_sep)
           soil(j)%phys(ly1)%hk = (soil(j)%phys(ly1)%hk - soil(j)%phys(ly1)%fc) / sol_k_sep
         
         elseif (sep(isep)%opt  == 2) then !failing system
           soil(j)%phys(ly1)%hk = 1.e10
         endif
      endif 
      !!  septic changes 1/28/09
      
      soil(j)%phys(ly1)%hk = Max(2., soil(j)%phys(ly1)%hk)

      !! compute seepage to the next layer
      sepday = (soil(j)%phys(ly1)%st - soil(j)%phys(ly1)%fc) * (1. - Exp(-24. / soil(j)%phys(ly1)%hk))
      sepday = Max(0., sepday)
      
      !! limit maximum seepage from biozone layer below potential perc amount
      if(ly1 == i_sep(j).and.sep(isep)%opt ==1) then
        sepday = min(sepday,sol_k_sep *24.)
        bz_perc(j) = sepday
      end if
```

In the active branch, the travel-time expression subtracts field capacity (mm) from baseline travel time (h) before dividing by conductivity. This is a suspected unit-mismatch bug. The 2 h floor can mask a negative intermediate. The failing branch uses `1.e10` h to suppress vertical drainage. `bz_perc` captures the conductivity-limited active seepage before later adjustments in [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L104-L117). It can retain a previous value when its only write is skipped, or hold only the last qualifying value when routing uses multiple passes.

#### Ponding and failure

[swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L135-L136) calls the general saturation-excess routine. [swr_satexcess.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_satexcess.f90#L42-L69) moves water above saturation upward and checks remaining soil storage. [swr_satexcess.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_satexcess.f90#L71-L92) routes residual water to runoff without depressional storage. With storage, a weir test selects the outflow/runoff branch or adds the excess to ponded storage. This pathway can route ordinary soil water. The septic routine zeroes `qsrf` in [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L107-L110) and has no dedicated septic overflow calculation.

[sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L196-L204)

```fortran
    !! Saturated water content in the biozone - Eq. 4-7    
    ! mm = mm - kg/ha / (kg/m^3 * 10)
      soil(j)%phys(bz_lyr)%ul = soil(j)%phys(bz_lyr)%por *                & 
                          sep(isep)%thk-plqm(j) /(sep(isep)%bd*10.)

    if(soil(j)%phys(bz_lyr)%ul.le.soil(j)%phys(bz_lyr)%fc) then
      soil(j)%phys(bz_lyr)%ul = soil(j)%phys(bz_lyr)%fc
      sep(isep)%opt  = 2
    endif
```

[sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L132-L160) exits early for a system already failing and restores active operation and resets selected pools if the failure duration has elapsed. The failure counter increments only if already positive. Its initial and reset values are zero, and the transition to failing has no assignment to start it. The whole-tree search found no positive writer. This is a suspected recovery bug in `43ce5456`. A positive `t_fail` cannot be reached by this counter. A nonpositive threshold can be satisfied at zero.

[sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L132-L140)

```fortran
    !! Failing system: STE saturates upper soil layers
    if (sep(isep)%opt == 2) then
      
      ! increment the number of failing days
      if(sep_tsincefail(j)>0) sep_tsincefail(j) = sep_tsincefail(j) + 1

      ! convert the failing system into an active system if duration of failing ends
      if (sep_tsincefail(j) >= sep(isep)%tfail) then
         sep(isep)%opt  = 1
```

#### Equation-to-code status at 43ce5456

| Equation or behavior | Status | Implementation |
| --- | --- | --- |
| (8) Plaque reduces saturation capacity | Direct | [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L196-L199) computes initial depth as porosity times thickness and deducts `plqm / (bd * 10)` for plaque mass in kg/ha. |
| (9) Water balance | Modified | [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L92-L117) routes water across soil layers. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L117-L125) uses HRU area and receives zero septic inflow. |
| (10) Conductivity limit | Direct | [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L98-L102) multiplies biozone conductivity by 24 h. |
| (11) Storage routing and travel time | Modified | [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L75-L96) retains the exponential with the altered travel time. |
| (12) Minimum of the two depths | Direct | [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L94-L117) takes the minimum for active seepage before subsequent adjustments. |
| Current-day biozone percolation | Modified | [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L98-L102) records only the active branch result. Reuse of stale or partial percolation in [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L122-L123) is a suspected defect. |
| Dedicated septic overflow | Not implemented | General soil saturation excess is handled in [swr_satexcess.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_satexcess.f90#L42-L92). |
| Hydraulic failure and timed recovery | Modified | [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L201-L204) switches the system to failing. The zero-start counter in [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L132-L160) stalls recovery for positive durations. |
| Conductivity, travel time, and seepage bounds | Code-only safeguard | [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L79-L96) bounds conductivity, floors travel time and seepage, and substitutes the failing travel time. |

### Changes from SWAT 2009

The SWAT 2009 theory report (Tier A) describes daily septic loading and starts the failure period after the upper layers become fully saturated. SWAT+ retains soil-water routing and the failure transition at this commit, with no working septic inflow assignment or start for the failure timer. [SWAT 2009 theory, pp. 398–402](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=425)

### Related literature

- **Tier A — Neitsch et al. (2011).** The SWAT 2009 theory report gives equations (8)–(12). The edition is listed in the [theory references](../../../references.md). [Original report, pp. 398–399](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=425)
- **Tier A — Neitsch et al. (2005).** The original SWAT 2005 theory manual gives the storage-routing exponential in section 2:3.2, the basis for (11). This edition is missing from the theory references. [Original report, pp. 146–147](https://swat.tamu.edu/media/1292/SWAT2005theory.pdf#page=164)
- **Tier E — Source constants.** The conductivity floor, 2 h travel-time floor, and failing travel time come from [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L79-L96).
