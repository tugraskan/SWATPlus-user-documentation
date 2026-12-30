# Phosphorus Removal

Soil below the septic biozone retains dissolved phosphorus through sorption. At low solution concentrations typical of septic biozones, a linear isotherm approximates equilibrium sorption (McCray et al., 2005):

$$
S = K_{D} C \qquad \text{(15)}
$$

where:

* $S$ is the mass of phosphorus sorbed per unit dry mass of soil (mg/kg),
* $K_{D}$ is the linear distribution coefficient (L/kg), and
* $C$ is the equilibrium dissolved phosphorus concentration in solution (mg/L).

McCray et al. (2005) recommend a median linear distribution coefficient of 15.1 L/kg (10th to 90th percentile range: 5–128 L/kg) and a median maximum sorption capacity of 237 mg/kg. Higher capacities (near 800 mg/kg) have been observed in septic-impacted sediments (Zanini et al., 1998).

While Eq. (15) implies zero leaching until sorption capacity is exhausted, small amounts of soluble phosphorus move into the subsoil before saturation. Following Bond et al. (2006), effluent soluble phosphorus is approximated as a linear function of soil phosphorus (Figure 6:4-2).

![Figure 6:4-2. Water-soluble P versus Mehlich-3 P for four soils from Bond et al. (2006): loamy sand (y = 0.14x - 0.90), silt loam (y = 0.09x + 1.30), sandy clay loam (y = 0.04x + 3.06), and muck (y = 0.02x for x < 115 or 0.20x for x > 115).](<../../../../.gitbook/assets/new3 (1).jpg>)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Linear sorption isotherm $S$ | (15) | Modified in [`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L270-L277); caps `pdistrb * solpconc` sharply at `psorpmax` and converts to kg P using a fixed `1.6` Mg/m³ solids density. |
| Langmuir isotherm | Not implemented | Uses a capped linear expression with no Langmuir denominator. |
| Linear soluble-P partitioning | Modified | [`sep_biozone.f90#L280-L289`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L280-L289) applies `solpslp * (lab + act) + solpintc`, caps `solp_end` at initial `lab`, and shifts the difference into `act`. |
| Effluent P loading | Modified | [`sep_biozone.f90#L117-L121`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L117-L121) and [`#L169-L186`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L169-L186) receive zero `qstemm` inflow (suspected defect). |
| Downward labile-P transfer | Modified | [`sep_biozone.f90#L290-L293`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L290-L293) moves `0.01 * solpconc * qout / bza * 1.e-3` kg/ha to `bz_lyr + 1` with no available-mass cap. |
| Dry-volume denominator guard | Not implemented | Lines 274 and 290 divide by `qi` without checking `qi > 0`. |

#### Sorption capacity, partitioning, and downward transfer

[`sep_read.f90#L42-L44`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_read.f90#L42-L44) and [`septic_parm_read.f90#L44-L50`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_parm_read.f90#L44-L50) populate the P parameters declared in [`septic_data_module.f90#L46-L49`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_data_module.f90#L46-L49). (For reference, the [`Osu_1hru` `septic.str`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/refdata/Osu_1hru/septic.str#L2-L4) fixture stores `128` L/kg, `850` mg/kg, slope `0.04`, and intercept `3.1`, with `operation = 0`.) Inside the active biozone step, [`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L270-L293) evaluates sorption capacity over the sub-biozone soil depth, repartitions biozone labile and active mineral P when below capacity, and transfers 1% of the percolating soluble P mass to the layer below:

[`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L270-L293)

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

Although sub-biozone depth sets `solpsorb`, the transfer between `lab` and `act` occurs inside `bz_lyr`. Suspected defects recorded in [MODEL_ISSUES.md](../../../../../MODEL_ISSUES.md) include zero `qstemm` inflow, unguarded `qi == 0` divisions (lines 274 and 290), an uncapped `percp` subtraction (lines 291–292), stale `bz_perc` reuse into `qout`, and `bz_lyr + 1` out-of-bounds risk if a deep biozone occupies layer `nly`.

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Phosphorus isotherm parameters $K_{D}$, $S_{\max}$ | `pdistrb` (L/kg), `psorpmax` (mg P/kg) | Input ([p_sorp](../../../../introduction-1/structural-practices/septic.str/p_sorp.md), [p_sorp_max](../../../../introduction-1/structural-practices/septic.str/p_sorp_max.md)) |
| Linear labile-P regression parameters | `solpslp`, `solpintc` (`solp_int`) | Input ([solp_slp](../../../../introduction-1/structural-practices/septic.str/solp_slp.md), [solp_init](../../../../introduction-1/structural-practices/septic.str/solp_init.md)) |
| Sorption soil thickness and porosity | `dp_bioz`, `soil%phys(nly)%d`, `por` | Input ([dp_bioz](../../../../introduction-1/structural-practices/septic.str/dp_bioz.md), [dp](../../../../introduction-1/soils/soils.sol/dp.md)) |
| Effluent mineral and organic P concentrations | `min_p`, `org_p` (`qin = 0` disables loads) | Input ([min_p](../../../../introduction-1/databases/septic.sep/min_p.md), [org_p](../../../../introduction-1/databases/septic.sep/org_p.md)) |

### Changes from SWAT 2009

* SWAT+ retains Eq. (15) capped sharply at a configurable maximum capacity, converting sorption potential to kg P using a fixed 1.6 Mg/m³ solids density.
* SWAT+ pairs that capacity check with a linear labile-to-active mineral P transfer inside the biozone layer and a fixed 0.01 multiplier for downward labile-P percolation to the next soil layer.

### Related literature

* Neitsch et al. (2011), Section 6:4.1.7, Eq. (15), and Figure 6:4-2, pp. 400–401. Included in the [theory references](../../../references.md). [SWAT 2009 Theoretical Documentation, pp. 400–401](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=427).
* McCray et al. (2005), Zanini et al. (1998), and Bond et al. (2006) provide the sorption percentiles, elevated capacity example, and soluble-P regression (included in the [theory references](../../../references.md)).
