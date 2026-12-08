# Nitrogen, BOD, Fecal Coliform

Live bacteria in the biozone transform nitrogen and reduce biochemical oxygen demand (BOD). Nitrification converts ammonium nitrogen to nitrate nitrogen, and denitrification removes nitrate nitrogen from the soil pool. Fecal coliform die-off reduces the concentration of viable indicator bacteria.

The SWAT 2009 biozone model represents these reactions with first-order kinetics. The fraction remaining declines exponentially during the time step.

$$
C_{k,\text{end}}=C_{k,i}\exp(-K_{k}\Delta t) \qquad \text{(13)}
$$

where $C_{k,\text{end}}$ and $C_{k,i}$ are the concentrations of constituent $k$ after and before the reaction, respectively (mg/L for dissolved constituents or CFU/100 mL for fecal coliform), $K_{k}$ is the first-order rate for that reaction (day⁻¹), and $\Delta t$ is the reaction interval (days).

$$
K_{k}=K_{1,k}\frac{A_{d}B}{\phi_{0}V_{\text{bz}}} \qquad \text{(14)}
$$

where:

- $K_{k}$ is the first-order reaction rate (day⁻¹).
- $K_{1,k}$ is the constituent-specific reaction coefficient (m³ per kg of live biomass per day when the rate is expressed per day).
- $A_{d}$ is the drainfield area (ha).
- $B$ is live bacterial biomass per unit area (kg/ha).
- $\phi_{0}$ is the initial pore-space fraction (dimensionless).
- $V_{\text{bz}}$ is the bulk volume of the biozone (m³).

The denominator is pore volume. Normalizing by that volume expresses reaction intensity per volume of pore space and allows coefficients calibrated at column scale to be used for a larger modeled area.

### Source Code Implementation

#### Reaction coefficients and effluent inputs

