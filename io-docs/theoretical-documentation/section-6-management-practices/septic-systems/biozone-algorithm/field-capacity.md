# Field Capacity

The biozone holds water after gravity drainage. As live bacteria grow, the material they form can retain more water and raise the layer's field capacity. The daily adjustment uses the change in live biomass and the amount of pore space available above field capacity at the start of the day.

$$
\theta_{\text{f}}^{t} =
\theta_{\text{f}}^{t-1} +
\Phi \left(\theta_{\text{s}}^{t-1}-\theta_{\text{f}}^{t-1}\right)^{\xi}
\frac{\Delta B}{10 \rho_{\text{bm}}} \qquad \text{6:4.1.6}
$$

where:

- $\theta_{\text{f}}^{t}$ and $\theta_{\text{f}}^{t-1}$ are field capacity at the end and start of the day, respectively (mm).
- $\Phi$ is the fitted coefficient that scales the field-capacity response ($\text{mm}^{-\xi}$).
- $\theta_{\text{s}}^{t-1}$ is the saturated water storage depth at the start of the day (mm).
- $\xi$ is the dimensionless field-capacity exponent.
- $\Delta B$ is the net change in live biomass over one day (kg/ha).
- $\rho_{\text{bm}}$ is the bulk density of live biomass (kg/m³).

The factor of 10 converts volume per hectare to equivalent depth in mm.

Dead biomass and other residues form plaque, which occupies pores and reduces saturated storage. [Soil Moisture and Percolation](soil-moisture-and-percolation.md) gives the equation for saturated storage.

When saturated storage reaches field capacity, the layer has no storage available for gravity drainage. This condition is treated as [hydraulic failure](../integration-of-biozone-algorithm/simulating-active-and-failing-systems.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:4.1.6 Dynamic field capacity | $\theta_{\text{f}}^{t} = \theta_{\text{f}}^{t-1} + \Phi \left(\theta_{\text{s}}^{t-1}-\theta_{\text{f}}^{t-1}\right)^{\xi} \frac{\Delta B}{10 \rho_{\text{bm}}}$ | **Modified**. Keeps the power-law form and uses the previously computed daily biomass increment, which is floored when written. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L191-L194) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L298-L306) |
| Minimum daily biomass increment | Not an equation | **Code-only safeguard**. Raising the increment to at least $10^{-6}$ kg/ha prevents a net daily biomass loss from reducing field capacity. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L191-L194) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L298-L306) |

