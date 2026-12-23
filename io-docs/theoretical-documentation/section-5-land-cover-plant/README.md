# Section 5: Land Cover/Plant

The plant growth component of SWAT+ is derived from the EPIC crop growth model. Phenological development is driven by accumulated heat units or temperature/moisture triggers, potential daily biomass accumulation follows Monteith's radiation-use efficiency approach, and daily growth can be constrained by temperature, water, aeration, nitrogen, phosphorus, or optional salinity stress. Unlike simplified single-crop formulations, SWAT+ simulates a multi-species plant community within each HRU with dedicated leaf, stem, seed/fruit, and root mass pools, while omitting detailed root-architecture mechanics and micronutrient toxicity responses.

Section 5 is organized into three chapters:

- [Chapter 5:1: Growth Cycle](growth-cycle/README.md) — heat units, heat-unit scheduling of operations, dormancy, and plant types.
- [Chapter 5:2: Optimal Growth](optimal-growth/README.md) — radiation interception, potential biomass, root/leaf/seed growth, soil water uptake, nutrient uptake, nitrogen fixation, and crop yield.
- [Chapter 5:3: Actual Growth](actual-growth/README.md) — daily environmental growth stresses, growth scaling, and harvested grain/tuber/residue adjustments.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Daily plant call for each HRU | None on this page | `hru_control` calls `pl_grow`, which loops over every plant `ipl` in the community; see [Chapter 5:1](growth-cycle/README.md). |
| Community stress averages | None on this page | Calculated in `hru_control` from the stress factors of the growing plants, for output; shown below. |
| Potential growth and uptake | See [Chapter 5:2](optimal-growth/README.md) | `pl_community`, `pl_waterup`, `pl_nup`, `pl_pup`, and `pl_nfix`. |
| Growth stresses and harvest | See [Chapter 5:3](actual-growth/README.md) | `pl_tstr`, `nuts`, `pl_biomass_gro`, `pl_seed_gro`, and the `mgt_harv*` routines. |

[`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L445-L478) calls `pl_grow`, resets the annual yield and harvest count of each plant on the last simulated day of the year, and then averages the stress indicators. Each indicator is one minus the plant's stress factor, so zero means no stress. Only plants that are growing, not dormant, and not past maturity (`phuacc <= 1.`) are included:

```fortran
        !! compute plant biomass, leaf, root and seed growth
        call pl_grow

        !! reset harvested biomass and number of harvests for yearly yield output
        if (time%end_yr == 1) then
          do ipl = 1, pcom(j)%npl
            pl_mass(j)%yield_yr(ipl) = plt_mass_z
            pcom(j)%plcur(ipl)%harv_num_yr = 0
          end do
        end if

        !! compute total parms for all plants in the community
        strsw_av = 0.; strsa_av = 0.; strsn_av = 0.; strsp_av = 0.; strstmp_av = 0.
        strss_av = 0.
        npl_gro = 0
        do ipl = 1, pcom(j)%npl
          if (pcom(j)%plcur(ipl)%gro == 'y' .and. pcom(j)%plcur(ipl)%idorm == 'n'       &
                                            .and. pcom(j)%plcur(ipl)%phuacc <= 1.) then
            npl_gro = npl_gro + 1
            strsw_av = strsw_av + (1. - pcom(j)%plstr(ipl)%strsw)
            strsa_av = strsa_av + (1. - pcom(j)%plstr(ipl)%strsa)
            strsn_av = strsn_av + (1. - pcom(j)%plstr(ipl)%strsn)
            strsp_av = strsp_av + (1. - pcom(j)%plstr(ipl)%strsp)
            strss_av = strss_av + (1. - pcom(j)%plstr(ipl)%strss)
            strstmp_av = strstmp_av + (1. - pcom(j)%plstr(ipl)%strst)
          end if
        end do
        if (npl_gro > 0) then
          strsw_av = strsw_av / npl_gro
          strsa_av = strsa_av / npl_gro
          strsn_av = strsn_av / npl_gro
          strsp_av = strsp_av / npl_gro
          strstmp_av = strstmp_av / npl_gro
        end if
```

The salinity indicator `strss_av` is summed with the others at [line 468](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L468) but is left out of the division by `npl_gro` at [lines 473–477](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L473-L477). When two or more plants are growing, the reported salinity stress is therefore a sum rather than an average.

Within `pl_grow`, each growing, non-dormant plant runs `pl_biomass_gro`, `pl_root_gro`, `pl_leaf_gro`, `pl_leaf_senes`, `pl_seed_gro`, and `pl_partition` in that order. `pl_mortality` follows on the last simulated day of the year (`time%end_yr == 1`).

### Changes from SWAT 2009

SWAT+ replaces single-crop HRU plant state with multi-species communities (`pcom(j)%plcur(ipl)`) and organ-resolved mass pools (`pl_mass`). It adds aeration (`strsa`) and optional salinity (`strss`) as growth constraints, and it partitions biomass to seed and tubers every day.

### Related literature

The crop growth, radiation-use efficiency, stress-response, and harvest index framework comes from the EPIC model.

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report 406. Section 5 introduces the plant growth component. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=329)
- Williams, J. R., C. A. Jones, and P. T. Dyke. (1984). A modeling approach to determining the relationship between erosion and soil productivity. *Transactions of the ASAE* 27(1):129–144.
