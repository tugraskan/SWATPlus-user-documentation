# Field Capacity

The biozone holds water after gravity drainage. As live bacteria grow, the material they form can retain more water and raise the layer's field capacity. The daily adjustment uses the change in live biomass and the amount of pore space available above field capacity at the start of the day.

$$
\theta_{\text{f}}^{t} =
\theta_{\text{f}}^{t-1} +
\Phi \left(\theta_{\text{s}}^{t-1}-\theta_{\text{f}}^{t-1}\right)^{\xi}
\frac{\Delta B}{10 \rho_{\text{bm}}}
\qquad \text{(6)}
$$

where:

- $t$ denotes the current daily step and $t-1$ denotes the preceding step.
- $\theta_{\text{f}}^{t}$ and $\theta_{\text{f}}^{t-1}$ are field capacity at the end and start of the day, respectively (mm).
- $\theta_{\text{s}}^{t-1}$ is the saturated water storage depth at the start of the day (mm).
- $\Phi$ scales the field-capacity response. The manual lists it as dimensionless. With a dimensional water depth raised to $\xi$, the fitted coefficient carries units of mm to the power $-\xi$.
- $\xi$ is the dimensionless field-capacity exponent.
- $\Delta B$ is the net change in live biomass over one day (kg/ha).
- $\rho_{\text{bm}}$ is the bulk density of live biomass (kg/m³). The factor of 10 converts volume per hectare to equivalent depth in mm.

Dead biomass and other residues form plaque, which occupies pores and reduces saturated storage. Expressing plaque mass per hectare as an equivalent depth gives the storage relation from the soil moisture and percolation section.

$$
\theta_{\text{s}} = \theta_{\text{si}} - \frac{P}{10 \rho_{\text{bm}}}
\qquad \text{(8)}
$$

where $\theta_{\text{s}}$ is saturated water storage after plaque fills part of the pore space (mm), $\theta_{\text{si}}$ is saturated water storage with no plaque (mm), $P$ is plaque mass (kg/ha), and $\rho_{\text{bm}}$ is the biomass density used for plaque (kg/m³). The factor of 10 gives the conversion to mm.

When saturated storage reaches field capacity, the layer has no storage available for gravity drainage. The historical model treats this condition as hydraulic failure.

### Source Code Implementation

