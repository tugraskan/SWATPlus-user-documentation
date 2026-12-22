# Phosphorus Removal

Soil below the biozone can retain dissolved phosphorus by sorption. At low solution concentrations, a linear isotherm approximates how much phosphorus the soil can hold at equilibrium. The sorbed amount cannot exceed a maximum capacity.

$$
S=\min(K_{D}\,C,\,S_{\text{max}}) \qquad \text{6:4.1.14}
$$

where:

- $S$ is the mass of phosphorus sorbed per unit dry soil mass (mg/kg).
- $K_{D}$ is the linear distribution coefficient (L/kg).
- $C$ is the dissolved phosphorus concentration (mg/L).
- $S_{\text{max}}$ is the maximum sorption capacity (mg/kg).

A Langmuir isotherm would represent a gradual approach to a finite capacity. SWAT+ uses the linear form with a sharp limit instead. SWAT 2009 reports a median distribution coefficient of 15.1 L/kg, a 10th to 90th percentile range of 5–128 L/kg, and a median maximum capacity of 237 mg/kg. It also cites an estimate near 800 mg/kg as an example of higher capacity.

The soil between the biozone and the bottom of the profile determines the total mass that can be sorbed.

$$
M_{\text{sorb}} = 1.6\times10^{-3}\,S\,V_{\text{soil}}\,(1-\phi) \qquad \text{6:4.1.15}
$$

where:

- $M_{\text{sorb}}$ is the phosphorus sorption capacity (kg).
- $S$ is the mass of phosphorus sorbed per unit dry soil mass (mg/kg).
- $V_{\text{soil}}$ is the volume of soil between the top of the biozone and the bottom of the profile ($\text{m}^3$).
- $\phi$ is the porosity (dimensionless).

The constant represents a fixed density of 1.6 metric tons per cubic meter.

Some phosphorus can move with drainage before the soil reaches its sorption capacity. While the soluble phosphorus in the biozone is below the sorption capacity, an empirical linear relationship determines how much stays soluble. This relationship is motivated by measurements of water-soluble phosphorus and Mehlich-3 phosphorus across several soil types.

$$
P_{\text{sol}} = a\,(P_{\text{sol},0}+P_{\text{act}}) + b \qquad \text{6:4.1.16}
$$

where:

- $P_{\text{sol}}$ is the soluble phosphorus after sorption (kg/ha).
- $a$ is the slope of the linear relationship (dimensionless).
- $P_{\text{sol},0}$ is the soluble phosphorus before sorption (kg/ha).
- $P_{\text{act}}$ is the active mineral phosphorus in the biozone (kg/ha).
- $b$ is the intercept (kg/ha).

The result cannot exceed the soluble phosphorus present before sorption. The difference moves to the active mineral pool.

![Figure 6:4-2. Water-soluble phosphorus versus Mehlich-3 phosphorus for four soils in Bond et al. (2006).](<../../../../.gitbook/assets/new3 (1).jpg>)

Percolating water then carries part of the soluble phosphorus into the layer below.

$$
P_{\text{perc}} = 0.01\,\frac{C\,V_{\text{perc}}}{1000\,A} \qquad \text{6:4.1.17}
$$

where:

- $P_{\text{perc}}$ is the soluble phosphorus moved to the next layer (kg/ha).
- $C$ is the dissolved phosphorus concentration (mg/L).
- $V_{\text{perc}}$ is the daily percolation volume ($\text{m}^3$).
- $A$ is the receiving area (ha).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:4.1.14 Linear sorption with a capacity limit | $S=\min(K_{D}\,C,\,S_{\text{max}})$ | **Modified**. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L273-L277) caps the SWAT 2009 linear result and scales it to total soil capacity. |
| 6:4.1.15 Sorption capacity of the soil | $M_{\text{sorb}} = 1.6\times10^{-3}\,S\,V_{\text{soil}}\,(1-\phi)$ | **Direct**. Uses the depth of the last soil layer and a fixed density. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L270-L277) |
| 6:4.1.16 Soluble phosphorus after sorption | $P_{\text{sol}} = a\,(P_{\text{sol},0}+P_{\text{act}}) + b$ | **Modified**. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L279-L289) uses internal labile and active mineral mass per hectare and transfers between pools below the capacity threshold. |
| 6:4.1.17 Phosphorus percolation | $P_{\text{perc}} = 0.01\,\frac{C\,V_{\text{perc}}}{1000\,A}$ | **Modified**. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L290-L293) applies a fixed 0.01 multiplier and credits the next layer's labile pool. |
| Langmuir isotherm | Not an equation | **Not implemented**. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L273-L277) implements a capped straight line. |
| Available labile P cap during sorption | Not an equation | **Code-only safeguard**. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L282-L288) prevents the fitted residual from exceeding the initial labile pool. |
| Effluent P loading | Not an equation | **Modified**. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L117-L121) and [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L169-L186) share the zero-inflow defect. |
| Dry-volume guard and downward transfer cap | Not an equation | **Not implemented**. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L273-L277) and [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L290-L293) contain no zero-volume check or available-mass cap for these operations. |

