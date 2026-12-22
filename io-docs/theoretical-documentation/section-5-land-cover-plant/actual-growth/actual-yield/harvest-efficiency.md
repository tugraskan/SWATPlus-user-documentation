# Harvest Efficiency

In harvest operations, harvest efficiency specifies the fraction of harvested crop mass removed from the field as economic yield, while the rest remains in the field:

$$
yld_{\text{act}} = yld \cdot harv_{\text{eff}} \qquad \text{5:3.3.4}
$$

where:

- $yld_{\text{act}}$ is actual harvested yield ($\text{kg/ha}$).
- $yld$ is potential harvested crop yield ($\text{kg/ha}$).
- $harv_{\text{eff}}$ is harvest operation efficiency ($0.0\text{--}1.0$).

The unharvested part of the yield is:

$$
\Delta rsd = yld \cdot \left(1 - harv_{\text{eff}}\right) \qquad \text{5:3.3.5}
$$

where:

- $\Delta rsd$ is unharvested biomass returned to the soil ($\text{kg/ha}$).
- $yld$ is potential harvested crop yield ($\text{kg/ha}$).
- $harv_{\text{eff}}$ is harvest operation efficiency ($0.0\text{--}1.0$).

Where this material goes depends on the harvest type. Grain harvest moves unharvested seed into the active humus pool of the soil. Tuber harvest adds unharvested roots to below-ground layer residue pools. Biomass harvest (documented in Section 6) returns unharvested stover and grain to surface plant residue. Both grain and tuber harvests also reduce exported yield proportionally for pest stress, with pest losses exported rather than added to residue.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 5:3.3.4 Actual yield | $yld_{\text{act}} = yld \cdot harv_{\text{eff}}$ | **Extended in `mgt_harvgrain` and `mgt_harvtuber`**: also multiplied by `1. - pest_stress` |
| 5:3.3.5 Unharvested yield | $\Delta rsd = yld \cdot \left(1 - harv_{\text{eff}}\right)$ | **Exact match in `mgt_harvgrain`** (`harveff1 * seed`); in `mgt_harvtuber` it is the root mass left after the harvest |

Grain harvest efficiency (`harvop_db(iharvop)%eff`), minimum `harv_idx` clamp against `wsyf`, pest-stress reduction on `pl_yield`, and active-humus transfer `harveff1 * seed` execute in [`mgt_harvgrain.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvgrain.f90#L37-L60):

```fortran
      j = jj
      ipl = iplant
      idp = pcom(j)%plcur(ipl)%idplt
      harveff = harvop_db(iharvop)%eff

      !! check for minimum harvest index
      pcom(j)%plcur(ipl)%harv_idx = max (pcom(j)%plcur(ipl)%harv_idx, pldb(idp)%wsyf)

      !! remove seed mass from total plant mass and calculate yield
      pl_mass(j)%tot(ipl) = pl_mass(j)%tot(ipl) - pl_mass(j)%seed(ipl)
      pl_mass(j)%ab_gr(ipl) = pl_mass(j)%ab_gr(ipl) - pl_mass(j)%seed(ipl)
      pl_yield = harveff * pl_mass(j)%seed(ipl)

      !! apply pest stress to harvest index - mass lost due to pests - don't add to residue
      pl_yield = (1. - pcom(j)%plcur(ipl)%pest_stress) * pl_yield
      !! add plant carbon for printing
      hpc_d(j)%harv_abgr_c = hpc_d(j)%harv_abgr_c + pl_yield%c

      !! add seed mass from harv efficiency to slow humus pool of soil - to preserve balances
      harveff1 = 1. - harveff
      soil1(j)%hact(1) = harveff1 * pl_mass(j)%seed(ipl) + soil1(j)%hact(1)

      !! zero seed mass
      pl_mass(j)%seed(ipl) = plt_mass_z
```

Root/tuber harvest efficiency, root-fraction redistribution, soil below-ground residue allocation (`rsd(ly)%blg`), and pest-stress yield scaling execute in [`mgt_harvtuber.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvtuber.f90#L43-L61):

```fortran
      harveff = harvop_db(iharvop)%eff

      !! multiply root biomass by harvest efficiency
      pl_yield = harveff * pl_mass(j)%root(ipl)

      !! remove harvested root mass from existing root mass
      pl_mass(j)%root(ipl) = pl_mass(j)%root(ipl) - pl_yield

      !! update root fractions in each layer
      call pl_rootfr(j)

      !! allocate remaining dead roots, N, P to soil layers
      do ly = 1, soil(j)%nly
        soil1(j)%pl(ipl)%rsd(ly)%blg = soil1(j)%pl(ipl)%rsd(ly)%blg + pcom(j)%plg(ipl)%rtfr(ly) *  &
                                                                      pl_mass(j)%root(ipl)
      end do

      !! apply pest stress to harvest index - mass lost due to pests - don't add to residue
      pl_yield = (1. - pcom(j)%plcur(ipl)%pest_stress) * pl_yield
```

Notice that unlike legacy SWAT 2009, neither `mgt_harvgrain` nor `mgt_harvtuber` resets `harveff == 0.` to `1.0` (only `mgt_harvresidue` checks `harveff < .00001` to load `harvop_db(iharvop)%eff`), and `mgt_harvgrain` line 43 raises `harv_idx` to `wsyf` at harvest time after daily seed growth (`pl_seed_gro`) has already occurred. See [Harvest Operation](../../../section-6-management-practices/general-management/harvest-operation.md) for biomass harvest (`mgt_harvbiomass`).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $harv_{\text{eff}}$ (harvest efficiency) | `harvop_db(iharvop)%eff` | [harv\_eff](../../../../introduction-1/management-practices/harv.ops/harv_eff.md) in `harv.ops` |
| $yld$ (kg/ha) | `pl_mass(j)%seed(ipl)` or `pl_mass(j)%root(ipl)` | Pool harvested, before removal |
| $yld_{\text{act}}$ (kg/ha) | `pl_yield` | Removed from the HRU |
| $\Delta rsd$ (kg/ha) | `harveff1 * pl_mass(j)%seed(ipl)`, or `root(ipl)` after harvest | Added to `soil1(j)%hact(1)` or `rsd(ly)%blg` |

### Changes from SWAT 2009

SWAT 2009 added all unharvested yield to surface residue (equation 5:3.3.6). SWAT+ splits harvests by operation type (`grain`, `tuber`, `biomass`, `residue`, `tree`), routes unharvested grain into active humus `soil1(j)%hact(1)` and unharvested tubers into subsurface layer residue `rsd(ly)%blg`, omits automatic reset of `harveff = 0.` to `1.0` in grain/tuber harvests, and applies `pest_stress` reduction to exported yield.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §5:3.3.2, Eqs. 5:3.3.4–5:3.3.6 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
