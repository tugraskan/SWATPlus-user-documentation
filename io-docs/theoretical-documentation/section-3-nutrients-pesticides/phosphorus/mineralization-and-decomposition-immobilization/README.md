# Mineralization & Decomposition / Immobilization

Decomposition is the breakdown of fresh organic residue into simpler organic components. Mineralization is the microbial conversion of organic, plant-unavailable phosphorus to inorganic, plant-available phosphorus. Immobilization is the microbial conversion of plant-available inorganic soil phosphorus to plant-unavailable organic phosphorus.

The phosphorus mineralization algorithms in SWAT+ are net mineralization algorithms that incorporate immobilization into the equations. The algorithms developed by Jones et al. (1984) are similar in structure to the nitrogen mineralization algorithms. Two sources are considered: the fresh organic P pool associated with crop residue and microbial biomass, and the organic P pool associated with soil humus. Mineralization and decomposition occur only if the temperature of the soil layer is above 0 °C.

Mineralization and decomposition depend on soil temperature and water availability. The nutrient cycling temperature factor $\gamma_{\text{tmp},ly}$, the water factor $\gamma_{\text{sw},ly}$ and their combined factor $\gamma_{\text{csf},ly}$ are shared with nitrogen and are defined, with their bounds, on the [nitrogen mineralization overview](../../chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/README.md); they are not repeated here.

Phosphorus mineralization is split across two pages:

* [Humus Mineralization](humus-mineralization.md) — phosphorus released from the humic organic pool, scaled to the humus nitrogen mineralization.
* [Residue Decomposition & Mineralization](residue-decomposition-and-mineralization.md) — phosphorus released from decomposing fresh residue, which is divided between the labile pool and the humic organic pool.

The residue C:N and C:P ratios and the decay rate constant are owned by the [nitrogen residue page](../../chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/3-1.2.2-residue-decomposition-and-mineralization.md). When the coupled carbon model is active, these pathways are replaced by the [Carbon](../../carbon/README.md) routines.

### Source Code Implementation

**Classification: Overview and accumulator ownership.** When the static carbon model is active, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L388-L394) calls `rsd_decomp` (surface residue) and then `nut_nminrl` (humus and subsurface residue) each day. This page owns only the two daily P-mineralization summary accumulators that `nut_nminrl` zeroes at the start of each call; the pool updates are on the child pages.

| Term or result | Relationship to current SWAT+ code |
| --- | --- |
| Humus P mineralization summary | **Direct** — `hnb_d(j)%org_lab_p` is reset here and incremented by `hmp` (see [Humus Mineralization](humus-mineralization.md)). |
| Residue P mineralization summary | **Divergent** — `hnb_d(j)%rsd_laborg_p` is reset here, but `nut_nminrl` never increments it; the surface-residue increment made earlier in `rsd_decomp` is therefore erased (see [Residue Decomposition & Mineralization](residue-decomposition-and-mineralization.md)). |

Humus P summary reset in [`nut_nminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nminrl.f90#L84):

```fortran
      hnb_d(j)%org_lab_p = 0.
```

Residue P summary reset in [`nut_nminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nminrl.f90#L88):

```fortran
      hnb_d(j)%rsd_laborg_p = 0.
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Daily humus P mineralized to labile P | `hnb_d(j)%org_lab_p` | HRU nutrient-balance output column `org_lab_p` (kg P/ha) |
| Daily residue P mineralized to labile P | `hnb_d(j)%rsd_laborg_p` | HRU nutrient-balance output column `rsd_laborg_p` (kg P/ha) |
| $\gamma_{\text{tmp},ly}$, $\gamma_{\text{sw},ly}$, $\gamma_{\text{csf},ly}$ | `cdg`, `sut`, `csf` | Owned by the [nitrogen overview](../../chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/README.md) |

Table 3:2-2: SWAT+ input variables that pertain to mineralization.

| Input | Description | File |
| --- | --- | --- |
| [orgn\_min](../../../../introduction-1/basin-1/parameters.bsn/orgn_min.md) | $\beta_{\text{min}}$: Rate coefficient for mineralization of the humus active organic nutrients | parameters.bsn |
| [plnt\_decomp](../../../../introduction-1/databases/plants.plt/plnt_decomp.md) | $\beta_{\text{rsd}}$: Rate coefficient for mineralization of the residue fresh organic nutrients | plants.plt |

### Changes from SWAT 2009

* The nutrient cycling temperature and water factors are no longer written out on the phosphorus pages. SWAT+ uses one combined factor for both nitrogen and phosphorus, and its water factor differs from the SWAT 2009 ratio $SW/FC$ (see the nitrogen overview).
* The SWAT 2009 equations 3:2.2.1 and 3:2.2.2 are therefore superseded by the nitrogen overview equations.

### Related literature

* Neitsch et al. (2011), Section 3:2.2, present the SWAT 2009 phosphorus mineralization and decomposition algorithms.
* Jones et al. (1984) describe the phosphorus mineralization algorithms on which they are based.
