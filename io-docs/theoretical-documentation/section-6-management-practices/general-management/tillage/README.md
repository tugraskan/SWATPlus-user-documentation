# Tillage

The tillage operation redistributes residue, nutrients, and pesticides in the soil profile. Two properties of the implement control the result: the depth it reaches, and its mixing efficiency, which is the fraction of the material within that depth that is mixed.

All soil constituents are treated in the same way. The mixed part of each layer goes into a common pool, which is then spread evenly over the mixing depth. A layer that is only partly within the mixing depth contributes in proportion to the part that is reached:

$$
f_i = E\,\frac{h_i}{H_i}
$$

where:

* $f_i$ is the fraction of soil layer $i$ that is mixed (dimensionless),
* $E$ is the mixing efficiency of the implement (dimensionless),
* $h_i$ is the thickness of layer $i$ within the mixing depth (mm), and
* $H_i$ is the full thickness of layer $i$ (mm).

The mixed parts of all layers are added together:

$$
Q_{\text{mix}} = \sum_i f_i\,Q_i
$$

where:

* $Q_{\text{mix}}$ is the total mass of a constituent that is mixed (kg/ha),
* $f_i$ is the fraction of soil layer $i$ that is mixed (dimensionless), and
* $Q_i$ is the mass of the constituent in layer $i$ before tillage (kg/ha).

Each layer keeps its unmixed part and receives a share of the mixed pool in proportion to its thickness:

$$
Q'_i = (1 - f_i)\,Q_i + \frac{h_i}{D}\,Q_{\text{mix}}
$$

where:

* $Q'_i$ is the mass of the constituent in layer $i$ after tillage (kg/ha),
* $f_i$ is the fraction of soil layer $i$ that is mixed (dimensionless),
* $Q_i$ is the mass of the constituent in layer $i$ before tillage (kg/ha),
* $h_i$ is the thickness of layer $i$ within the mixing depth (mm),
* $D$ is the mixing depth (mm), and
* $Q_{\text{mix}}$ is the total mass of the constituent that is mixed (kg/ha).

To illustrate, assume a soil profile with the following distribution of nitrate:

| Layer | Depth (mm) | Nitrate (kg/ha) |
| --- | --- | --- |
| Surface layer | 0–10 | 50 |
| 1 | 10–100 | 25 |
| 2 | 100–400 | 20 |
| 3 | 400–1050 | 10 |
| 4 | 1050–2000 | 10 |

A field cultivator mixes the soil to a depth of 100 mm with an efficiency of 30 percent. Only the nitrate in the surface layer and layer 1 is redistributed:

| Layer | Depth (mm) | Initial nitrate (kg/ha) | Unmixed, 70% (kg/ha) | Mixed, 30% (kg/ha) | Share of mixed nitrate (kg/ha) | Final nitrate (kg/ha) |
| --- | --- | --- | --- | --- | --- | --- |
| Surface layer | 0–10 | 50 | 35 | 15 | $22.5 \times 10/100 = 2.25$ | 37.25 |
| 1 | 10–100 | 25 | 17.5 | 7.5 | $22.5 \times 90/100 = 20.25$ | 37.75 |
| 2 | 100–400 | 20 | 20 | — | — | 20 |
| 3 | 400–1050 | 10 | 10 | — | — | 10 |
| 4 | 1050–2000 | 10 | 10 | — | — | 10 |
| Total mixed | | | | 22.5 | | |

Residue on the soil surface is worked into the soil in the same way. The mixing efficiency gives the fraction that is buried, and the buried residue is spread over the mixing depth.

