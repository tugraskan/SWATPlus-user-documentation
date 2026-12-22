# Crop Yield

When a harvest or harvest-and-kill operation occurs, a portion of the plant biomass is removed from the HRU as economic yield and exported from the watershed system, while remaining stover and unharvested biomass enter soil or surface residue pools. In contrast, a kill operation transfers all living plant mass into residue.

The harvest index is the fraction of the above-ground biomass removed as yield. The potential harvest index increases through the growing season toward its optimum at maturity (Figure 5:2-5):

$$
HI = HI_{\text{opt}}\,\frac{100\,fr_{\text{PHU}}}{100\,fr_{\text{PHU}} + \exp\!\left(11.1 - 10\,fr_{\text{PHU}}\right)} \qquad \text{5:2.4.1}
$$

where:

- $HI$ is potential harvest index on a given day.
- $HI_{\text{opt}}$ is potential harvest index at maturity under ideal conditions.
- $fr_{\text{PHU}}$ is the accumulated heat unit fraction.

![Figure 5:2-5: Variation in optimal harvest index with fraction of growing season](../../../.gitbook/assets/og5.jpg)

SWAT+ does not wait until harvest day to apply the harvest index. It builds the seed or tuber pool every day, so that a harvest can remove the pool directly. For grain and other crops with the yield above ground, the above-ground biomass is the part not allocated to roots:

$$
bio_{\text{ag}} = \left(1 - fr_{\text{root}}\right)\,bio \qquad \text{5:2.4.2}
$$

where:

- $bio_{\text{ag}}$ is the above-ground biomass (kg/ha).
- $fr_{\text{root}}$ is the fraction of total biomass in the roots (dimensionless).
- $bio$ is the total plant biomass (kg/ha).

For tubers, the yield grows below ground and is separate from both shoots and roots. Solving the plant mass balance for the above-ground share gives:

$$
bio_{\text{ag}} = \frac{1 - fr_{\text{root}}}{1 + HI_{\text{act}}}\,bio \qquad \text{5:2.4.3}
$$

where:

- $bio_{\text{ag}}$ is the above-ground biomass (kg/ha).
- $fr_{\text{root}}$ is the fraction of total biomass in the roots (dimensionless).
- $HI_{\text{act}}$ is the actual harvest index (dimensionless).
- $bio$ is the total plant biomass (kg/ha).

The yield pool then has its own target nutrient content:

$$
yld_N = fr_{\text{N,yld}} \cdot yld \qquad \text{5:2.4.4}
$$

where:

- $yld_N$ is the target amount of nitrogen in the yield (kg N/ha).
- $fr_{\text{N,yld}}$ is the fraction of nitrogen in the yield (dimensionless).
- $yld$ is the biomass of the yield pool (kg/ha).

$$
yld_P = fr_{\text{P,yld}} \cdot yld \qquad \text{5:2.4.5}
$$

where:

- $yld_P$ is the target amount of phosphorus in the yield (kg P/ha).
- $fr_{\text{P,yld}}$ is the fraction of phosphorus in the yield (dimensionless).
- $yld$ is the biomass of the yield pool (kg/ha).

