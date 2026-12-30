# Crop Yield

When a harvest or harvest-and-kill operation is performed, a portion of the plant biomass is removed from the HRU as yield. The plant material and nutrients contained in the yield are assumed to be lost from the system (the watershed) and are not added to the residue and organic nutrient pools in the soil with the remainder of the plant material. In contrast, a kill operation converts all biomass to residue.

The fraction of the aboveground plant dry biomass removed as dry economic yield is called the harvest index. For most crops, the harvest index is between 0.0 and 1.0. However, plants whose roots are harvested, such as sweet potatoes, may have a harvest index greater than 1.0.

The economic yield of most commercial crops is the reproductive portion of the plant. Decades of crop breeding have led to cultivars and hybrids with maximized harvest indices. Often, the harvest index is relatively stable across a range of environmental conditions.

### Potential Harvest Index

SWAT+ calculates the harvest index each day of the plant's growing season:

$$HI = HI_{\text{opt}}\,\frac{100\,fr_{\text{PHU}}}{100\,fr_{\text{PHU}} + \exp\!\left(11.1 - 10\,fr_{\text{PHU}}\right)} \qquad \text{5:2.4.1}$$

where:

- $HI$ is the potential harvest index for a given day.
- $HI_{\text{opt}}$ is the potential harvest index for the plant at maturity under ideal growing conditions.
- $fr_{\text{PHU}}$ is the fraction of potential heat units accumulated on that day.

The variation of the harvest index during the growing season is shown in Figure 5:2-5.

![Figure 5:2-5: The harvest index as a fraction of its optimal value stays near zero until about 40 percent of the growing season, then rises along an S-shaped curve to nearly one at maturity](../../../.gitbook/assets/og5.jpg)

SWAT+ does not wait for harvest day to form the yield. Once the plant has passed half of its potential heat units, it adds each day's change in the harvest index to a running value, and that value sets how much biomass is moved into the seed or tuber. Water deficits lower the daily index; see [Actual Yield](../actual-growth/actual-yield/README.md).

### Tuber Mass

For tuber crops, the tuber is sized relative to the rest of the aboveground biomass:

$$bio_{\text{tub}} = \left(1 - fr_{\text{root}}\right)\left(1 - \frac{1}{1 + HI_{\text{act}}}\right) bio \qquad \text{5:2.4.2}$$

where:

- $bio_{\text{tub}}$ is the target tuber mass (kg/ha).
- $fr_{\text{root}}$ is the fraction of total biomass in the roots.
- $HI_{\text{act}}$ is the accumulated daily harvest index.
- $bio$ is the total plant biomass (kg/ha).

For other crops, the accumulated harvest index sets the target size of the seed pool.

### Yield and Nutrients Removed

At harvest, the yield is taken from the biomass held in the harvested plant part, adjusted for the harvest efficiency and pest losses. The nitrogen and phosphorus removed are those contained in that material.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Potential harvest index | 5:2.4.1 | Same curve; see known implementation issues below |
| Tuber mass | 5:2.4.2 | New daily partitioning target; see known implementation issues below |

