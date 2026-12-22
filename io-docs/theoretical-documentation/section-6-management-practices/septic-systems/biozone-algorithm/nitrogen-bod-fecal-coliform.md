# Nitrogen, BOD, Fecal Coliform

Live bacteria in the biozone transform nitrogen and reduce biochemical oxygen demand (BOD). Nitrification converts ammonium nitrogen to nitrate nitrogen, and denitrification removes nitrate nitrogen from the soil pool. Fecal coliform die-off reduces the concentration of viable indicator bacteria.

The model represents these reactions with first-order kinetics. The fraction remaining declines exponentially during the time step.

$$
C_{k,\text{end}}=C_{k,i}\exp(-K_{k}\Delta t) \qquad \text{6:4.1.11}
$$

where:

- $C_{k,\text{end}}$ and $C_{k,i}$ are the amounts of constituent $k$ after and before the reaction, respectively (mg/L for BOD, CFU/100 mL for fecal coliform, or kg/ha for nitrogen).
- $K_{k}$ is the first-order rate for that reaction (day⁻¹).
- $\Delta t$ is the reaction interval (days).

$$
K_{k}=K_{1,k}\frac{A\,B}{\phi_{0}V_{\text{bz}}} \qquad \text{6:4.1.12}
$$

where:

- $K_{k}$ is the first-order rate for that reaction (day⁻¹).
- $K_{1,k}$ is the constituent-specific reaction coefficient (m³ per kg of live biomass per day when the rate is expressed per day).
- $A$ is the receiving area (ha).
- $B$ is live bacterial biomass per unit area (kg/ha).
- $\phi_{0}$ is the initial pore-space fraction (dimensionless).
- $V_{\text{bz}}$ is the bulk volume of the biozone ($\text{m}^3$).

The denominator is pore volume. Normalizing by that volume expresses reaction intensity per volume of pore space and allows coefficients calibrated at column scale to be used for a larger modeled area.

Water draining from the biozone carries ammonium into the soil below. The mass moved is a fraction of the ammonium that remains after nitrification.

$$
N_{\text{perc}} = 0.2\,\frac{V_{\text{perc}}}{V_{\text{mix}}}\,NH_4 \qquad \text{6:4.1.13}
$$

where:

- $N_{\text{perc}}$ is the ammonium nitrogen moved to the next layer (kg/ha).
- $V_{\text{perc}}$ is the daily percolation volume ($\text{m}^3$).
- $V_{\text{mix}}$ is the [mixing volume](../integration-of-biozone-algorithm/README.md) of the biozone ($\text{m}^3$).
- $NH_4$ is the ammonium nitrogen in the biozone after nitrification (kg/ha).

No more than half of the remaining ammonium moves in one day.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:4.1.11 First-order reaction | $C_{k,\text{end}}=C_{k,i}\exp(-K_{k}\Delta t)$ | **Direct**. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L241-L268) applies the same exponential to BOD and fecal concentration and to ammonium and nitrate masses. |
| 6:4.1.12 Biomass-normalized rate | $K_{k}=K_{1,k}\frac{A\,B}{\phi_{0}V_{\text{bz}}}$ | **Modified**. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L105-L108) and [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L238-L266) use HRU area, biozone volume, and layer porosity with the rate limits below. |
| 6:4.1.13 Ammonium percolation | $N_{\text{perc}} = 0.2\,\frac{V_{\text{perc}}}{V_{\text{mix}}}\,NH_4$ | **SWAT+ addition**. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L259-L263) uses a 0.2 multiplier and a 50% cap. |
| Effluent inputs and volumetric mixing | Not an equation | **Modified**. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L117-L121), [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L169-L189), and [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L233-L236) share the zero-inflow defect. Existing soil N pools can still react. |
| Nitrification transfer and denitrification loss | Not an equation | **Direct**. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L253-L268) credits nitrate from ammonium before nitrate removal. |
| Rate and temperature handling | Not an equation | **Code-only safeguard**. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L112-L115) fixes the biomass temperature multiplier at 1. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L241-L268) floors each rate and caps BOD. |
| Dry-volume protection | Not an equation | **Not implemented**. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L187-L189), [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L233-L236), and [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L259-L263) divide by water volumes without testing for zero. When a denominator is zero, the corresponding concentration or transfer is undefined. |

#### Reaction coefficients and effluent inputs

- Biozone volume and placement: `bz_vol = thk * bza * 10.`, `dp_bioz`. Input: [thk_bioz](../../../../introduction-1/structural-practices/septic.str/thk_bioz.md), [dp_bioz](../../../../introduction-1/structural-practices/septic.str/dp_bioz.md)
- Effluent nitrogen, BOD, and coliform concentrations: `sepdb` fields (`qin = 0` disables effluent loads). Input: [bod](../../../../introduction-1/databases/septic.sep/bod.md), [nh4_n](../../../../introduction-1/databases/septic.sep/nh4_n.md), [no3_n](../../../../introduction-1/databases/septic.sep/no3_n.md), [no2_n](../../../../introduction-1/databases/septic.sep/no2_n.md), [org_n](../../../../introduction-1/databases/septic.sep/org_n.md), [fcoli](../../../../introduction-1/databases/septic.sep/fcoli.md)

