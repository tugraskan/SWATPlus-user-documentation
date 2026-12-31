# Field Capacity

Unlike natural soil layers, the field capacity of a septic biozone changes over time because filamentous live bacterial biomass retains additional water. Each day, field capacity increases as a function of the change in live biomass and the remaining drainable pore space between saturation and field capacity at the start of the step:

$$
\theta_{\text{f}}^{t} =
\theta_{\text{f}}^{t-1} +
\Phi \left(\theta_{\text{s}}^{t-1} - \theta_{\text{f}}^{t-1}\right)^{\xi}
\frac{\Delta B}{10 \rho_{\text{bm}}}
\qquad \text{(6)}
$$

where:

* $t$ and $t-1$ denote the current and preceding daily steps,
* $\theta_{\text{f}}^{t}$ and $\theta_{\text{f}}^{t-1}$ are biozone field capacity at the end and start of the day (mm),
* $\theta_{\text{s}}^{t-1}$ is saturated water storage at the start of the day (mm),
* $\Phi$ is the linear field-capacity coefficient (listed as dimensionless in SWAT 2009; dimensionally $\text{mm}^{-\xi}$ when paired with a depth raised to $\xi$),
* $\xi$ is the exponential field-capacity coefficient (dimensionless),
* $\Delta B$ is the daily net change in live bacterial biomass (kg/ha),
* $\rho_{\text{bm}}$ is the bulk density of live bacterial biomass ($\text{kg/m}^3$), and
* $10$ converts biomass volume per hectare to an equivalent water depth (mm).

Simultaneously, accumulated plaque reduces saturated water storage (see Eq. (8) in [Soil Moisture and Percolation](soil-moisture-and-percolation.md)). When saturated storage converges on field capacity, the biozone loses drainable pore space and transitions to hydraulic failure (see [Simulating Active and Failing Systems](../integration-of-biozone-algorithm/simulating-active-and-failing-systems.md)).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Dynamic field capacity $\theta_{\text{f}}^{t}$ | (6) | Modified in [`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L191-L194); uses `rbiom(j)` carried in from the previous active call (floored at `1.e-06` kg/ha at `#L303`). |
| Minimum daily biomass increment | Code-only safeguard | [`sep_biozone.f90#L303`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L303) prevents net daily biomass losses from reducing `fc` through Eq. (6). |
| Hydraulic failure transition | Direct | [`sep_biozone.f90#L201-L204`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L201-L204) sets `ul = fc` and `sep(isep)%opt = 2` when `ul <= fc`. |

#### Soil initialization and daily update

Normal soil initialization computes porosity from bulk density and initializes `ul` and `fc` as water depths **above wilting point** ([`soil_phys_init.f90#L76-L102`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_phys_init.f90#L76-L102), [`#L143-L152`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_phys_init.f90#L143-L152), [`soil_module.f90#L46-L55`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_module.f90#L46-L55)). Biozone placement and layer splitting occur in [`soils_init.f90#L316-L348`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L316-L348) and [`layersplit.f90#L25-L51`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/layersplit.f90#L25-L51).

Each active day, [`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L191-L194) updates `fc` using the stored `rbiom(j)` increment (`0.` initially from [`zero1.f90#L45`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L45), then updated at [`sep_biozone.f90#L300-L306`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L300-L306)) and biomass density `bd` (read directly without a fallback guard in [`sep_read.f90#L42-L44`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_read.f90#L42-L44), [`septic_data_module.f90#L28-L40`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_data_module.f90#L28-L40)):

[`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L191-L194)

```fortran
    !! Field capacity in the biozone Eq. 4-6  !
      soil(j)%phys(bz_lyr)%fc = soil(j)%phys(bz_lyr)%fc + sep(isep)%fc1   &
        * (soil(j)%phys(bz_lyr)%ul - soil(j)%phys(bz_lyr)%fc) **          &
        sep(isep)%fc2 * rbiom(j) / (sep(isep)%bd * 10)
```

Immediately afterward, [`sep_biozone.f90#L196-L204`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L196-L204) recomputes `ul` using `por * thk` (omitting the wilting-point subtraction used in `soil_phys_init` and failure reactivation at [`#L141-L144`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L141-L144)), a suspected storage-reference defect recorded in [MODEL_ISSUES.md](../../../../../MODEL_ISSUES.md).

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Field-capacity coefficients $\Phi, \xi$ | `fc1`, `fc2` | Input ([fc_lin](../../../../introduction-1/structural-practices/septic.str/fc_lin.md), [fc_exp](../../../../introduction-1/structural-practices/septic.str/fc_exp.md)) |
| Biomass density $\rho_{\text{bm}}$ | `bd` | Input ([bm_dens](../../../../introduction-1/structural-practices/septic.str/bm_dens.md)) |
| Biozone thickness and depth | `thk`, `dp_bioz` | Input ([thk_bioz](../../../../introduction-1/structural-practices/septic.str/thk_bioz.md), [dp_bioz](../../../../introduction-1/structural-practices/septic.str/dp_bioz.md)) |
| Soil porosity, wilting point, and field capacity | `por`, `wp`, `fc` | Input ([bd](../../../../introduction-1/soils/soils.sol/bd.md), [clay](../../../../introduction-1/soils/soils.sol/clay.md), [awc](../../../../introduction-1/soils/soils.sol/awc.md)) |
| Failure duration and operation state | `t_fail`, `opt` | Input ([t_fail](../../../../introduction-1/structural-practices/septic.str/t_fail.md), [operation](../../../../introduction-1/structural-practices/septic.str/operation.md)) |

### Changes from SWAT 2009

* Equation (6) writes the historical daily biomass rate as a discrete daily increment.
* SWAT+ updates field capacity from the biomass increment carried into the active call (floored at $10^{-6}$ kg/ha when stored), clamps saturated storage to field capacity upon hydraulic failure, and switches the structural record to failing status.

### Related literature

* Neitsch et al. (2011), Section 6:4.1.3, Eq. (6), pp. 397–398, and Section 6:4.2.1, p. 404. Included in the [theory references](../../../references.md). [SWAT 2009 Theoretical Documentation, pp. 397–398](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=424) · [p. 404](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=431).
* Siegrist et al. (2005), Project No. WU-HT-00-27, Eq. 4-6, p. 4-5 (included in the [theory references](../../../references.md)).
* Jeong et al. (2011), *Transactions of the ASABE* 54(5):1693–1704, Eq. (4), p. 1695 ([PDF](https://ssl.tamu.edu/media/49883/jaehak-biozone-paper.pdf#page=3)).
* Weintraub et al. (2002), cited by Jeong et al. (2011) for the dynamic field-capacity relationship (included in the [theory references](../../../references.md)).