#### Inputs used in phosphorus calculations

- Sorption soil thickness and solids fraction: `dp_bioz`, `soil%phys(nly)%d`, `por`. Input: [dp_bioz](../../../../introduction-1/structural-practices/septic.str/dp_bioz.md), [dp](../../../../introduction-1/soils/soils.sol/dp.md)
- Effluent mineral and organic P concentrations: `min_p`, `org_p` (`qin = 0` disables effluent loads). Input: [min_p](../../../../introduction-1/databases/septic.sep/min_p.md), [org_p](../../../../introduction-1/databases/septic.sep/org_p.md)

[sep_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_read.f90#L35-L45) reads the sorption and partition coefficients into the system record in [septic_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_data_module.f90#L46-L49). Both [Osu_1hru system records](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/refdata/Osu_1hru/septic.str#L2-L4) give 128 L/kg, 850 mg/kg, a slope of 0.04 and an intercept of 3.1 kg P/ha. The corresponding [effluent database](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/refdata/Osu_1hru/septic.sep#L2-L4) gives 6.0 mg/L mineral P and 1.0 mg/L organic P for the conventional row, and 5.1 mg/L mineral P and 0.9 mg/L organic P for the advanced row. [septic_parm_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_parm_read.f90#L44-L50) reads those concentrations. The fixture values describe input records. Both system records have operation set to zero.

#### Sorption and transfer to the next layer

[sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L117-L125) calculates the mixing volume and septic inflow. The source search found that `qstemm` stays at zero, so the effluent P additions in [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L169-L186) are zero. This is the same suspected missing-inflow defect described in [Soil Moisture and Percolation](soil-moisture-and-percolation.md). The active branch can still repartition existing soil phosphorus or transfer it to the next layer.

[sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L270-L293)

```fortran
    !soil volume for sorption: soil thickness below biozone
      svolp = (soil(j)%phys(nly)%d - sep(isep)%z) * bza * 10. !m3,

   !max adsorption amnt: linear isotherm, McCray 2005
      solpconc = soil1(j)%mp(bz_lyr)%lab * bza / qi * 1000. !mg/l
    solpsorb = min(sep(isep)%pdistrb * solpconc,sep(isep)%psorpmax) !mgP/kgSoil
    solpsorb = 1.6 * 1.e-3 * solpsorb * svolp *                    &
            (1-soil(j)%phys(bz_lyr)%por) !kgP sorption potential

  !check if max. P sorption is reached
      if(soil1(j)%mp(bz_lyr)%lab * bza<solpsorb) then
       totalp = soil1(j)%mp(bz_lyr)%lab + soil1(j)%mp(bz_lyr)%act
       solp_end = sep(isep)%solpslp * totalp  + sep(isep)%solpintc
        if (solp_end > soil1(j)%mp(bz_lyr)%lab) then
         solp_end = soil1(j)%mp(bz_lyr)%lab
        endif
      soil1(j)%mp(bz_lyr)%act = soil1(j)%mp(bz_lyr)%act +          &
           soil1(j)%mp(bz_lyr)%lab - solp_end
      soil1(j)%mp(bz_lyr)%lab = solp_end
      endif
      solpconc = soil1(j)%mp(bz_lyr)%lab * bza / qi * 1000. !mg/l
    percp = 0.01*solpconc * qout / bza * 1.e-3
    soil1(j)%mp(bz_lyr)%lab = soil1(j)%mp(bz_lyr)%lab - percp !kg/ha
      soil1(j)%mp(bz_lyr+1)%lab = soil1(j)%mp(bz_lyr+1)%lab + percp !kg/ha
```

The code converts labile P in kg/ha to mg/L using HRU area and mixing volume. It computes linear sorption as `min(pdistrb * solpconc, psorpmax)` in mg/kg. The capacity has a sharp cap and contains no Langmuir denominator. The code then multiplies by sub-biozone bulk volume, the solids fraction from biozone porosity, and `1.6 * 1.e-3` to get total capacity in kg P. The conversion corresponds to a fixed 1.6 Mg/m³ density applied to the solids volume.

If the HRU-wide labile mass is strictly below that capacity, the code applies the slope and intercept to the sum of labile and active mineral P in the biozone. It caps the result at the original labile pool and moves the difference into the active mineral pool in the same layer. At or above capacity, this repartitioning step is skipped. The below-biozone volume sets the capacity test. The transfer between labile and active pools takes place in the biozone itself.

After the test, the code recalculates concentration and transfers one percent of the concentration-times-outflow mass, converted to kg/ha, from the biozone labile pool to the layer below. This is soil-to-soil transfer. Both concentration calculations divide by the mixing volume without a zero-volume guard, and the final transfer has no explicit cap at the available labile P. If the outflow-to-mixing-volume ratio exceeds 100, the implied transfer exceeds the remaining labile pool. The recorded outflow can retain a previous value when the biozone percolation write is skipped, as described in [Soil Moisture and Percolation](soil-moisture-and-percolation.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Phosphorus isotherm parameters $K_{D}$, $S_{\text{max}}$ | `pdistrb` (L/kg), `psorpmax` (mg P/kg) | Input ([p_sorp](../../../../introduction-1/structural-practices/septic.str/p_sorp.md), [p_sorp_max](../../../../introduction-1/structural-practices/septic.str/p_sorp_max.md)) |
| Linear labile-P partition parameters $a$, $b$ | `solpslp` (dimensionless), `solpintc` (`solp_int`, kg P/ha) | Input ([solp_slp](../../../../introduction-1/structural-practices/septic.str/solp_slp.md), [solp_int](../../../../introduction-1/structural-practices/septic.str/solp_init.md)) |
| $S$ (mg/kg), $M_{\text{sorb}}$ (kg) | `solpsorb` | First the sorbed concentration, then the total capacity |
| $C$ (mg/L) | `solpconc` | Recomputed after sorption for the percolation step |
| $V_{\text{soil}}$ ($\text{m}^3$), $\phi$ | `svolp`, `soil(j)%phys(bz_lyr)%por` | Porosity of the biozone layer |
| $P_{\text{sol},0}$, $P_{\text{sol}}$ (kg/ha) | `soil1(j)%mp(bz_lyr)%lab`, `solp_end` | Labile phosphorus pool |
| $P_{\text{act}}$ (kg/ha) | `soil1(j)%mp(bz_lyr)%act` | Active mineral phosphorus pool |
| $P_{\text{perc}}$ (kg/ha) | `percp` | Added to layer `bz_lyr+1` |
| $V_{\text{perc}}$ ($\text{m}^3$), $A$ (ha) | `qout`, `bza` | HRU area |

### Changes from SWAT 2009

SWAT+ retains the linear approximation from the SWAT 2009 theory report, with configurable sorption and capacity coefficients. The code uses a labile-pool regression and a separate downward transfer step. The manual's distribution and capacity statistics describe the literature. The system record supplies the coefficients used in the calculation.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:4.1.7, Eq. 15 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Siegrist, R.L. et al., 2005. Quantifying Site-Scale Processes and Watershed-Scale Cumulative Effects of Decentralized Wastewater Systems. Project No. WU-HT-00-27. Prepared for the National Decentralized Water Resources Capacity Development Project, Washington University, St. Louis, MO, by the Colorado School of Mines.
- McCray, J.E., Kirkland, S.L., Siegrist, R.L., Thyne, G.D., 2005. Model Parameters for Simulating Fate and Transport of On-Site Wastewater Nutrients. Ground Water, 43(4): 628-639.
- Zanini, L., Robertson, W. D., Ptacek, C. J., Schiff, S. L., and Mayer, T. (1998). "Phosphorus characterization in sediments impacted by septic effluent at four sites in central Canada." _Journal of Contaminant Hydrology_, 33(3-4), 405-429.
- Bond, C., Maguire, R., and Havlin, J. (2006). "Change in soluble phosphorus in soils following fertilization is dependent on initial Mehlich-3 phosphorus." _J. Environ. Qual._, 35(5), 1818.
