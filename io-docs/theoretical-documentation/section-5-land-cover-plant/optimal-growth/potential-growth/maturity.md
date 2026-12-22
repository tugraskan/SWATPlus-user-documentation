# Maturity

Plant physiological maturity is defined by an accumulated heat unit fraction reaching $1.00$ ($fr_{\text{PHU}} \ge 1.00$). Once maturity is reached, potential biomass assimilation stops until the plant is harvested, grazed, killed, or enters dormancy.

In SWAT 2009 documentation, mature crops were described as ceasing all transpiration and nutrient uptake; in SWAT+ source execution, reaching $fr_{\text{PHU}} > 1.0$ halts daily biomass assimilation, annual leaf senescence, and nutrient uptake triggered during biomass growth, whereas root water uptake, root partitioning updates, leaf area updates (prior to senescence initiation), seed growth, and organ partitioning continue as long as the plant remains active and non-dormant.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Maturity | $fr_{\text{PHU}} = 1.00$ | **Modified in `pl_biomass_gro`**: growth and nutrient uptake stop once `phuacc` exceeds `1.`; water uptake and organ partitioning continue |

Inside [`pl_biomass_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_biomass_gro.f90#L39-L48), SWAT+ checks the physiological maturity gate `phuacc <= 1.` before calculating radiation-use efficiency, potential daily biomass, nitrogen and phosphorus uptake (`pl_nup`/`pl_pup`), and growth stresses:

```fortran
        if (pcom(j)%plcur(ipl)%phuacc <= 1.) then

          !! calculate optimal biomass
          !! adjust radiation-use efficiency for CO2
          if (bsn_prm%co2 > 350.) then
            beadj = 100. * co2y(time%yrs) / (co2y(time%yrs) +        &
                Exp(plcp(idp)%ruc1 - co2y(time%yrs) * plcp(idp)%ruc2))
          else
            beadj = pldb(idp)%bio_e
          end if
```

Because `pl_community` calls `pl_waterup` whenever `gro == "y"` and `pl_grow` calls `pl_root_gro`, `pl_leaf_gro`, `pl_leaf_senes`, `pl_seed_gro`, and `pl_partition` outside `pl_biomass_gro`, transpiration continues after `phuacc > 1.` whenever green leaf area index remains positive (`lai > 0`).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $fr_{\text{PHU}}$ | `pcom(j)%plcur(ipl)%phuacc` | Accumulated in `pl_nut_demand`; see [Heat Units](../../growth-cycle/heat-units/README.md) |

### Changes from SWAT 2009

SWAT+ checks `phuacc <= 1.` inside `pl_biomass_gro` (stopping daily biomass assimilation and `pl_nup`/`pl_pup` nutrient uptake), whereas `pl_waterup` in `pl_community` continues root water uptake until `lai` drops to zero or the crop is harvested/killed.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §5:2.1.4. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
