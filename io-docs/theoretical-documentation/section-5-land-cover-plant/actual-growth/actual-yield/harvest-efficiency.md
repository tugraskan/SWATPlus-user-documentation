# Harvest Efficiency

The harvest efficiency defines the fraction of yield biomass removed by the harvesting equipment. The remainder of the yield biomass is left in the field.

### Grain and Tuber Harvests

The yield removed is:

$$yld_{\text{act}} = yld \cdot harv_{\text{eff}} \qquad \text{5:3.3.3}$$

where:

- $yld_{\text{act}}$ is the actual yield (kg/ha).
- $yld$ is the biomass available as yield, the seed for grain and the root mass for tubers (kg/ha).
- $harv_{\text{eff}}$ is the efficiency of the harvest operation (0.0–1.0).

The remainder of the yield biomass is:

$$\Delta rsd = yld \cdot \left(1 - harv_{\text{eff}}\right) \qquad \text{5:3.3.4}$$

where:

- $\Delta rsd$ is the biomass left behind (kg/ha).
- $yld$ is the biomass available as yield (kg/ha).
- $harv_{\text{eff}}$ is the efficiency of the harvest operation.

For grain, the remainder goes to the soil organic matter of the top soil layer. For tubers, it goes to the root residue of the soil layers. Losses to pests reduce the yield further and are not returned to the field; see [Harvest Operation](../../../section-6-management-practices/general-management/harvest-operation.md).

An efficiency of zero removes no yield. It is not replaced by 1.0.

### Other Harvest Types

For cutting harvests (biomass), the efficiency is multiplied by the specified harvest index to give the fraction of the plant that is cut, so an efficiency of zero cuts nothing. For residue removal, it sets the fraction of surface residue collected. Both are described under [Harvest Operation](../../../section-6-management-practices/general-management/harvest-operation.md) and [Harvest Index Override](harvest-index-override.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Yield removed | 5:3.3.3 | Same, followed by the pest loss. |
| Biomass left behind | 5:3.3.4 | Same amount, sent to soil pools; see known implementation issues below |

Grain harvest is in [`mgt_harvgrain.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvgrain.f90#L48-L57):

```fortran
      pl_yield = harveff * pl_mass(j)%seed(ipl)

      !! apply pest stress to harvest index - mass lost due to pests - don't add to residue
      pl_yield = (1. - pcom(j)%plcur(ipl)%pest_stress) * pl_yield
      !! add plant carbon for printing
      hpc_d(j)%harv_abgr_c = hpc_d(j)%harv_abgr_c + pl_yield%c

      !! add seed mass from harv efficiency to slow humus pool of soil - to preserve balances
      harveff1 = 1. - harveff
      soil1(j)%hact(1) = harveff1 * pl_mass(j)%seed(ipl) + soil1(j)%hact(1)
```

Tuber harvest is in [`mgt_harvtuber.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvtuber.f90#L45-L58):

```fortran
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
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $yld_{\text{act}}$ | `pl_yield` | Calculated in each harvest routine |
| $yld$ | `pl_mass(j)%seed(ipl)` or `%root(ipl)` | Plant part harvested |
| $harv_{\text{eff}}$ | `harvop_db(iharvop)%eff` | [harv\_eff](../../../../introduction-1/management-practices/harv.ops/harv_eff.md) in `harv.ops` |
| $\Delta rsd$ | `harveff1 * seed`, remaining root mass | Calculated in each harvest routine |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Cut material counted twice:** For cutting harvests, the uncollected share of the yield is added to surface residue after the full yield has already been removed from the plant and counted as harvested ([`mgt_harvbiomass.f90#L111-L114`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L111-L114)), so that share is counted twice (from source reading).

</details>

### Changes from SWAT 2009

- A zero or blank efficiency removes no yield, instead of being treated as 1.0.
- The remainder of a grain or tuber harvest goes to soil pools instead of the surface residue, so SWAT 2009 equation 5:3.3.6 does not apply.
- Efficiency belongs to the harvest type rather than the operation. The SWAT 2009 inputs HI_TARG, HI_OVR, and HARVEFF correspond to [harv\_idx](../../../../introduction-1/management-practices/harv.ops/harv_idx.md) and [harv\_eff](../../../../introduction-1/management-practices/harv.ops/harv_eff.md) in `harv.ops`.

### Related literature

- Neitsch, S.L., Arnold, J.G., Kiniry, J.R., and Williams, J.R. 2011. Soil and Water Assessment Tool Theoretical Documentation, Version 2009. Texas Water Resources Institute Technical Report No. 406, Texas A&M University System. §5:3.3.2, equations 5:3.3.4–5:3.3.6, p. 352. [PDF](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=378)
