# Phosphorus Removal

Soil below the biozone can retain dissolved phosphorus by sorption. At low solution concentrations, a linear isotherm approximates how much phosphorus the soil can hold at equilibrium.

$$
S=K_{D}C \qquad \text{(15)}
$$

where $S$ is the mass of phosphorus sorbed per unit dry soil mass (mg/kg), $C$ is the equilibrium dissolved phosphorus concentration (mg/L), and $K_{D}$ is the linear distribution coefficient (L/kg).

A Langmuir isotherm represents a gradual approach to a finite sorption capacity as phosphorus concentration increases. The SWAT 2009 septic formulation uses the linear approximation and a separate capacity limit. It reports a median distribution coefficient of 15.1 L/kg, a 10th to 90th percentile range of 5–128 L/kg, and a median maximum capacity of 237 mg/kg. It also cites an estimate near 800 mg/kg as an example of higher capacity.

Some phosphorus can move with drainage before the soil reaches its sorption capacity. The SWAT 2009 formulation uses an empirical linear relationship between the phosphorus retained in the soluble pool and soil phosphorus. The relationship is motivated by measurements of water-soluble phosphorus and Mehlich-3 phosphorus across several soil types.

![Figure 6:4-2. Water-soluble phosphorus versus Mehlich-3 phosphorus for four soils in Bond et al. (2006).](<../../../../.gitbook/assets/new3 (1).jpg>)

### Source Code Implementation

#### Inputs used in phosphorus calculations

| Input | How SWAT+ uses it |
| --- | --- |
| [p_sorp](../../../../introduction-1/structural-practices/septic.str/p_sorp.md) and [p_sorp_max](../../../../introduction-1/structural-practices/septic.str/p_sorp_max.md) | Linear distribution coefficient `pdistrb` (L/kg) and maximum sorption `psorpmax` (mg P/kg soil). |
| [solp_slp](../../../../introduction-1/structural-practices/septic.str/solp_slp.md) and [solp_int](../../../../introduction-1/structural-practices/septic.str/solp_init.md) | Dimensionless slope and intercept in kg P/ha of the linear labile-P update. The intercept's input header is `solp_int`. |
| [dp_bioz](../../../../introduction-1/structural-practices/septic.str/dp_bioz.md) and [dp](../../../../introduction-1/soils/soils.sol/dp.md) | Biozone depth and bottom-of-profile depth set the thickness used for the sorption volume. Layer porosity supplies its solids fraction. |
| [min_p](../../../../introduction-1/databases/septic.sep/min_p.md) and [org_p](../../../../introduction-1/databases/septic.sep/org_p.md) | Effluent mineral P would enter the labile pool. Effluent organic P would be split equally between the two organic pools updated here. Both loads use the missing effluent inflow. |

[sep_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_read.f90#L35-L45) reads the sorption and partition coefficients into the system record in [septic_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_data_module.f90#L46-L49). Both pinned [Osu_1hru system records](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/refdata/Osu_1hru/septic.str#L2-L4) give 128 L/kg, 850 mg/kg, a slope of 0.04 and an intercept of 3.1 kg P/ha. The corresponding pinned [effluent database](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/refdata/Osu_1hru/septic.sep#L2-L4) gives 6.0 mg/L mineral P and 1.0 mg/L organic P for the conventional row, and 5.1 mg/L mineral P and 0.9 mg/L organic P for the advanced row. [septic_parm_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_parm_read.f90#L44-L50) reads those concentrations. The fixture values describe input records. Both system records have operation set to zero.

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

#### Equation-to-code status at 43ce5456

| Equation or behavior | Status | Implementation |
| --- | --- | --- |
| (15) Linear isotherm | Modified | [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L273-L277) caps the linear result and scales it to total soil capacity. |
| Langmuir isotherm | Not implemented | [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L273-L277) implements a capped straight line. |
| Linear relation for labile P | Modified | [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L279-L289) uses internal labile and active mineral mass per hectare and transfers between pools below the capacity threshold. |
| Available labile P cap during sorption | Code-only safeguard | [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L282-L288) prevents the fitted residual from exceeding the initial labile pool. |
| Effluent P loading | Modified | [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L117-L121) and [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L169-L186) share the zero-inflow defect. |
| Downward P transfer | Modified | [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L290-L293) applies a fixed 0.01 multiplier and credits the next layer's labile pool. |
| Dry-volume guard and downward transfer cap | Not implemented | [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L273-L277) and [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L290-L293) contain no zero-volume check or available-mass cap for these operations. |

### Changes from SWAT 2009

SWAT+ retains the linear approximation from the SWAT 2009 theory report (Tier A), with configurable sorption and capacity coefficients. The code uses a labile-pool regression and a separate downward transfer step. The manual's distribution and capacity statistics describe the literature. The system record supplies the coefficients used in the calculation. [SWAT 2009 theory, pp. 400–401](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=427)

### Related literature

- **Tier A — Neitsch et al. (2011).** The SWAT 2009 theory report gives equation (15) in section 6:4.1.7 and describes the empirical regression. Listed in the [theory references](../../../references.md). [Original report, pp. 400–401](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=427)
- **Tier C — McCray et al. (2005).** Inherited source of the distribution-coefficient percentiles and median finite capacity. Listed in the [theory references](../../../references.md).
- **Tier C — Zanini et al. (1998).** Inherited source for the higher sorption capacity example. Listed in the [theory references](../../../references.md).
- **Tier C — Bond et al. (2006).** Inherited source of Figure 6:4-2 and the relationship between water-soluble and Mehlich-3 phosphorus. Listed in the [theory references](../../../references.md).
- **Tier E — Source constants.** The fixed density conversion and 0.01 leaching multiplier appear in [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L273-L293).
