# Pesticides

One of the primary purposes of tillage and harvesting practices in early farming systems was to remove as much plant residue from the field as possible so that pests had no food source to sustain them until the next growing season. As research linked erosion to lack of soil cover, farmers began to perform fewer tillage operations and altered harvesting methods to leave more residue. As mechanical methods of pest control were minimized or eliminated, chemical methods of pest control began to assume a key role in the management of unwanted organisms.

Pesticides are toxic by design, and there is a natural concern about the impact of their presence in the environment on human health and environmental quality. The fate and transport of a pesticide are governed by properties such as solubility in water, volatility and ease of degradation. The algorithms in SWAT+ used to model pesticide movement and fate are adapted from GLEAMS (Leonard et al., 1987).

Pesticide may be aerially applied to an HRU with some fraction intercepted by plant foliage and some fraction reaching the soil. Pesticide may also be incorporated into the soil through tillage. SWAT+ monitors pesticide amounts on the foliage of each plant growing in the HRU and in every soil layer. Figure 3:3-1 shows the potential pathways and processes simulated in SWAT+.

![](../../../.gitbook/assets/pest1.jpg)

Several pesticides can be simulated at once. Each is tracked as a separate mass (kg/ha) on the foliage of each plant and in each soil layer. A parent pesticide can also generate daughter pesticides (metabolites). A metabolite is itself one of the simulated pesticides, so it has its own foliar and soil mass, its own half-life and its own transport and wash-off behavior.

Each day the pesticide processes act in the following order within the land-phase calculations: [wash-off](wash-off.md) from foliage onto the soil surface, uptake by plants, [degradation](degradation.md) on foliage and in the soil layers, [leaching](leaching.md) through the soil profile, and transport with surface runoff and sediment (Section 4, [Pesticide Transport](../../section-4-erosion/pesticide-transport/README.md)). At the end of the day the layer masses are added to give the total pesticide mass in the soil profile.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Foliar and soil pesticide mass pools | — | Overview state. Each simulated pesticide (`k = 1, ..., cs_db%num_pests`) is stored per plant on foliage (`cs_pl(j)%pl_on(ipl)%pest(k)`) and inside plants (`cs_pl(j)%pl_in(ipl)%pest(k)`), and per soil layer (`cs_soil(j)%ly(ly)%pest(k)`). |
| Initial pesticide mass | — | Direct initialization. [`pesticide_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pesticide_init.f90#L58-L75) sets initial soil layer masses from initial soil concentrations, bulk density, and layer thickness (mg/kg converted to kg/ha), and splits initial foliar mass among plants by leaf area index. |
| Daily order of processes | — | Active dispatch. Calls wash-off (`pest_washp`), plant uptake (`pest_pl_up`), degradation (`pest_decay`), and leaching (`pest_lch`), followed by surface-runoff enrichment and sediment-bound transport (`pest_enrsb`, `pest_pesty`) on runoff days. |
| Total pesticide in the soil profile | — | Direct summation (with plant reporting overwrite). Soil total sums across layers, whereas the daily output fields `plant` and `in_plant` overwrite across plants so only the last plant is reported in multi-plant HRUs. |

This overview page owns no numbered equations. The number of simulated pesticides `cs_db%num_pests` is read from [`num\_pests`](../../../introduction-1/constituents/constituents.cs/num_pests.md), and each simulated pesticide is matched to a row in [`pesticide.pes`](../../../introduction-1/databases/pesticide.pes/README.md). Within each daily HRU step, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L511-L521) dispatches the land-phase pesticide calculations in order before conditional runoff enrichment and sediment loss ([`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L524-L527)):

[`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L511-L521)

```fortran
        !! compute pesticide washoff
        if (w%precip >= 2.54) call pest_washp

        !! compute pesticide uptake
        call pest_pl_up

        !! compute pesticide degradation
        call pest_decay

        !! compute pesticide movement in soil
        call pest_lch
```

At the end of the daily HRU step ([`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L624)), `pest_soil_tot` totals soil layer mass into `hpestb_d(j)%pest(k)%soil`:

[`pest_soil_tot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_soil_tot.f90#L24-L33)

```fortran
      do k = 1, cs_db%num_pests
        do ipl = 1, pcom(j)%npl
          hpestb_d(j)%pest(k)%plant = cs_pl(j)%pl_on(ipl)%pest(k)
          hpestb_d(j)%pest(k)%in_plant = cs_pl(j)%pl_in(ipl)%pest(k)
        end do
        hpestb_d(j)%pest(k)%soil = 0.
        do ly = 1, soil(j)%nly
          hpestb_d(j)%pest(k)%soil = hpestb_d(j)%pest(k)%soil + cs_soil(j)%ly(ly)%pest(k)
        end do
      end do
```

The plant loop assigns (`=`) rather than accumulates (`+`), so the printed output totals `hpestb_d(j)%pest(k)%plant` and `hpestb_d(j)%pest(k)%in_plant` equal the last plant's mass rather than the sum across plants in a multi-plant HRU; the underlying simulated pools in `cs_pl` are unaffected. Individual process equations are owned by [Wash-off](wash-off.md), [Degradation](degradation.md), [Leaching](leaching.md), and Section 4 ([Pesticide Transport](../../section-4-erosion/pesticide-transport/README.md)).

### Changes from SWAT 2009

* SWAT 2009 tracked foliar pesticide as a single HRU-wide pool. SWAT+ tracks foliar and internal plant pesticide pools separately for each plant in the HRU community.
* SWAT+ adds parent-to-daughter pesticide metabolite tracking, simulating daughter compounds as additional entries in the basin pesticide list.

### Related literature

* Leonard, R. A., and R. D. Wauchope. (1980). Chapter 5: The pesticide submodel. In W. G. Knisel (ed.), *CREAMS: A field-scale model for chemicals, runoff, and erosion from agricultural management systems* (Conservation Research Report No. 26, pp. 88–112). U.S. Department of Agriculture.
* Leonard, R. A., W. G. Knisel, and D. A. Still. (1987). GLEAMS: Groundwater loading effects of agricultural management systems. *Transactions of the ASAE*, 30, 1403–1418.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:3. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
