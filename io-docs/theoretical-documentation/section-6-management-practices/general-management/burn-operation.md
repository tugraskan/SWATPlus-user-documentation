# Burn Operation

Fire removes plants, surface residue, and part of the organic matter in the topsoil. It also leaves the soil less protected, so more rain runs off. A burn operation represents both effects in a hydrologic response unit (HRU). The user sets when the burn takes place, the fraction burned, and the change in the curve number.

#### Material Burned

The same fraction is burned from three materials: humus in the top 10 mm of soil, residue on the surface, and living plants above the ground. For each of them:

$$
X_{b} = f_{b}\,X
$$

where:

* $X_{b}$ is the amount burned (kg/ha of dry matter, carbon, nitrogen, or phosphorus),
* $f_{b}$ is the fraction burned (dimensionless), and
* $X$ is the amount before the burn (kg/ha of dry matter, carbon, nitrogen, or phosphorus).

Roots do not burn. The carbon and nitrogen in the burned material leave the field. Phosphorus is not lost as a gas, so the phosphorus from burned humus and residue returns to the soil:

$$
P_{r} = f_{b}\,(P_{h} + P_{s})
$$

where:

* $P_{r}$ is the phosphorus returned to the passive humus of the top 10 mm of soil (kg P/ha),
* $f_{b}$ is the fraction burned (dimensionless),
* $P_{h}$ is the phosphorus in the humus of the top 10 mm of soil before the burn (kg P/ha), and
* $P_{s}$ is the phosphorus in the surface residue before the burn (kg P/ha).

#### Runoff

The burn raises the curve number, which increases surface runoff:

$$
CN_{\text{new}} = CN_{\text{old}} + \Delta CN
$$

where:

* $CN_{\text{new}}$ is the curve number for average soil moisture after the burn (dimensionless),
* $CN_{\text{old}}$ is the curve number for average soil moisture before the burn (dimensionless), and
* $\Delta CN$ is the change caused by the burn (dimensionless).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Material burned | Unnumbered | Direct for [humus](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L45-L47) and for [residue and plants](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L52-L66); see known implementation issues below |
| Phosphorus returned | Unnumbered | [Direct](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L72-L73); see known implementation issues below |
| Curve number | Unnumbered | [Direct](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L33-L38), with an upper limit of 98 |

**Starting a burn.** In [management.sch](../../../introduction-1/landuse-and-management/management.sch/README.md), `burn` starts a burn by date or heat units. In [lum.dtl](../../../introduction-1/decision-tables/lum.dtl/README.md), the `burn` action starts one when conditions are met, up to the [number of times per year](../../../introduction-1/decision-tables/lum.dtl/const2.md) set in the table. Both use a type of burn from [fire.ops](../../../introduction-1/management-practices/fire.ops/README.md).

**Curve number.** The change is permanent and each burn adds to the last one. The curve number does not recover with time. To lower it again, add an operation that changes the curve number to the schedule or decision table. [`pl_burnop.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L33-L38):

```fortran
      !!update curve number
      cnop = cn2(j) + fire_db(iburn)%cn2_upd
      if (cnop > 98.0) then
        cnop = 98.0
      end if
      call curno(cnop, j)
```

**Humus.** [`pl_burnop.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L45-L49):

```fortran
      pl_burn = fire_db(iburn)%fr_burn * (soil1(j)%hs(1) + soil1(j)%hp(1))
      soil1(j)%hs(1) = (1. - fire_db(iburn)%fr_burn) * soil1(j)%hs(1)
      soil1(j)%hp(1) = (1. - fire_db(iburn)%fr_burn) * soil1(j)%hp(1)
      burn_p = burn_p + pl_burn%p                          ! + humus P
      hsc_d(j)%emit_c = hsc_d(j)%emit_c + pl_burn%c        ! burned humus C -> soil carbon emission
```