[`pl_seed_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_seed_gro.f90#L31-L32) evaluates the curve daily:

```fortran
      ajhi = pcom(j)%plcur(ipl)%harv_idx * 100. * pcom(j)%plcur(ipl)%phuacc /          &
                (100. * pcom(j)%plcur(ipl)%phuacc + Exp(11.1 - 10. * pcom(j)%plcur(ipl)%phuacc))
```

While the heat unit fraction is above 0.5, the daily change is added to the running index, which is kept between zero and the database maximum, in [`pl_seed_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_seed_gro.f90#L73-L76):

```fortran
        pcom(j)%plg(ipl)%hi_adj = pcom(j)%plg(ipl)%hi_adj + dhi !* temp_adj  ! * etr
        pcom(j)%plg(ipl)%hi_adj = amin1 (pldb(idp)%hvsti, pcom(j)%plg(ipl)%hi_adj)
        pcom(j)%plg(ipl)%hi_adj = max (0., pcom(j)%plg(ipl)%hi_adj)
        pcom(j)%plg(ipl)%hi_prev = ajhi
```

The tuber target is set in [`pl_partition.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_partition.f90#L53-L57):

```fortran
        root_frac = pcom(j)%plg(ipl)%root_frac
        !! for tubers, the tuber (or seed) is not part of ab_gr --> tot = root + ab_gr + seed
        !! 1. = root + ab_gr + hi * ab_gr --> solve for ab_gr
        ab_gr_frac = (1. - root_frac) / (1. + pcom(j)%plg(ipl)%hi_adj)
        seed_mass_frac = 1. - root_frac - ab_gr_frac
```

For all other crops, [`pl_partition.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_partition.f90#L62-L64) uses the index itself as the seed fraction:

```fortran
        root_frac = pcom(j)%plg(ipl)%root_frac
        ab_gr_frac = 1. - root_frac
        seed_mass_frac = pcom(j)%plg(ipl)%hi_adj
```

Yield removal for each harvest type is described under [Harvest Operation](../../section-6-management-practices/general-management/harvest-operation.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $HI$ | `ajhi` | Calculated in `pl_seed_gro` |
| $HI_{\text{opt}}$ | `pcom(j)%plcur(ipl)%harv_idx`, from `pldb(idp)%hvsti` | [harv\_idx](../../../introduction-1/databases/plants.plt/untitled-16.md) in `plants.plt` |
| $fr_{\text{PHU}}$ | `pcom(j)%plcur(ipl)%phuacc` | Accumulated heat units |
| $bio_{\text{tub}}$ | `seed_mass_frac * pl_mass(j)%tot(ipl)%m` | Calculated in `pl_partition` |
| $fr_{\text{root}}$ | `pcom(j)%plg(ipl)%root_frac` | Calculated root fraction |
| $HI_{\text{act}}$ | `pcom(j)%plg(ipl)%hi_adj` | Accumulated in `pl_seed_gro` |
| $bio$ | `pl_mass(j)%tot(ipl)%m` | Current plant biomass |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (5)</summary>

* **Harvest index limit:** Any database harvest index above 0.7 is replaced with 0.02 ([`plantparm_init.f90#L37-L38`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plantparm_init.f90#L37-L38)). The comment says this is for trees and grasses, but it applies to every plant, including the 0.76 default. A harvest index above 1.0 therefore cannot occur, and calibration cannot raise the running index above the database value (from source reading).
* **Basis of the seed target:** The seed fraction for non-tuber crops is applied to total plant mass, roots included ([`pl_partition.f90#L82-L83`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_partition.f90#L82-L83)), although the harvest index is defined on aboveground biomass (from source reading).
* **Index between seasons:** The running index is reset to zero when a plant is planted ([`mgt_plantop.f90#L60`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_plantop.f90#L60)) or killed, but not after a harvest that leaves it growing or at the start of a new growing season. A perennial can therefore start its next season with the previous season's index (from source reading).
* **Seed phosphorus:** The seed phosphorus target uses the nitrogen yield fraction ([`pl_partition.f90#L147-L148`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_partition.f90#L147-L148)) (from source reading).
* **Tuber harvest:** The yield comes from the root pool ([`mgt_harvtuber.f90#L45-L46`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvtuber.f90#L45-L46)), not the tuber mass built above, which goes to surface residue with the aboveground mass ([`mgt_harvtuber.f90#L97-L99`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvtuber.f90#L97-L99)) (from source reading).

</details>

### Changes from SWAT 2009

- Yield is built into the seed or tuber pool day by day during the second half of the season, instead of being calculated from total biomass on the day of harvest (SWAT 2009 equations 5:2.4.2 to 5:2.4.4).
- The nitrogen and phosphorus removed are those held in the harvested material, instead of yield multiplied by a fraction (SWAT 2009 equations 5:2.4.5 to 5:2.4.8). The harvest index override is covered under [Harvest Index Override](../actual-growth/actual-yield/harvest-index-override.md).
- The SWAT 2009 inputs from the plant database file map to `plants.plt` as follows:

| SWAT 2009 variable | Definition | SWAT+ column |
| --- | --- | --- |
| HVSTI | $HI_{\text{opt}}$: potential harvest index at maturity under ideal conditions | [harv\_idx](../../../introduction-1/databases/plants.plt/untitled-16.md) |
| CNYLD | Fraction of nitrogen in the yield | [frac\_n\_yld](../../../introduction-1/databases/plants.plt/frac_n_yld.md) |
| CPYLD | Fraction of phosphorus in the yield | [frac\_p\_yld](../../../introduction-1/databases/plants.plt/frac_p_yld.md) |

### Related literature

- Neitsch, S.L., Arnold, J.G., Kiniry, J.R., and Williams, J.R. 2011. Soil and Water Assessment Tool Theoretical Documentation, Version 2009. Texas Water Resources Institute Technical Report No. 406, Texas A&M University System. §5:2.4, equations 5:2.4.1–5:2.4.8, pp. 338–340. [PDF](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=364)
