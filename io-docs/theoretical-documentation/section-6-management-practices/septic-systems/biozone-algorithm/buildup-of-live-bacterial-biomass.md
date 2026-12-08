# Buildup of Live Bacterial Biomass

Microorganisms grow near the infiltrative surface of the soil absorption field by consuming organic material in septic tank effluent. Biochemical oxygen demand (BOD) represents this material in the biomass balance. The model estimates growth from the difference between the BOD carried into the biozone by effluent and the BOD carried out by percolation. Respiration, mortality, and sloughing reduce the live biomass pool.

For a daily step, the balance from SWAT 2009 section 6:4.1.1 can be written in mass per unit area by converting the flow and concentration terms to kilograms and dividing by the area.

$$
\Delta B =
\alpha \frac{\left(\sum Q_{\text{eff}} C_{\text{in}} - Q_{\text{perc}} C_{\text{out}}\right)\Delta t}{1000 A}
- R_{\text{resp}} - R_{\text{mort}} - R_{\text{slough}}
\qquad \text{(1)}
$$

where:

- $\Delta B$ is the net daily change in live biomass (kg/ha).
- $\alpha$ is the yield of live biomass per unit mass of BOD (kg/kg).
- $Q_{\text{eff}}$ is the effluent inflow rate for each contributing system (m³/day), summed across systems after multiplication by their inflow concentration.
- $C_{\text{in}}$ is the effluent BOD concentration (mg/L).
- $Q_{\text{perc}}$ is the percolation outflow rate (m³/day).
- $C_{\text{out}}$ is the biozone BOD concentration carried by percolation (mg/L).
- $\Delta t$ is the daily time step (1 day), $A$ is the area used to express the load per hectare (ha), and the divisor 1000 converts the volume–concentration product from grams to kilograms.
- $R_{\text{resp}}$, $R_{\text{mort}}$, and $R_{\text{slough}}$ are the daily biomass losses to respiration, mortality, and sloughing, respectively (each in kg/ha).

Respiration and mortality scale with the live biomass present when the daily balance is evaluated.

$$
R_{\text{resp}} = \gamma B \qquad \text{(2)}
$$

where $R_{\text{resp}}$ is the daily respiration loss (kg/ha), $\gamma$ is the respiration coefficient (dimensionless for the daily step), and $B$ is live biomass before the daily update (kg/ha).

$$
R_{\text{mort}} = \phi B \qquad \text{(3)}
$$

where $R_{\text{mort}}$ is the daily mortality loss (kg/ha), $\phi$ is the mortality coefficient (dimensionless for the daily step), and $B$ is live biomass before the daily update (kg/ha).

Flow through the pores can detach and export biomass. SWAT 2009 represents that loss with an empirical power law.

$$
R_{\text{slough}} = \eta v_{\text{p}}^{\delta} \qquad \text{(4)}
$$

where $R_{\text{slough}}$ is the daily sloughing loss (kg/ha), $\eta$ is the fitted coefficient in kg/ha per (mm/day) raised to $\delta$, $v_{\text{p}}$ is the biozone pore velocity (mm/day), and $\delta$ is the dimensionless exponent.

![Figure 6:4-1. Vertical configuration of the effluent distribution chamber and soil absorption system](../../../../.gitbook/assets/new.jpg)

### Source Code Implementation

[sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L104-L123) converts inflow and percolation depths to daily volumes using HRU area. The active branch adds the incoming BOD load to the stored BOD pool and divides by the initial water volume to obtain a mixed concentration. It applies first-order decay to obtain `bode`, the concentration used in the percolation loss term. The source assigns `ctmp = 1.`, so the biomass yield, respiration, and mortality have no continuous temperature response. The HRU still gates the daily call at temperatures above 0 °C. In the soil temperature calculation, a layer at or below the biozone with temperature below 10 °C is adjusted toward 10 °C by retaining one tenth of the deficit, when operation is nonzero and the start year has been reached. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L114-L115) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L169-L170) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L187-L189) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L238-L246) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L416-L419) [stmp_solt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stmp_solt.f90#L131-L138)

The loss terms come from [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L207-L214).

```fortran
    !! Respiration rate(kg/ha)  Eq. 4-2   
    rrsp = ctmp * sep(isep)%rsp * biom(j) 

    !! Mortality rate(kg/ha) Eq. 4-3      
    rmort = ctmp * sep(isep)%mrt * biom(j) 

    !! Slough-off rate(kg/ha)      
    rslg = sep(isep)%slg1 * bz_perc(j) ** sep(isep)%slg2 * biom(j) 
```

The daily biomass balance and state update are in [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L298-L306).

```fortran
    !! daily change in live bacteria biomass(kg/ha) Eq. 4-1 
    ! kg/ha = m^3 * mg/L/(1000.*ha)6
      rbiom(j) = ctmp*sep(isep)%bod_conv*(qin*                          &                          
           sepdb(sep(isep)%typ)%bodconcs -                              &                                
           qout * bode) / (1000. * bza) - (rrsp + rmort + rslg)         
      rbiom(j) = max(1.e-06,rbiom(j))

    !! total live biomass in biozone(kg/ha)    
    biom(j) = biom(j) + rbiom(j)
```

| Input | How SWAT+ uses it |
| --- | --- |
| [Effluent BOD](../../../../introduction-1/databases/septic.sep/bod.md), [septic type](../../../../introduction-1/structural-practices/septic.str/typ.md) | The type selects the database BOD concentration used for the incoming mass. The inflow volume is zero on the pinned input path. |
| [BOD-to-biomass yield](../../../../introduction-1/structural-practices/septic.str/bod_conv.md), [BOD decay coefficient](../../../../introduction-1/structural-practices/septic.str/bod_decay.md) | Supply the biomass conversion factor and the coefficient that determines the concentration carried by percolation. |
| [Respiration](../../../../introduction-1/structural-practices/septic.str/resp.md), [mortality](../../../../introduction-1/structural-practices/septic.str/mort.md) | Multiply the current live biomass to give the two daily losses. |
| [Sloughing coefficient](../../../../introduction-1/structural-practices/septic.str/slough1.md), [sloughing exponent](../../../../introduction-1/structural-practices/septic.str/slough2.md) | Scale the power of biozone percolation depth, which is then multiplied by live biomass. |

#### Equation-to-code status

| Equation or behavior | Status | SWAT+ implementation |
| --- | --- | --- |
| Net live biomass balance, SWAT 2009 Eq. (1) | Modified | Uses a single HRU-level inflow and effluent concentration, post-decay BOD for the export concentration, and the HRU area for normalization. The inflow term is inactive in this revision because `qstemm` only receives zero assignments, a suspected bug. [allocate_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L51-L51) [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L48-L48) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L118-L123) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L298-L306) |
| Respiration and mortality, Eqs. (2) and (3) | Direct | The corresponding daily coefficients multiply live biomass. The additional temperature multiplier in the code is fixed at one. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L114-L115) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L207-L211) |
| Sloughing, Eq. (4) | Modified | Uses biozone percolation depth per day in place of pore velocity and also multiplies by live biomass. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L98-L102) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L213-L214) |
| Jeong et al. (2011) temperature multiplier, their Eq. (2) | Not implemented | The temperature-dependent expression is commented out. The soil-temperature gate and soil-temperature adjustment operate separately. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L112-L115) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L416-L419) [stmp_solt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stmp_solt.f90#L131-L138) |
| Daily biomass increment floor | Code-only safeguard | The floor of $10^{-6}$ kg/ha applies to the increment. It forces a gain on every active balance update, even when the unfloored balance predicts zero growth or net loss. The failing branch can reset the biomass state. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L152-L156) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L298-L306) |

### Changes from SWAT 2009

Equation (1) above retains the original number and expresses the historical balance on a daily, per-hectare basis with the unit conversion explicit. SWAT+ adds the increment floor and uses percolation depth and current biomass in the sloughing term. The temperature-dependent growth and loss adjustment described by Jeong et al. is also inactive in this revision. [SWAT 2009, pp. 395–397](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=422), [Jeong et al. (2011), pp. 1694–1695](https://ssl.tamu.edu/media/49883/jaehak-biozone-paper.pdf#page=3)

### Related literature

- **Tier A (Primary checked).** Neitsch et al. (2011), SWAT 2009 theory, chapter 6:4, Eqs. (1)–(4). It is listed in the [theory references](../../../references.md). [TR-406, pp. 395–397](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=422)
- **Tier A (Primary checked).** Jeong et al. (2011), *Development of Algorithms for Modeling Onsite Wastewater Systems within SWAT*, Eqs. (1)–(2), documents the original SWAT adaptation with a temperature multiplier on growth, respiration, and mortality. This paper is missing from the [theory references](../../../references.md). [Transactions of the ASABE 54(5), 1693–1704](https://ssl.tamu.edu/media/49883/jaehak-biozone-paper.pdf#page=3)
- **Tier C (Inherited).** Siegrist et al. (2005), project WU-HT-00-27, is the underlying model cited in the SWAT 2009 manual and is listed in the [theory references](../../../references.md).
- **Tier E (Code-only safeguard).** The minimum daily biomass increment comes from the pinned source. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L303-L306)
