# Soil Moisture and Percolation

Suspended solids and dead biomass accumulate as plaque in the biozone. As plaque occupies pore space, it lowers the amount of water the layer can hold at saturation.

$$
\theta_{\text{s}}=\phi_0 z_{\text{bz}}-\frac{P}{10\,\rho_{\text{bm}}} \qquad \text{6:4.1.8}
$$

where:

- $\theta_{\text{s}}$ is the saturated water depth (mm).
- $\phi_0$ is the soil porosity (dimensionless).
- $z_{\text{bz}}$ is the biozone thickness (mm).
- $P$ is the plaque mass (kg/ha).
- $\rho_{\text{bm}}$ is the biomass density ($\text{kg/m}^3$).

The factor of 10 converts plaque volume per hectare to an equivalent depth.

The daily biozone water balance adds septic tank effluent and water draining from the layer above. It subtracts percolation, evapotranspiration, and lateral flow.

$$
\theta^{t}=\theta^{t-1}+d_{\text{in}}+I_{\text{above}}-I_{\text{p}}-ET-Q_{\text{lat}} \qquad \text{6:4.1.9}
$$

where:

- $\theta^{t}$ and $\theta^{t-1}$ are the biozone water depths at the end and start of day $t$ (mm).
- $d_{\text{in}}$ is the effluent depth applied during the day (mm).
- $I_{\text{above}}$ is the percolation received from the layer above (mm).
- $I_{\text{p}}$ is the percolation to the next layer (mm).
- $ET$ is the evapotranspiration from the biozone (mm).
- $Q_{\text{lat}}$ is the lateral drainage (mm).

Water above field capacity can drain. [Percolation](../../../section-2-hydrology/chapter-2-3-soil-water/2-3.2-percolation.md) gives the storage-routing equation, which releases an exponential share of the excess water each day. In the biozone, the release cannot exceed the depth that the [clogged conductivity](clogging-effect-on-hydraulic-conductivity.md) allows in one day.

$$
I_{\text{p}}=\min(24\,K_{\text{bz}},\,I_{\text{excess}}) \qquad \text{6:4.1.10}
$$

where:

- $I_{\text{p}}$ is the percolation to the next layer (mm).
- $K_{\text{bz}}$ is the biozone hydraulic conductivity (mm/h).
- $I_{\text{excess}}$ is the storage-routing release (mm).

The factor of 24 is the number of hours in a day.

As saturation capacity approaches field capacity, the space available for gravity drainage disappears. Continued loading can saturate the overlying layers and bring water to the surface.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:4.1.8 Saturated storage | $\theta_{\text{s}}=\phi_0 z_{\text{bz}}-\frac{P}{10\,\rho_{\text{bm}}}$ | **Direct**. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L196-L199) computes initial depth as porosity times thickness and deducts `plqm / (bd * 10)` for plaque mass in kg/ha. |
| 6:4.1.9 Biozone water balance | $\theta^{t}=\theta^{t-1}+d_{\text{in}}+I_{\text{above}}-I_{\text{p}}-ET-Q_{\text{lat}}$ | **Modified**. [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L92-L117) routes water across soil layers. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L117-L125) uses HRU area and receives zero septic inflow. |
| 6:4.1.10 Conductivity-limited percolation | $I_{\text{p}}=\min(24\,K_{\text{bz}},\,I_{\text{excess}})$ | **Direct**. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L94-L117) takes the minimum for active seepage before subsequent adjustments. |
| Storage routing and travel time | Not an equation | **Modified**. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L75-L96) retains the exponential with the altered travel time. |
| Current-day biozone percolation | Not an equation | **Modified**. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L98-L102) records only the active branch result. Reuse of stale or partial percolation in [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L122-L123) is a suspected defect. |
| Dedicated septic overflow | Not an equation | **Not implemented**. General soil saturation excess is handled in [swr_satexcess.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_satexcess.f90#L42-L92). |
| Conductivity, travel time, and seepage bounds | Not an equation | **Code-only safeguard**. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L79-L96) bounds conductivity, floors travel time and seepage, and substitutes the failing travel time. |

#### Inputs used in biozone water routing

