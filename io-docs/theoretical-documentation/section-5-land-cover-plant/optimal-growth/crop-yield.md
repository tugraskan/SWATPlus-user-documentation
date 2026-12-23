# Crop Yield

When a harvest or harvest-and-kill operation occurs, a portion of the plant biomass is removed from the HRU as economic yield and exported from the watershed system, while remaining stover and unharvested biomass enter soil or surface residue pools. In contrast, a kill operation transfers all living plant mass into residue.

In the legacy SWAT 2009 formulation (Neitsch et al., 2011), potential daily harvest index ($HI$) increases sigmoidally across thermal time toward $HI_{\text{opt}}$ (Figure 5:2-5):

$$HI = HI_{\text{opt}}\,\frac{100\,fr_{\text{PHU}}}{100\,fr_{\text{PHU}} + \exp\!\left(11.1 - 10\,fr_{\text{PHU}}\right)} \qquad \text{5:2.4.1}$$

where $HI$ is potential harvest index on a given day, $HI_{\text{opt}}$ is potential harvest index at maturity under ideal conditions, and $fr_{\text{PHU}}$ is the accumulated heat unit fraction. Above-ground biomass $bio_{\text{ag}}$ ($\text{kg/ha}$) is partitioned from total biomass $bio$ via root fraction $fr_{\text{root}}$ (Equation 5:2.4.4), and legacy harvest yield was evaluated at harvest as:

$$yld = bio_{\text{ag}} \cdot HI \qquad \text{when } HI \le 1.00 \qquad \text{5:2.4.2}$$

$$yld = bio\,\left(1 - \frac{1}{1 + HI}\right) \qquad \text{when } HI > 1.00 \qquad \text{5:2.4.3}$$

$$bio_{\text{ag}} = \left(1 - fr_{\text{root}}\right)\,bio \qquad \text{5:2.4.4}$$

Nutrient removal in harvested yield follows crop yield nutrient fractions $fr_{\text{N,yld}}$ and $fr_{\text{P,yld}}$ (or whole-biomass fractions $fr_N$ and $fr_P$ when a harvest index override removes non-grain biomass):

$$yld_N = fr_{\text{N,yld}} \cdot yld \qquad \text{5:2.4.5}$$

$$yld_P = fr_{\text{P,yld}} \cdot yld \qquad \text{5:2.4.6}$$

$$yld_N = fr_N \cdot yld \qquad \text{5:2.4.7}$$

$$yld_P = fr_P \cdot yld \qquad \text{5:2.4.8}$$

![Figure 5:2-5: Variation in optimal harvest index with fraction of growing season](../../../.gitbook/assets/og5.jpg)

In SWAT+, rather than computing Equations 5:2.4.2–5:2.4.8 from total plant biomass only on the day of harvest, daily seed and tuber growth explicitly builds reproductive (seed) and root pools throughout the growing season using the adjusted harvest index.

### Source Code Implementation

**Classification: Structural change (`pl_seed_gro` tracks daily `ajhi`; `pl_partition` partitions reproductive seed vs. tuber mass explicitly; `plantparm_init` caps `hvsti > 0.7`).**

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

By source reading, two important nuances govern SWAT+ yields:

- In `plantparm_init`, any crop with `hvsti > 0.7` (such as the `0.76` default or tuber crops above `1.0`) is reset to `pldb(ic)%hvsti = 0.02`.
- Actual grain (`mgt_harvgrain`), tuber (`mgt_harvtuber`), and biomass harvest (`mgt_harvbiomass`) harvest explicit plant organ pools (`seed`, `root`, or `ab_gr`) rather than multiplying Equation 5:2.4.2–5:2.4.3 on harvest day; note `pl_partition` sets phosphorus seed target (`L148`) using `cnyld` instead of `cpyld`. See [Harvest Efficiency](../actual-growth/actual-yield/harvest-efficiency.md) and [Harvest Operation](../../section-6-management-practices/general-management/harvest-operation.md).

Table 5:2-4: SWAT+ input variables that pertain to crop yield.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $HI_{\text{opt}}$ | `pldb(idp)%hvsti` (`plcur%harv_idx`) | Optimal harvest index in [plants.plt](../../../introduction-1/databases/plants.plt/README.md) (capped to `0.02` if `> 0.7` in `plantparm_init`) |
| $fr_{\text{N,yld}}$, $fr_{\text{P,yld}}$ | `pldb(idp)%cnyld`, `%cpyld` | [frac\_n\_yld](../../../introduction-1/databases/plants.plt/frac_n_yld.md), [frac\_p\_yld](../../../introduction-1/databases/plants.plt/frac_p_yld.md) in `plants.plt` |
| Daily adjusted harvest index | `ajhi`, `pcom(j)%plg(ipl)%hi_adj` | Updated daily in `pl_seed_gro` and partitioned in `pl_partition` |

### Related literature

Sigmoidal harvest index progression and yield nutrient removal follow Neitsch et al. (2011).

### Changes from SWAT 2009

SWAT+ partitions reproductive (`seed`) and tuber biomass and nutrient pools continuously during growth (`pl_seed_gro`, `pl_partition`), exports harvested organs directly in `mgt_harvgrain` / `mgt_harvtuber` / `mgt_harvbiomass`, and resets `hvsti > 0.7` to `0.02` during `plantparm_init`.