Normal soil initialization computes porosity `por` from soil bulk density. It initializes the storage limits `ul` and `fc` as depths above the wilting point. SWAT+ copies those layer properties to the HRU and splits layers to locate the biozone where required. [soil_phys_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_phys_init.f90#L76-L79) [soil_phys_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_phys_init.f90#L90-L102) [soil_phys_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_phys_init.f90#L143-L150) [soils_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L305-L317) [soils_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L320-L348) [layersplit.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/layersplit.f90#L33-L47)

For an active system the routine updates `fc` from the stored `rbiom` increment and current `ul - fc` gap, then recomputes `ul` from original porosity, configured biozone thickness, and stored plaque. Both biomass and plaque are updated later in the routine, so their new values feed a later call. The biomass increment starts at zero and subsequently has a floor of $10^{-6}$ kg/ha. Positive density is required for the two divisions. The reader stores the supplied density directly and these calculations apply no density fallback. [sep_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_read.f90#L42-L44) [septic_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_data_module.f90#L29-L37) [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L43-L51) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L217-L224) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L298-L306)

The field-capacity update comes from [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L191-L194) (for the saturated water content and the failure transition, see [Soil Moisture and Percolation](soil-moisture-and-percolation.md) and [Simulating Active and Failing Systems](../integration-of-biozone-algorithm/simulating-active-and-failing-systems.md)):

```fortran
    !! Field capacity in the biozone Eq. 4-6  !
      soil(j)%phys(bz_lyr)%fc = soil(j)%phys(bz_lyr)%fc + sep(isep)%fc1   &
        * (soil(j)%phys(bz_lyr)%ul - soil(j)%phys(bz_lyr)%fc) **          &
        sep(isep)%fc2 * rbiom(j) / (sep(isep)%bd * 10)
```

The active update uses `por * thk` as its zero-plaque baseline. Normal soil initialization and septic reactivation use a baseline that subtracts the wilting-point fraction. For the same porosity and thickness with zero plaque, omitting that subtraction increases the active baseline by the wilting-point depth while `fc` and water storage use a reference above wilting point. This inconsistent storage reference is a suspected bug in the current SWAT+ source. [soil_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_module.f90#L47-L52) [soil_phys_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_phys_init.f90#L143-L152) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L139-L144) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L191-L204)

Inputs and state used on this page:

- Biozone placement and thickness: `thk`, `dp_bioz`. Input: [thk_bioz](../../../../introduction-1/structural-practices/septic.str/thk_bioz.md), [dp_bioz](../../../../introduction-1/structural-practices/septic.str/dp_bioz.md)
- Soil porosity, wilting point, and field capacity: Soil layer `por`, `wp`, `fc`. Input: [bd](../../../../introduction-1/soils/soils.sol/bd.md), [clay](../../../../introduction-1/soils/soils.sol/clay.md), [awc](../../../../introduction-1/soils/soils.sol/awc.md)
- Failure duration and operation state: `t_fail` (days), `opt` (see [failure behavior](clogging-effect-on-hydraulic-conductivity.md#source-code-implementation)). Input: [t_fail](../../../../introduction-1/structural-practices/septic.str/t_fail.md), [operation](../../../../introduction-1/structural-practices/septic.str/operation.md)

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Field-capacity response parameters $\Phi$, $\xi$ | `sep(isep)%fc1`, `sep(isep)%fc2` | Input ([fc_lin](../../../../introduction-1/structural-practices/septic.str/fc_lin.md), [fc_exp](../../../../introduction-1/structural-practices/septic.str/fc_exp.md)) |
| Biomass density $\rho_{\text{bm}}$ ($\text{kg/m}^3$) | `bd` (used in `fc` and `ul` conversions) | Input ([bm_dens](../../../../introduction-1/structural-practices/septic.str/bm_dens.md)) |
| $\theta_{\text{f}}^{t}$, $\theta_{\text{f}}^{t-1}$ (mm) | `soil(j)%phys(bz_lyr)%fc` | Updated in place each day |
| $\theta_{\text{s}}^{t-1}$ (mm) | `soil(j)%phys(bz_lyr)%ul` | Value before the plaque update |
| $\Delta B$ (kg/ha) | `rbiom(j)` | Increment from the previous active call |

### Changes from SWAT 2009

The power-law form is unchanged from SWAT 2009. SWAT+ uses the biomass increment and plaque carried into the call. When the resulting saturated storage reaches or falls below field capacity, it clamps saturated storage and changes the operating state.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:4.1.4, Eq. 6 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Siegrist, R.L. et al., 2005. Quantifying Site-Scale Processes and Watershed-Scale Cumulative Effects of Decentralized Wastewater Systems. Project No. WU-HT-00-27. Prepared for the National Decentralized Water Resources Capacity Development Project, Washington University, St. Louis, MO, by the Colorado School of Mines.
- Jeong, J., C. Santhi, J.G. Arnold, R. Srinivasan, S. Pradhan, and K. Flynn. 2011. Development of algorithms for modeling onsite wastewater systems within SWAT. _Transactions of the ASABE_ 54(5):1693–1704. [PDF](https://ssl.tamu.edu/media/49883/jaehak-biozone-paper.pdf).
- Weintraub, L. et al., 2002. Modifications of WARMF to Assess the Efficacy of Onsite Wastewater Systems on Public Health, WEFTEC, Chicago, IL.