Normal soil initialization computes porosity `por` from soil bulk density. It initializes the storage limits `ul` and `fc` as depths above the wilting point. SWAT+ copies those layer properties to the HRU and splits layers to locate the biozone where required. [soil_phys_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_phys_init.f90#L76-L79) [soil_phys_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_phys_init.f90#L90-L102) [soil_phys_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_phys_init.f90#L143-L150) [soils_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L305-L317) [soils_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L320-L348) [layersplit.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/layersplit.f90#L33-L47)

For an active system the routine updates `fc` from the stored `rbiom` increment and current `ul - fc` gap, then recomputes `ul` from original porosity, configured biozone thickness, and stored plaque. Both biomass and plaque are updated later in the routine, so their new values feed a later call. The biomass increment starts at zero and subsequently has a floor of $10^{-6}$ kg/ha. Positive density is required for the two divisions. The reader stores the supplied density directly and these calculations apply no density fallback. [sep_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_read.f90#L42-L44) [septic_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_data_module.f90#L29-L37) [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L43-L51) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L217-L224) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L298-L306)

The following excerpt comes from [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L191-L204).

```fortran
    !! Field capacity in the biozone Eq. 4-6  ! 
      soil(j)%phys(bz_lyr)%fc = soil(j)%phys(bz_lyr)%fc + sep(isep)%fc1   &
        * (soil(j)%phys(bz_lyr)%ul - soil(j)%phys(bz_lyr)%fc) **          &
        sep(isep)%fc2 * rbiom(j) / (sep(isep)%bd * 10)

    !! Saturated water content in the biozone - Eq. 4-7    
    ! mm = mm - kg/ha / (kg/m^3 * 10)
      soil(j)%phys(bz_lyr)%ul = soil(j)%phys(bz_lyr)%por *                & 
                          sep(isep)%thk-plqm(j) /(sep(isep)%bd*10.)

    if(soil(j)%phys(bz_lyr)%ul.le.soil(j)%phys(bz_lyr)%fc) then
      soil(j)%phys(bz_lyr)%ul = soil(j)%phys(bz_lyr)%fc
      sep(isep)%opt  = 2
    endif
```

The active update uses `por * thk` as its zero-plaque baseline. Normal soil initialization and septic reactivation use a baseline that subtracts the wilting-point fraction. For the same porosity and thickness with zero plaque, omitting that subtraction increases the active baseline by the wilting-point depth while `fc` and water storage use a reference above wilting point. This inconsistent storage reference is a suspected bug in `43ce5456`. [soil_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_module.f90#L47-L52) [soil_phys_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_phys_init.f90#L143-L152) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L139-L144) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L191-L204)

| Input | How SWAT+ uses it |
| --- | --- |
| [Field-capacity coefficient](../../../../introduction-1/structural-practices/septic.str/fc_lin.md), [field-capacity exponent](../../../../introduction-1/structural-practices/septic.str/fc_exp.md) | Supply `fc1` and `fc2` for the empirical response to the biomass increment. |
| [Biomass density](../../../../introduction-1/structural-practices/septic.str/bm_dens.md) | Supplies `bd` in both the field-capacity and plaque-depth conversions. |
| [Biozone thickness](../../../../introduction-1/structural-practices/septic.str/thk_bioz.md), [biozone depth](../../../../introduction-1/structural-practices/septic.str/dp_bioz.md) | Define the biozone placement. The configured thickness also scales the zero-plaque storage baseline. |
| [Soil bulk density](../../../../introduction-1/soils/soils.sol/bd.md), [clay fraction](../../../../introduction-1/soils/soils.sol/clay.md), [available water capacity](../../../../introduction-1/soils/soils.sol/awc.md) | Supply inputs to the initial porosity, wilting point, and field capacity. |
| [Failure duration](../../../../introduction-1/structural-practices/septic.str/t_fail.md), [operation](../../../../introduction-1/structural-practices/septic.str/operation.md) | Supply the recovery threshold in days and the initial operating state. See the [failure and percolation behavior](clogging-effect-on-hydraulic-conductivity.md#source-code-implementation). |

#### Equation-to-code status

| Equation or behavior | Status | SWAT+ implementation |
| --- | --- | --- |
| Dynamic field capacity, Eq. (6) | Modified | Keeps the power-law form and uses the previously computed daily biomass increment, which is floored when written. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L191-L194) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L298-L306) |
| Saturated storage with plaque, Eq. (8) | Modified | Computes zero-plaque depth from porosity and configured thickness and divides the stored plaque mass by density and 10. The active zero-plaque baseline omits the wilting-point subtraction used at reactivation. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L139-L144) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L196-L199) |
| Hydraulic failure, section 6:4.2.1 | Direct | Switches to failing when `ul` is at or below `fc` and sets `ul` equal to `fc`. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L201-L204) |
| Minimum daily biomass increment | Code-only safeguard | Raising the increment to at least $10^{-6}$ kg/ha prevents a net daily biomass loss from reducing field capacity through Eq. (6). [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L191-L194) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L298-L306) |

### Changes from SWAT 2009

Equation (6) expresses the historical daily biomass change as an increment. Equation (8) shows the hectare-to-depth conversion explicitly. The pinned implementation uses biomass and plaque carried into the call. When the resulting saturated storage reaches or falls below field capacity, it clamps saturated storage and changes the operating state. [TR-406, pp. 397–398 and 404](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=424)

### Related literature

- **Tier A (Primary checked).** Neitsch et al. (2011), SWAT 2009 Eqs. (6) and (8) and section 6:4.2.1, is listed in the [theory references](../../../references.md). [TR-406, pp. 397–398](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=424), [p. 404](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=431)
- **Tier A (Primary checked).** Siegrist et al. (2005), Eqs. 4-6 and 4-7, gives the earlier field-capacity and plaque-displacement equations in volumetric form. The report is listed in the [theory references](../../../references.md). [Project WU-HT-00-27, p. 4-5](https://decentralizedwater.waterrf.org/documents/WU-HT-00-27/WUHT0027_Composite.pdf#page=87)
- **Tier A (Primary checked).** Jeong et al. (2011), Eq. (4), gives the field-capacity update for SWAT. This paper is missing from the [theory references](../../../references.md). [Transactions of the ASABE, p. 1695](https://ssl.tamu.edu/media/49883/jaehak-biozone-paper.pdf#page=3)
- **Tier C (Inherited).** Weintraub et al. (2002) is listed in the [theory references](../../../references.md). Jeong et al. (2011) attributes the dynamic field-capacity relationship to this work. [Transactions of the ASABE, p. 1695](https://ssl.tamu.edu/media/49883/jaehak-biozone-paper.pdf#page=3)
- **Tier E (Code-only safeguard).** The minimum biomass increment comes from the pinned source. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L300-L306)