**Residue, plants, and phosphorus.** Burned carbon is added up separately for soil, residue, and plants. Burned nitrogen is not listed in any output. [`pl_burnop.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L52-L73):

```fortran
      do ipl = 1, pcom(j)%npl

        !! burn this plant's surface residue; C -> residue emission, P returns to humus
        pl_burn = fire_db(iburn)%fr_burn * pl_mass(j)%abg_rsd(ipl)
        pl_mass(j)%abg_rsd(ipl) = pl_mass(j)%abg_rsd(ipl) - pl_burn
        pl_mass(j)%abg_rsd_tot = pl_mass(j)%abg_rsd_tot - pl_burn      ! decrement total by burned (was: overwrite with one plant)
        hrc_d(j)%emit_c = hrc_d(j)%emit_c + pl_burn%c          ! burned residue C -> residue carbon emission
        burn_p = burn_p + pl_burn%p                            ! + surface residue P

        !! burn all above ground plant components
        pl_burn = fire_db(iburn)%fr_burn * pl_mass(j)%ab_gr(ipl)
        pl_mass(j)%ab_gr(ipl) = (1. - fire_db(iburn)%fr_burn) * pl_mass(j)%ab_gr(ipl)
        pl_mass(j)%stem(ipl) = (1. - fire_db(iburn)%fr_burn) * pl_mass(j)%stem(ipl)
        pl_mass(j)%leaf(ipl) = (1. - fire_db(iburn)%fr_burn) * pl_mass(j)%leaf(ipl)
        pl_mass(j)%seed(ipl) = (1. - fire_db(iburn)%fr_burn) * pl_mass(j)%seed(ipl)
        !! burned above-ground plant C -> plant carbon emission
        hpc_d(j)%emit_c = hpc_d(j)%emit_c + pl_burn%c

      end do     ! npl loop

      !! return all burned (non-volatilized) P to the stable humus P pool - single update point
      soil1(j)%hp(1)%p = soil1(j)%hp(1)%p + burn_p
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $X$ | `soil1(j)%hs(1) + soil1(j)%hp(1)`, `pl_mass(j)%abg_rsd(ipl)`, or `pl_mass(j)%ab_gr(ipl)` | Humus, surface residue, and living plants above the ground |
| $X_{b}$ | `pl_burn` | Calculated |
| $f_{b}$ | `fire_db(iburn)%fr_burn` | [frac_burn](../../../introduction-1/management-practices/fire.ops/frac_burn.md) |
| $P_{r}$ | `burn_p` | Calculated |
| $P_{h}$ | `soil1(j)%hs(1)%p + soil1(j)%hp(1)%p` | Phosphorus in slow and passive humus |
| $P_{s}$ | `pl_mass(j)%abg_rsd(ipl)%p`, added up for all plants | Phosphorus in surface residue |
| $CN_{\text{old}}$ | `cn2(j)` | Current curve number |
| $CN_{\text{new}}$ | `cnop` | Calculated |
| $\Delta CN$ | `fire_db(iburn)%cn2_upd` | [chg_cn2](../../../introduction-1/management-practices/fire.ops/chg_cn2.md) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (5)</summary>

* **Plant total and leaf area:** The burn reduces the [plant parts above the ground](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L61-L66), but not the total plant mass or the leaf area. The burned mass, nitrogen, and phosphorus still count as part of the plant, and it keeps growing with all of its leaves. In a test, the reported plant mass stayed at 6365 kg/ha after everything above the ground had burned (confirmed by run).
* **Static carbon:** With the static carbon option, organic matter is kept in [other pools](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_nutcarb_init.f90#L127-L144), so no humus burns. The phosphorus from residue is added to a pool that [mineralization](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nminrl.f90#L130-L142) does not use, so plants cannot take it up again (confirmed by run).
* **Phosphorus in living plants:** The phosphorus in burned plants is [not returned](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L61-L68) to the soil (confirmed by run).
* **Decision table with several plants:** The action calls the burn from [a loop over the plants](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1269-L1271), and the burn changes the counter of that loop. The result depends on the compiler used to build SWAT+. Tests gave one burn with GNU Fortran and Intel ifx, but one burn for each plant with LLVM Flang. A debug build with GNU Fortran stops with an error (confirmed in a small test program).
* **Unknown burn name:** A name that is not in [fire.ops](../../../introduction-1/management-practices/fire.ops/README.md) is [not reported](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L167-L173), and nothing burns (from source reading).

</details>

### Changes from SWAT 2009

* The SWAT 2009 report lists fire as an operation that can be scheduled, but gives no equations for it.
* Decision tables can start a burn when conditions are met.
* The burn is applied to every plant growing in the HRU.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 6, Chapter 1, p. 355. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=382)