Water stress lowers the harvest index before it is used; see [Actual Yield](../actual-growth/actual-yield/README.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 5:2.4.1 Potential harvest index | $HI = HI_{\text{opt}}\,\frac{100\,fr_{\text{PHU}}}{100\,fr_{\text{PHU}} + \exp\!\left(11.1 - 10\,fr_{\text{PHU}}\right)}$ | **Exact match in `pl_seed_gro`** |
| 5:2.4.2 Above-ground biomass | $bio_{\text{ag}} = \left(1 - fr_{\text{root}}\right)\,bio$ | **Exact match in `pl_partition`** (`ab_gr_frac = 1. - root_frac`) for non-tuber plants |
| 5:2.4.3 Above-ground biomass of tuber crops | $bio_{\text{ag}} = \frac{1 - fr_{\text{root}}}{1 + HI_{\text{act}}}\,bio$ | **Added in `pl_partition`** for the two tuber categories |
| 5:2.4.4 Nitrogen in yield | $yld_N = fr_{\text{N,yld}} \cdot yld$ | **Applied daily in `pl_partition`** as a target for the seed pool |
| 5:2.4.5 Phosphorus in yield | $yld_P = fr_{\text{P,yld}} \cdot yld$ | **Suspected defect in `pl_partition`**: the target uses the nitrogen fraction `cnyld` |

Optimal harvest index `ajhi` (Equation 5:2.4.1, starting from `pcom(j)%plcur(ipl)%harv_idx`) is evaluated daily in [`pl_seed_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_seed_gro.f90#L31-L32):

```fortran
      ajhi = pcom(j)%plcur(ipl)%harv_idx * 100. * pcom(j)%plcur(ipl)%phuacc /          &
                (100. * pcom(j)%plcur(ipl)%phuacc + Exp(11.1 - 10. * pcom(j)%plcur(ipl)%phuacc))
```

Using water-adjusted `hi_adj`, [`pl_partition.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_partition.f90#L52-L67) calculates daily target fractions for roots, above-ground vegetation, and reproductive/tuber yield pools (tuber mass subtracted from total mass excluding `root_frac`, while grain `seed_mass_frac` equals `hi_adj`):

```fortran
      if (pldb(idp)%typ == "warm_annual_tuber" .or. pldb(idp)%typ == "cold_annual_tuber") then
        root_frac = pcom(j)%plg(ipl)%root_frac
        !! for tubers, the tuber (or seed) is not part of ab_gr --> tot = root + ab_gr + seed
        !! 1. = root + ab_gr + hi * ab_gr --> solve for ab_gr
        ab_gr_frac = (1. - root_frac) / (1. + pcom(j)%plg(ipl)%hi_adj)
        seed_mass_frac = 1. - root_frac - ab_gr_frac
        leaf_mass_frac = leaf_mass_frac_veg * ab_gr_frac
        stem_mass_frac = (1. - leaf_mass_frac_veg) * ab_gr_frac
      else
      !! partition root and above ground biomass for all other annuals (above ground grain)
        root_frac = pcom(j)%plg(ipl)%root_frac
        ab_gr_frac = 1. - root_frac
        seed_mass_frac = pcom(j)%plg(ipl)%hi_adj
        leaf_mass_frac = leaf_mass_frac_veg * (1. - seed_mass_frac)
        stem_mass_frac = 1. - (leaf_mass_frac_veg + seed_mass_frac)
      end if
```

The nitrogen target of the yield pool (Equation 5:2.4.4) is applied in [`pl_partition.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_partition.f90#L109-L116). The pool is topped up from the nitrogen taken up that day:

```fortran
        mass_act = pl_mass(j)%seed(ipl)%n
        mass_opt = pldb(idp)%cnyld * pl_mass(j)%seed(ipl)%m
        if (mass_act < mass_opt) then
          mass_add = mass_opt - mass_act
          mass_add = Min (mass_add, mass_left)
          pl_mass(j)%seed(ipl)%n = pl_mass(j)%seed(ipl)%n + mass_add
          mass_left = mass_left - mass_add
        end if
```

By source reading, two important nuances govern SWAT+ yields:

- In `plantparm_init`, any crop with `hvsti > 0.7` (such as the `0.76` default or tuber crops above `1.0`) is reset to `pldb(ic)%hvsti = 0.02`.
- Actual grain (`mgt_harvgrain`), tuber (`mgt_harvtuber`), and biomass harvest (`mgt_harvbiomass`) harvest explicit plant organ pools (`seed`, `root`, or `ab_gr`) rather than multiplying biomass by a harvest index on harvest day. The phosphorus target ([`pl_partition.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_partition.f90#L148)) uses `cnyld` instead of `cpyld`, so seed phosphorus follows the nitrogen fraction. See [Harvest Efficiency](../actual-growth/actual-yield/harvest-efficiency.md) and [Harvest Operation](../../section-6-management-practices/general-management/harvest-operation.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $HI_{\text{opt}}$ | `pldb(idp)%hvsti` (`plcur%harv_idx`) | Optimal harvest index in [plants.plt](../../../introduction-1/databases/plants.plt/README.md) (capped to `0.02` if `> 0.7` in `plantparm_init`) |
| $fr_{\text{N,yld}}$, $fr_{\text{P,yld}}$ | `pldb(idp)%cnyld`, `%cpyld` | [frac\_n\_yld](../../../introduction-1/databases/plants.plt/frac_n_yld.md), [frac\_p\_yld](../../../introduction-1/databases/plants.plt/frac_p_yld.md) in `plants.plt` |
| $HI$, $HI_{\text{act}}$ | `ajhi`, `pcom(j)%plg(ipl)%hi_adj` | Computed in `pl_seed_gro` |
| $fr_{\text{PHU}}$ | `pcom(j)%plcur(ipl)%phuacc` | See [Heat Units](../growth-cycle/heat-units/README.md) |
| $fr_{\text{root}}$ | `pcom(j)%plg(ipl)%root_frac` | See [Root Development](potential-growth/root-development.md) |
| $bio$, $bio_{\text{ag}}$ (kg/ha) | `pl_mass(j)%tot(ipl)%m`, `ab_gr_frac` | Whole-plant mass and above-ground share |
| $yld$, $yld_N$, $yld_P$ (kg/ha) | `pl_mass(j)%seed(ipl)%m`, `mass_opt` | Seed pool mass and nutrient targets in `pl_partition` |

### Changes from SWAT 2009

- SWAT 2009 computed yield on harvest day from above-ground or total biomass, depending on whether the harvest index exceeded 1 (equations 5:2.4.2 and 5:2.4.3), and took whole-plant nutrient fractions when a harvest index override was used (equations 5:2.4.7 and 5:2.4.8). SWAT+ evaluates none of these. It harvests the seed, root, or above-ground pools directly in `mgt_harvgrain`, `mgt_harvtuber`, and `mgt_harvbiomass`.
- `plantparm_init` replaces any harvest index above `0.7` with `0.02`.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §5:2.4, Eqs. 5:2.4.1–5:2.4.8 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