[Biological mixing](biological-mixing.md) redistributes material between tillage operations. Tillage can also speed up the decay of organic matter; see [Environmental and Tillage Factors](../../../section-3-nutrients-pesticides/carbon/environmental-and-tillage-factors.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Fraction of a layer that is mixed | Unnumbered | Direct in [`mgt_newtillmix_cswat0.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L131-L150) |
| Total mass that is mixed | Unnumbered | Direct for nutrients in [`mgt_newtillmix_cswat0.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L160-L162); see known implementation issues below for residue and pesticides |
| Mass in a layer after tillage | Unnumbered | Direct for nutrients in [`mgt_newtillmix_cswat1.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L204-L209); see known implementation issues below for residue and pesticides |

**Starting a tillage operation.** A `till` operation in [management.sch](../../../../introduction-1/landuse-and-management/management.sch/README.md) or a `till` action in [lum.dtl](../../../../introduction-1/decision-tables/lum.dtl/README.md) names an implement in [tillage.til](../../../../introduction-1/databases/tillage.til/README.md).

**Two versions.** The [carbon](../../../../introduction-1/basin-1/codes.bsn/carbon.md) setting [selects the routine](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L343-L350): `mgt_newtillmix_cswat1` for the five-pool carbon model and `mgt_newtillmix_cswat0` otherwise. The equations are the same in both. Mixing in ponded fields is described under [Paddy Irrigation, Puddling and Weirs](../paddy-operations.md).

**Layer fractions.** A mixing depth above zero but below 10 mm is raised to 11 mm. [`mgt_newtillmix_cswat0.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L131-L150):

```fortran
        if (dtil < 10.0) dtil = 11.0
        do l = 1, soil(jj)%nly
          if (soil(jj)%phys(l)%d <= dtil) then
            !! msm = mass of soil mixed for the layer
            !! msn = mass of soil not mixed for the layer
            sol_msm(l) = emix * sol_mass(l)
            sol_msn(l) = sol_mass(l) - sol_msm(l)
            frac_dep(l) = soil(jj)%phys(l)%thick / dtil
          else if (soil(jj)%phys(l)%d > dtil .and. soil(jj)%phys(l-1)%d < dtil) then
            sol_msm(l) = emix * sol_mass(l) * (dtil - soil(jj)%phys(l-1)%d) / soil(jj)%phys(l)%thick
            sol_msn(l) =  sol_mass(l) - sol_msm(l)
            frac_dep(l) = (dtil - soil(jj)%phys(l-1)%d) / dtil
          else
            sol_msm(l) = 0.
            sol_msn(l) = sol_mass(l)
            frac_dep(l) = 0.
          end if

          !! calculate the mass each mixed element
          frac_mixed = sol_msm(l) / sol_mass(l)
```

**Mixed pool.** [`mgt_newtillmix_cswat0.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L160-L162):

```fortran
          mix_mn = mix_mn + frac_mixed * soil1(jj)%mn(l)
          mix_mp = mix_mp + frac_mixed * soil1(jj)%mp(l)
          mix_org%tot = mix_org%tot + frac_mixed * soil1(jj)%tot(l)
```

**Layers after tillage.** [`mgt_newtillmix_cswat1.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L204-L209):

```fortran
          frac_non_mixed = sol_msn(l) / sol_mass(l)
          frac_mixed = 1. - frac_non_mixed

          soil1(jj)%mn(l) = frac_non_mixed * soil1(jj)%mn(l) + frac_dep(l) * mix_mn
          soil1(jj)%mp(l) = frac_non_mixed * soil1(jj)%mp(l) + frac_dep(l) * mix_mp
          soil1(jj)%tot(l) = frac_non_mixed * soil1(jj)%tot(l) + frac_dep(l) * mix_org%tot
```

Soil water, sand, silt, clay, and rock are [mixed in the same way](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L221-L230). Bulk density is not changed.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $f_i$ | `frac_mixed` | Calculated |
| $E$ | `tilldb(idtill)%effmix` | [mix_eff](../../../../introduction-1/databases/tillage.til/mix_eff.md) |
| $h_i$ | `soil(jj)%phys(l)%thick`, or `dtil - soil(jj)%phys(l-1)%d` for a partly mixed layer | Soil layer depths and mixing depth |
| $H_i$ | `soil(jj)%phys(l)%thick` | Soil layer depths |
| $D$ | `tilldb(idtill)%deptil` | [mix_dp](../../../../introduction-1/databases/tillage.til/mix_dp.md) |
| $Q_{\text{mix}}$ | `mix_mn`, `mix_mp`, `mix_org%tot` | Calculated |
| $Q_i$, $Q'_i$ | `soil1(jj)%mn(l)`, `%mp(l)`, `%tot(l)` | Before and after tillage |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (7)</summary>

* **Residue created by tillage, static soil carbon:** Surface residue is added to the soil twice but removed from the surface once. It is [pooled for every mixed layer](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L164-L167) and then [added again](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L200-L208). The pool should hold the residue already in the soil, which is lost in the mixed fraction instead. In the field cultivator example above, 4000 kg/ha of surface residue becomes 6400 kg/ha in total, with the nitrogen and phosphorus it contains (from source reading and a calculation).
* **Residue balance, five-pool carbon model:** Residue is [pooled](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L190-L198) and [removed](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L211-L219) with different fractions. For the same example, the 4000 kg/ha becomes 4032 kg/ha, and some of the residue already in the soil is lost. The error grows with mixing efficiency (from source reading and a calculation).
* **Pesticides, static soil carbon:** Tillage does not move pesticides. The step that returns them to the layers runs over [zero pesticides](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L233-L236), because their number is never set (from source reading).
* **Pesticides, five-pool carbon model:** The pesticide pool is [not cleared](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L184-L188) between operations. Mass from earlier tillage, also in other HRUs, is added to the soil again (from source reading).
* **Implement deeper than the soil:** The shares are based on the full mixing depth, so part of the mixed mass is lost when the soil profile is shallower than the [mixing depth](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L133-L147) (from source reading).
* **Bacteria and salts:** They are not mixed. The [bacteria step](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L118-L121) is empty (from source reading).
* **Decay after tillage in a partly mixed layer:** With the five-pool carbon model, the increase in decay is multiplied by the [part of the layer that was not reached](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_tillfactor.f90#L46-L48) instead of the part that was (from source reading).

</details>

### Changes from SWAT 2009

* The curve number is changed by a separate operation.
* Soil water and texture are mixed along with the constituents.
* Tillage of ponded rice fields has its own calculation.

The tillage inputs of SWAT 2009 (Table 6:1-6) correspond to these SWAT+ inputs. [Biological Mixing](biological-mixing.md) covers its own input.

| SWAT 2009 input | SWAT+ input |
| --- | --- |
| MONTH/DAY or HUSC | [mon](../../../../introduction-1/landuse-and-management/management.sch/mon.md) and [day](../../../../introduction-1/landuse-and-management/management.sch/day.md), or [hu_sch](../../../../introduction-1/landuse-and-management/management.sch/hu_sch.md) |
| MGT_OP = 6 | [op_typ](../../../../introduction-1/landuse-and-management/management.sch/op_typ.md) `till`, or decision-table action `till` |
| TILLAGE_ID | [op_data1](../../../../introduction-1/landuse-and-management/management.sch/op_data1.md) |
| CNOP | Separate operation: [op_typ](../../../../introduction-1/landuse-and-management/management.sch/op_typ.md) `cnup`, or action `cn_update` |
| EFFMIX | [mix_eff](../../../../introduction-1/databases/tillage.til/mix_eff.md) |
| DEPTIL | [mix_dp](../../../../introduction-1/databases/tillage.til/mix_dp.md) |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 6:1.6, Table 6:1-6, pp. 360–362. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=387)