- Biozone placement depth and thickness: `dp_bioz`, `thk_bioz` (mm). Input: [dp_bioz](../../../../introduction-1/structural-practices/septic.str/dp_bioz.md), [thk_bioz](../../../../introduction-1/structural-practices/septic.str/thk_bioz.md) via [soils_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L316-L347)
- Biomass density and field-capacity parameters: `bm_dens`, `fc_lin`, `fc_exp`. Input: [bm_dens](../../../../introduction-1/structural-practices/septic.str/bm_dens.md), [fc_lin](../../../../introduction-1/structural-practices/septic.str/fc_lin.md), [fc_exp](../../../../introduction-1/structural-practices/septic.str/fc_exp.md) via [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L191-L199)
- Soil saturated hydraulic conductivity: `soil(j)%phys(bz_lyr)%k` (mm/h). Input: [soil_k](../../../../introduction-1/soils/soils.sol/soil_k.md)
- Operation flag, start year, and recovery duration: `opt`, `yr`, `t_fail` (days). Input: [operation](../../../../introduction-1/structural-practices/septic.str/operation.md), [yr](../../../../introduction-1/structural-practices/septic.str/yr.md), [t_fail](../../../../introduction-1/structural-practices/septic.str/t_fail.md)
- Per-capita effluent rate: `q_rate` (unread at runtime; `0.227` m³/person/day in [Osu_1hru](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/refdata/Osu_1hru/septic.sep#L2-L4)). Input: [q_rate](../../../../introduction-1/databases/septic.sep/q_rate.md)

#### Effluent inflow and soil-water routing

[allocate_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L49-L56) initializes the effluent depth `qstemm` and the failure counter to zero, and [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L46-L51) resets them. A whole-tree search of the current SWAT+ source found only zero initialization and reset for `qstemm`. This is a suspected missing-inflow bug. The soil-water branch adds zero even in an operating, unfrozen septic layer, and the biozone converts the same zero depth into an effluent volume.

For the `sep_biozone` effluent inflow and percolation volume conversions (`qi`, `qin`, `qout`), see [Integration of Biozone Algorithm](../integration-of-biozone-algorithm/README.md). [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L359-L360) calls soil-water routing before the biozone update in [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L414-L419). [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L86-L127) adds water from the overlying layer, conditionally adds effluent, and deducts percolation, lateral flow, and any layer tile flow. A separate call handles evapotranspiration earlier in [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L307-L307). Micropore routing requires more than `1.e-5` mm above field capacity and exits immediately for frozen layers, as shown in [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L53-L58); following the biozone conductivity calculation owned in [Clogging Effect on Hydraulic Conductivity](clogging-effect-on-hydraulic-conductivity.md), lines 92–102 apply the 2 h floor, storage routing, and conductivity limit in [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L92-L102):

```fortran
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

[sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L196-L199)

```fortran
    !! Saturated water content in the biozone - Eq. 4-7
    ! mm = mm - kg/ha / (kg/m^3 * 10)
      soil(j)%phys(bz_lyr)%ul = soil(j)%phys(bz_lyr)%por *                &
                          sep(isep)%thk-plqm(j) /(sep(isep)%bd*10.)
```

[sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L132-L160) exits early for a system already failing and restores active operation and resets selected pools if the failure duration has elapsed, and triggers failure at lines 201–204 (both blocks are owned in [Simulating Active and Failing Systems](../integration-of-biozone-algorithm/simulating-active-and-failing-systems.md)). The failure counter increments only if already positive. Its initial and reset values are zero, and the transition to failing has no assignment to start it. A whole-tree search found no positive writer. This is a suspected recovery bug in the current SWAT+ source. A positive `t_fail` cannot be reached by this counter. A nonpositive threshold can be satisfied at zero.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\theta_{\text{s}}$ (mm) | `soil(j)%phys(bz_lyr)%ul` | Recomputed each active day |
| $\phi_0$ | `soil(j)%phys(bz_lyr)%por` | Set in soil initialization |
| $z_{\text{bz}}$ (mm) | `sep(isep)%thk` | [thk\_bioz](../../../../introduction-1/structural-practices/septic.str/thk_bioz.md) in `septic.str` |
| $P$ (kg/ha) | `plqm(j)` | See [Fate and Transport of Bacterial Biomass](fate-and-transport-of-bacterial-biomass.md) |
| $\rho_{\text{bm}}$ ($\text{kg/m}^3$) | `sep(isep)%bd` | [bm\_dens](../../../../introduction-1/structural-practices/septic.str/bm_dens.md) in `septic.str` |
| $\theta^{t}$, $\theta^{t-1}$ (mm) | `soil(j)%phys(j1)%st` | Layer storage above the wilting point |
| $d_{\text{in}}$ (mm) | `qstemm(j)` | Never assigned a nonzero value |
| $I_{\text{above}}$, $I_{\text{p}}$ (mm) | `sepday` | Passed from layer to layer; saved as `bz_perc(j)` for the biozone |
| $ET$, $Q_{\text{lat}}$ (mm) | Removed from `st` in the evapotranspiration routines; `latlyr` | Lateral flow is computed in `swr_percmicro` |
| $K_{\text{bz}}$ (mm/h) | `sol_k_sep` | See [Clogging Effect on Hydraulic Conductivity](clogging-effect-on-hydraulic-conductivity.md) |
| $I_{\text{excess}}$ (mm) | `sepday` before the limit | Exponential release over 24 h |

### Changes from SWAT 2009

SWAT 2009 describes daily septic loading and starts the failure period after the upper layers become fully saturated. SWAT+ retains soil-water routing and the failure transition, but no active code supplies the septic inflow or starts the failure timer. SWAT 2009 expresses effluent as a volume over the drainfield area. SWAT+ applies it as a depth over the HRU and also routes water from the layer above.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:4.1.5, Eqs. 8–12 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Siegrist, R.L. et al., 2005. Quantifying Site-Scale Processes and Watershed-Scale Cumulative Effects of Decentralized Wastewater Systems. Project No. WU-HT-00-27. Prepared for the National Decentralized Water Resources Capacity Development Project, Washington University, St. Louis, MO, by the Colorado School of Mines.
