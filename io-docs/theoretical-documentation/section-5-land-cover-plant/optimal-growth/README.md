# Optimal Growth

For each day of simulation, SWAT+ computes potential plant growth—the biomass accumulation, leaf expansion, canopy height, root extension, and potential water and nutrient demands that would occur under adequate water, nutrients, soil aeration, and temperature. Species-specific growth responses are governed by parameters in the plant growth database.

In SWAT+, an HRU hosts a community of one or more plant species. Daily community state variables—including summed leaf area index, total community biomass pools by plant organ, and maximum canopy height—are aggregated before individual species intercept solar radiation and execute transpiration and growth.

This chapter reviews [Potential Growth](potential-growth/README.md), [Water Uptake by Plants](water-uptake-by-plants/README.md), [Nutrient Uptake by Plants](nutrient-uptake-by-plants/README.md), and [Crop Yield](crop-yield.md).

### Source Code Implementation

**Classification: Direct community aggregation (`pl_community`).**

Prior to running daily growth in `pl_grow`, [`pl_community.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_community.f90#L61-L65) computes the summed community leaf area index `lai_sum` (followed by maximum plant water demand allocation at lines 66–73, owned in [Transpiration](../../section-2-hydrology/chapter-2-2-evapotranspiration/2-2.3-actual-evapotranspiration/2-2.3.2-transpiration.md)):

```fortran
      !! calc total lai for plant community
      pcom(j)%lai_sum = 0.
      do ipl = 1, pcom(j)%npl
        pcom(j)%lai_sum = pcom(j)%lai_sum + pcom(j)%plg(ipl)%lai
      end do
```

Community organ biomass totals (`tot_com`, `ab_gr_com`, `leaf_com`, `stem_com`, `seed_com`, `root_com`) are then accumulated across all species in [`pl_community.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_community.f90#L75-L89):

```fortran
      !! sum total masses for plant community
      pl_mass(j)%tot_com = orgz
      pl_mass(j)%ab_gr_com = orgz
      pl_mass(j)%leaf_com = orgz
      pl_mass(j)%stem_com = orgz
      pl_mass(j)%seed_com = orgz
      pl_mass(j)%root_com = orgz
      do ipl = 1, pcom(j)%npl
        pl_mass(j)%tot_com = pl_mass(j)%tot_com + pl_mass(j)%tot(ipl)
        pl_mass(j)%ab_gr_com = pl_mass(j)%ab_gr_com + pl_mass(j)%ab_gr(ipl)
        pl_mass(j)%leaf_com = pl_mass(j)%leaf_com + pl_mass(j)%leaf(ipl)
        pl_mass(j)%stem_com = pl_mass(j)%stem_com + pl_mass(j)%stem(ipl)
        pl_mass(j)%seed_com = pl_mass(j)%seed_com + pl_mass(j)%seed(ipl)
        pl_mass(j)%root_com = pl_mass(j)%root_com + pl_mass(j)%root(ipl)
      end do
```

Table 5:2-0: SWAT+ community state variables aggregated in `pl_community`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Summed community LAI | `pcom(j)%lai_sum` | Aggregated across `pcom(j)%npl` in `pl_community` |
| Community plant organ masses (kg/ha) | `pl_mass(j)%tot_com`, `%ab_gr_com`, `%leaf_com`, `%stem_com`, `%seed_com`, `%root_com` | Summed daily across active HRU species in `pl_community` |
| Potential plant water demand allocation | `epmax(ipl)` | See [Transpiration](../../section-2-hydrology/chapter-2-2-evapotranspiration/2-2.3-actual-evapotranspiration/2-2.3.2-transpiration.md) |

### Related literature

Potential growth and community radiation-use principles follow Monteith (1977) and Neitsch et al. (2011).

### Changes from SWAT 2009

SWAT+ aggregates multi-species community leaf area, canopy height, and organ masses in `pl_community` prior to daily potential and actual plant growth calculations.
