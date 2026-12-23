# Harvest Efficiency

In harvest operations, harvest efficiency ($harv_{\text{eff}}$) specifies the fraction of harvested crop mass removed from the field as economic yield, while the unharvested fraction ($1 - harv_{\text{eff}}$) remains in the soil-plant system:

$$yld_{\text{act}} = yld \cdot harv_{\text{eff}} \qquad \text{5:3.3.4}$$

$$\Delta rsd = yld \cdot \left(1 - harv_{\text{eff}}\right) \qquad \text{5:3.3.5}$$

$$rsd_{\text{surf},i} = rsd_{\text{surf},i-1} + \Delta rsd \qquad \text{5:3.3.6}$$

where $yld_{\text{act}}$ is actual harvested yield ($\text{kg/ha}$), $yld$ is potential harvested crop yield ($\text{kg/ha}$), $harv_{\text{eff}}$ is harvest operation efficiency ($0.0\text{--}1.0$), $\Delta rsd$ is unharvested biomass returned to soil pools ($\text{kg/ha}$), and $rsd_{\text{surf},i}$ is surface residue on day $i$ ($\text{kg/ha}$).

In SWAT+, rather than placing all unharvested grain into surface residue ($rsd_{\text{surf}}$), grain harvest routes unharvested seed directly into the soil active humus pool, tuber harvest adds unharvested roots to below-ground layer residue pools, and biomass harvest (documented in Section 6) returns unharvested stover and grain to surface plant residue. Both grain and tuber harvests also reduce exported yield proportionally for pest stress, with pest losses exported rather than added to residue.

### Source Code Implementation

**Classification: Structural change (`mgt_harvgrain` routes unharvested seed to `hact(1)` and omits `harveff = 0 -> 1` fallback; `mgt_harvtuber` routes unharvested tubers to `rsd(ly)%blg`).**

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

Table 5:3-3: SWAT+ input variables that pertain to actual plant yield.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $HI_{\min}$ (drought minimum harvest index) | `pldb(idp)%wsyf` | [harv\_idx\_ws](../../../../introduction-1/databases/plants.plt/harv_idx_ws.md) in `plants.plt` |
| $HI_{\text{trg}}$ (harvest index override) | `harvop_db(iharvop)%hi_ovr` | [harv\_idx](../../../../introduction-1/management-practices/harv.ops/harv_idx.md) in `harv.ops` |
| $harv_{\text{eff}}$ (harvest efficiency) | `harvop_db(iharvop)%eff` | [harv\_eff](../../../../introduction-1/management-practices/harv.ops/harv_eff.md) in `harv.ops` |

### Related literature

Harvest efficiency partitioning between exported yield and unharvested residue (Equations 5:3.3.4–5:3.3.6) follows Neitsch et al. (2011).

### Changes from SWAT 2009

SWAT+ splits harvests by operation type (`grain`, `tuber`, `biomass`, `residue`, `tree`), routes unharvested grain into active humus `soil1(j)%hact(1)` and unharvested tubers into subsurface layer residue `rsd(ly)%blg`, omits automatic reset of `harveff = 0.` to `1.0` in grain/tuber harvests, and applies `pest_stress` reduction to exported yield.