| Input | How SWAT+ uses it |
| --- | --- |
| [bod_decay](../../../../introduction-1/structural-practices/septic.str/bod_decay.md), [fecal_decay](../../../../introduction-1/structural-practices/septic.str/fecal_decay.md), [nit](../../../../introduction-1/structural-practices/septic.str/nit.md), [denit](../../../../introduction-1/structural-practices/septic.str/denit.md) | Supply the BOD, fecal coliform, nitrification and denitrification coefficients, respectively. [sep_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_read.f90#L35-L45) reads the system record with the order in [septic_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_data_module.f90#L32-L45). |
| [thk_bioz](../../../../introduction-1/structural-practices/septic.str/thk_bioz.md) and [dp_bioz](../../../../introduction-1/structural-practices/septic.str/dp_bioz.md) | Thickness times HRU area determines bulk biozone volume. Depth and thickness locate the biozone layer. |
| [bod](../../../../introduction-1/databases/septic.sep/bod.md), [nh4_n](../../../../introduction-1/databases/septic.sep/nh4_n.md), [no3_n](../../../../introduction-1/databases/septic.sep/no3_n.md), [no2_n](../../../../introduction-1/databases/septic.sep/no2_n.md), [org_n](../../../../introduction-1/databases/septic.sep/org_n.md), and [fcoli](../../../../introduction-1/databases/septic.sep/fcoli.md) | Supply effluent concentrations. Nitrate and nitrite enter the nitrate pool together. Organic N is split equally between the two organic pools used here. Fecal coliform is mixed by volume. At this commit, the missing effluent volume prevents these inputs from supplying a load. |

[septic_parm_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_parm_read.f90#L44-L50) reads `septic.sep` using the column order in [septic_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_data_module.f90#L5-L17). For example, the generic conventional and advanced rows in the pinned [Osu_1hru database](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/refdata/Osu_1hru/septic.sep#L2-L4) give BOD of 170 and 22 mg/L, ammonium N of 42.4 and 18.9 mg/L, nitrate N of 0 and 9.6 mg/L, nitrite N of 0 mg/L in both rows, organic N of 10 and 3 mg/L, and fecal coliform of 10,000,000 and 543 CFU/100 mL. The fecal units follow the concentration used in the reaction routine. Separately, the pinned [Osu_1hru system records](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/refdata/Osu_1hru/septic.str#L2-L4) give coefficients of 0.500, 1.300, 1.500, and 0.320, respectively, in the reaction order above. Both example records have operation set to zero.

#### Daily loading and reactions

[sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L117-L125) calculates the mixing volume from layer storage, drainage recorded for the layer above, and septic inflow. The source search found no nonzero assignment to `qstemm`. The resulting `qin = 0` makes the effluent nitrogen and BOD additions zero and gives septic effluent zero weight in fecal mixing when the stored water depth is positive. This is the same suspected missing-inflow bug described in [Soil Moisture and Percolation](soil-moisture-and-percolation.md). See [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L169-L189) and [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L233-L236).

[sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L233-L268)

```fortran
    !! Add STE f.coli concentration by volumetric averaging
      xx = 10.* soil(j)%phys(bz_lyr)%st * bza / (qin                       &
           + 10.* soil(j)%phys(bz_lyr)%st * bza)
    fcoli(j) = fcoli(j) * xx + sepdb(sep(isep)%typ)%fcolis * (1.- xx)      ! J.Jeong 3/09/09
    
    !! nutrients reaction rate (Equation 4-13)
    rtrate =  biom(j) * bza / (bz_vol * soil(j)%phys(bz_lyr)%por)
              
    !! BOD (kg/ha) 4-14 ! 
    bod_rt = max(0.,sep(isep)%bod_dc * rtrate)      !bod
      if (bod_rt>4) bod_rt=4
    rbod = bodi * (1.- Exp(-bod_rt))
      bode = bodi - rbod                    !mg/l
    bio_bod(j) = bode * (soil(j)%phys(bz_lyr)%st * 10)/1000. !kg/ha

    !! Fecal coliform(cfu/100ml) Eq 4-14, J.Jeong 3/09/09
    fcoli_rt = max(0.,sep(isep)%fecal * rtrate)     !fecal coliform
    rfcoli = fcoli(j) * (1.- exp(-fcoli_rt))
    fcoli(j) = fcoli(j) - rfcoli

    !! change in nh3 & no3 in soil pools due to nitrification(kg/ha) Eq.4-13, 4-14  
    ntr_rt = max(0.,sep(isep)%nitr * rtrate)            !nitrification
    rnit = soil1(j)%mn(bz_lyr)%nh4 * (1. - Exp(-ntr_rt)) !! J.Jeong 4/03/09
    soil1(j)%mn(bz_lyr)%nh4 = soil1(j)%mn(bz_lyr)%nh4 - rnit    !J.Jeong 3/09/09
    soil1(j)%mn(bz_lyr)%no3 = soil1(j)%mn(bz_lyr)%no3 + rnit    !J.Jeong 3/09/09
    
    !ammonium percolation
    nperc = 0.2 * qout / qi * soil1(j)%mn(bz_lyr)%nh4
    nperc = min(nperc,0.5 * soil1(j)%mn(bz_lyr)%nh4)
    soil1(j)%mn(bz_lyr)%nh4 = soil1(j)%mn(bz_lyr)%nh4 - nperc
    soil1(j)%mn(bz_lyr+1)%nh4 = soil1(j)%mn(bz_lyr+1)%nh4 + nperc

    !! denitrification,(kg/ha) Eq 4-14  
    dentr_rt = max(0.,sep(isep)%denitr * rtrate)        !denitrification
      rdenit = soil1(j)%mn(bz_lyr)%no3 * (1. - Exp(-dentr_rt))  !J.Jeong 3/09/09
    soil1(j)%mn(bz_lyr)%no3 = soil1(j)%mn(bz_lyr)%no3 - rdenit      !J.Jeong 3/09/09
```

The code computes live biomass divided by pore volume using HRU area and layer porosity. The same HRU area appears in the numerator and in the bulk volume calculated in [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L105-L108), so it cancels from that scaling. Each rate is floored at zero, and BOD alone is capped at 4 day⁻¹. The code uses a one-day step, so the fraction removed is `1 - exp(-rate)` and the fraction remaining is `exp(-rate)`, as in (13). The temperature multiplier is fixed at 1 for the biomass terms, and the HRU call requires biozone soil above zero. See [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L112-L115) and [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L414-L419).

BOD starts from mass per hectare converted to concentration with the mixing volume. The remaining concentration is converted back to mass per hectare using current stored water depth. Fecal coliform stays in concentration units. The nitrogen calculations apply the exponential loss directly to masses per hectare. Nitrification debits ammonium and credits nitrate by the same amount. Ammonium movement to the next layer uses 0.2 times the outflow-to-mixing-volume ratio, capped at half the remaining ammonium. Denitrification then debits nitrate, including any nitrate produced by nitrification that day.

#### Equation-to-code status at 43ce5456

| Equation or behavior | Status | Implementation |
| --- | --- | --- |
| (13) First-order reaction | Direct | [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L241-L268) applies the same exponential to BOD and fecal concentration and to ammonium and nitrate masses. |
| (14) Biomass-normalized rate | Modified | [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L105-L108) and [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L238-L266) use HRU area, biozone volume, and layer porosity with the rate limits below. |
| Effluent inputs and volumetric mixing | Modified | [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L117-L121), [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L169-L189), and [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L233-L236) share the zero-inflow defect. Existing soil N pools can still react. |
| Nitrification transfer and denitrification loss | Direct | [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L253-L268) credits nitrate from ammonium before nitrate removal. |
| Ammonium movement | Code-only safeguard | [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L259-L263) uses a 0.2 multiplier and a 50% cap. |
| Rate and temperature handling | Code-only safeguard | [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L112-L115) fixes the biomass temperature multiplier at 1. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L241-L268) floors each rate and caps BOD. |
| Dry-volume protection | Not implemented | [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L187-L189), [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L233-L236), and [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L259-L263) divide by water volumes without testing for zero. When a denominator is zero, the corresponding concentration or transfer is undefined. |

### Changes from SWAT 2009

SWAT+ retains the SWAT 2009 exponential reaction (Tier A). Its nitrogen update uses mass per hectare, and its BOD calculation passes through concentrations before returning to mass per hectare. The four coefficients are read from the site record. Effluent concentrations are read separately, with their loading disabled by the missing inflow at this commit. [SWAT 2009 theory, pp. 399–400](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=426)

### Related literature

- **Tier A — Neitsch et al. (2011).** The SWAT 2009 theory report gives equations (13) and (14) in section 6:4.1.6. Listed in the [theory references](../../../references.md). [Original report, pp. 399–400](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=426)
- **Tier C — Siegrist et al. (2005).** The SWAT 2009 septic chapter credits this report as the basis for the biozone algorithm. Listed in the [theory references](../../../references.md).
- **Tier E — Source constants.** The BOD ceiling, nonnegative rates, and ammonium movement factors are implementation settings in [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L241-L268).