[septic_parm_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_parm_read.f90#L44-L50) reads `septic.sep` using the column order in [septic_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_data_module.f90#L5-L17). For example, the generic conventional and advanced rows in the [Osu_1hru database](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/refdata/Osu_1hru/septic.sep#L2-L4) give BOD of 170 and 22 mg/L, ammonium N of 42.4 and 18.9 mg/L, nitrate N of 0 and 9.6 mg/L, nitrite N of 0 mg/L in both rows, organic N of 10 and 3 mg/L, and fecal coliform of 10,000,000 and 543 CFU/100 mL. The fecal units follow the concentration used in the reaction routine. Separately, the [Osu_1hru system records](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/refdata/Osu_1hru/septic.str#L2-L4) give coefficients of 0.500, 1.300, 1.500, and 0.320, respectively, in the reaction order above. Both example records have operation set to zero.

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

The code computes live biomass divided by pore volume using HRU area and layer porosity. The same HRU area appears in the numerator and in the bulk volume calculated in [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L105-L108), so it cancels from that scaling. Each rate is floored at zero, and BOD alone is capped at 4 day⁻¹. The code uses a one-day step, so the fraction removed is `1 - exp(-rate)` and the fraction remaining is `exp(-rate)`. The temperature multiplier is fixed at 1 for the biomass terms, and the HRU call requires biozone soil above zero. See [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L112-L115) and [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L414-L419).

BOD starts from mass per hectare converted to concentration with the mixing volume. The remaining concentration is converted back to mass per hectare using current stored water depth. Fecal coliform stays in concentration units. The nitrogen calculations apply the exponential loss directly to masses per hectare. Nitrification debits ammonium and credits nitrate by the same amount. Ammonium movement to the next layer uses 0.2 times the outflow-to-mixing-volume ratio, capped at half the remaining ammonium. Denitrification then debits nitrate, including any nitrate produced by nitrification that day.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| First-order reaction coefficients $K_{1,k}$ | `bod_dc`, `fecal`, `nitr`, `denitr` | Input ([bod_decay](../../../../introduction-1/structural-practices/septic.str/bod_decay.md), [fecal_decay](../../../../introduction-1/structural-practices/septic.str/fecal_decay.md), [nit](../../../../introduction-1/structural-practices/septic.str/nit.md), [denit](../../../../introduction-1/structural-practices/septic.str/denit.md)) via [sep_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_read.f90#L35-L45), [septic_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_data_module.f90#L32-L45) |
| $C_{k,i}$, $C_{k,\text{end}}$ | `bodi`, `bode`; `fcoli(j)`; `soil1(j)%mn(bz_lyr)%nh4`, `%no3` | Amounts before and after each reaction |
| $\Delta t$ (days) | `1.`, implicit in the exponent | Daily step |
| $K_{k}$ ($\text{day}^{-1}$) | `bod_rt`, `fcoli_rt`, `ntr_rt`, `dentr_rt` | Site coefficient times `rtrate` |
| $A$ (ha), $B$ (kg/ha) | `bza`, `biom(j)` | HRU area and live biomass |
| $\phi_{0}$, $V_{\text{bz}}$ | `soil(j)%phys(bz_lyr)%por`, `bz_vol` | Porosity and biozone volume |
| $N_{\text{perc}}$, $NH_4$ (kg/ha) | `nperc`, `soil1(j)%mn(bz_lyr)%nh4` | Moved to layer `bz_lyr+1` |
| $V_{\text{perc}}$, $V_{\text{mix}}$ ($\text{m}^3$) | `qout`, `qi` | Computed at the start of `sep_biozone` |

### Changes from SWAT 2009

SWAT+ retains the SWAT 2009 exponential reaction. Its nitrogen update uses mass per hectare, and its BOD calculation passes through concentrations before returning to mass per hectare. It uses the HRU area in place of the drainfield area and adds the explicit transfer of ammonium to the next layer. The four coefficients are read from the site record. Effluent concentrations are read separately, but they add no load because the inflow stays at zero.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:4.1.6, Eqs. 13–14 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Siegrist, R.L. et al., 2005. Quantifying Site-Scale Processes and Watershed-Scale Cumulative Effects of Decentralized Wastewater Systems. Project No. WU-HT-00-27. Prepared for the National Decentralized Water Resources Capacity Development Project, Washington University, St. Louis, MO, by the Colorado School of Mines.
