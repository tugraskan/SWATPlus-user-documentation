# Tillage

Mechanical tillage incorporates surface residue and redistributes soil constituents through the depth reached by the implement. The mixing depth locates the disturbed soil zone, and the mixing efficiency specifies the fraction of each disturbed layer's pool that enters a common mixed pool. A soil layer partially intersected by the implement contributes in proportion to the fraction of that layer reached:

$$
f_i = E\,\frac{h_i}{H_i}
$$

where:

* $f_i$ is the fraction of soil layer $i$ mixed (dimensionless),
* $E$ is the implement mixing efficiency (dimensionless),
* $h_i$ is the thickness of layer $i$ within the mixing depth (mm), and
* $H_i$ is the full thickness of layer $i$ (mm).

The mixed portions across all affected layers sum into a single mixed pool:

$$
Q_{\text{mix}} = \sum_i f_i\,Q_i
$$

where:

* $Q_{\text{mix}}$ is the total mixed mass of a constituent across the disturbed zone (kg/ha),
* $f_i$ is the fraction of soil layer $i$ mixed (dimensionless), and
* $Q_i$ is the initial mass of the constituent in layer $i$ (kg/ha).

Each affected layer retains its unmixed fraction and receives a share of the mixed pool proportional to its thickness within the mixing depth:

$$
Q'_i = (1 - f_i)\,Q_i + \frac{h_i}{D}\,Q_{\text{mix}}
$$

where:

* $Q'_i$ is the constituent mass in layer $i$ after mixing (kg/ha),
* $f_i$ is the fraction of soil layer $i$ mixed (dimensionless),
* $Q_i$ is the initial mass of the constituent in layer $i$ (kg/ha),
* $h_i$ is the thickness of layer $i$ within the mixing depth (mm),
* $D$ is the tillage mixing depth (mm), and
* $Q_{\text{mix}}$ is the total mixed constituent mass (kg/ha).

When the modeled layers span the full mixing depth, the redistribution weights $h_i / D$ sum to one. To illustrate this redistribution, consider a soil profile with the following initial nitrate distribution (replaces legacy Table image):

| Layer | Depth (mm) | Initial nitrate (kg/ha) |
| --- | --- | --- |
| Surface layer | 0–10 | 50 |
| 1 | 10–100 | 25 |
| 2 | 100–400 | 20 |
| 3 | 400–1050 | 10 |
| 4 | 1050–2000 | 10 |

Tilling this profile with a field cultivator to a depth of 100 mm at 30% mixing efficiency redistributes nitrate in the surface layer and layer 1 as follows (replaces legacy Table image):

| Layer | Depth (mm) | Initial nitrate (kg/ha) | Unmixed (70%, kg/ha) | Mixed (30%, kg/ha) | Redistribution of mixed pool (kg/ha) | Final nitrate (kg/ha) |
| --- | --- | --- | --- | --- | --- | --- |
| Surface layer | 0–10 | 50 | 35.0 | 15.0 | $22.5 \times 10/100 = 2.25$ | 37.25 |
| 1 | 10–100 | 25 | 17.5 | 7.5 | $22.5 \times 90/100 = 20.25$ | 37.75 |
| 2 | 100–400 | 20 | 20.0 | — | — | 20.00 |
| 3 | 400–1050 | 10 | 10.0 | — | — | 10.00 |
| 4 | 1050–2000 | 10 | 10.0 | — | — | 10.00 |
| **Total mixed** | — | — | — | **22.5** | — | — |

Surface residue begins in a separate aboveground pool, and tillage incorporates part of it into soil-layer residue where it can decompose. [Biological mixing](biological-mixing.md) redistributes material between mechanical tillage operations. Curve number adjustments are handled by separate operations rather than inside tillage.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Layer mixed fraction $f_i$ | Unnumbered | Direct in [`mgt_newtillmix_cswat0.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L131-L150) and [`mgt_newtillmix_cswat1.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L135-L158); positive `dtil < 10.` is raised to `11.` mm. |
| Mixed pool $Q_{\text{mix}}$ | Unnumbered | Direct for mineral N/P, organic matter, water, and texture in [`mgt_newtillmix_cswat0.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L152-L186) and [`mgt_newtillmix_cswat1.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L160-L182); residue and pesticide pooling contain defects noted below. |
| Layer redistribution $Q'_i$ | Unnumbered | Direct for mineral and total organic pools in [`mgt_newtillmix_cswat0.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L194-L197) and [`mgt_newtillmix_cswat1.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L207-L209); weights sum `< 1` if `dtil` exceeds the profile bottom. |

#### Dispatch and mixing routines

[`till_parm_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/till_parm_read.f90#L46-L54) reads implement records from `tillage.til`, and both [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L343-L350) and [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L430-L441) call `mgt_newtillmix_cswat1` when `bsn_cc%cswat == 2` and `mgt_newtillmix_cswat0` otherwise (calling `mgt_tillfactor` only in `cswat == 2` at [`mgt_newtillmix_cswat1.f90#L250`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L250)). Neither dispatcher modifies `cn2`; separate curve number updates execute under `cnup`. Wet/ponded mixing during puddling is documented in [Paddy Irrigation, Puddling and Weirs](../paddy-operations.md).

[`mgt_newtillmix_cswat0.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L131-L150)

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

[`mgt_newtillmix_cswat1.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L204-L209)

```fortran
          frac_non_mixed = sol_msn(l) / sol_mass(l)
          frac_mixed = 1. - frac_non_mixed

          soil1(jj)%mn(l) = frac_non_mixed * soil1(jj)%mn(l) + frac_dep(l) * mix_mn
          soil1(jj)%mp(l) = frac_non_mixed * soil1(jj)%mp(l) + frac_dep(l) * mix_mp
          soil1(jj)%tot(l) = frac_non_mixed * soil1(jj)%tot(l) + frac_dep(l) * mix_org%tot
```

Both routines share several implementation caveats and suspected defects logged in [Model issues](../../../../../MODEL_ISSUES.md):

* **Residue balance:** In [`mgt_newtillmix_cswat0.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L165-L167) and [`#L200-L208`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L200-L208), the first loop pools surface `abg_rsd` into `mix_org%rsd%abg` and the second loop incorporates surface residue again while subtracting only the second transfer. In [`mgt_newtillmix_cswat1.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L191-L198) and [`#L212-L219`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L212-L219), soil residue is pooled using `frac_dep(l) * emix` while deducted with `frac_non_mixed`, and surface residue is pooled from its initial value while deducted sequentially from the shrinking surface pool.
* **Pesticides:** In `mgt_newtillmix_cswat0`, `csmix%pest(:)` is cleared inside the layer loop ([`#L170-L175`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L170-L175)) and local `npmx` remains `0` (`#L47`), skipping the writeback loop ([`#L234-L236`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L234-L236)). In `mgt_newtillmix_cswat1`, `csmix%pest` is accumulated without a per-event reset ([`#L185-L188`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L185-L188), [`#L245-L247`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L245-L247)).
* **Other pools and soil properties:** Both routines compute `sol_mass(l)` using layer-1 bulk density `soil(jj)%phys(1)%bd` (`cswat0` [`#L125-L127`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L125-L127), `cswat1` [`#L125-L128`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L125-L128)); leave pathogen blocks empty (`cswat0` [`#L119-L121`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L119-L121), `cswat1` [`#L115-L117`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L115-L117)) with no salt redistribution; and comment out bulk-density updates (`cswat0` [`#L231`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L231), `cswat1` [`#L242`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L242)).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $f_i$ | `frac_mixed` (`sol_msm(l) / sol_mass(l)`) | Computed in [`mgt_newtillmix_cswat0.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L150) / [`mgt_newtillmix_cswat1.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L158) |
| $E$ | `emix` (`tilldb(idtill)%effmix`) | [mix_eff](../../../../introduction-1/databases/tillage.til/mix_eff.md) in `tillage.til` |
| $h_i$ | `thick` (full layer) or `dtil - phys(l-1)%d` (partial) | Intersected layer thickness (`soil(jj)%phys`) |
| $H_i$ | `soil(jj)%phys(l)%thick` | Full soil layer thickness (mm) |
| $Q_{\text{mix}}$ | `mix_mn`, `mix_mp`, `mix_org%tot`, etc. | Accumulated mixed constituent pool across disturbed layers |
| $Q_i$, $Q'_i$ | `soil1(jj)%mn(l)`, `%mp(l)`, `%tot(l)`, etc. | Layer constituent mass before and after redistribution |
| $D$ | `dtil` (`tilldb(idtill)%deptil`, raised to `11.` if `0 < dtil < 10.`) | [mix_dp](../../../../introduction-1/databases/tillage.til/mix_dp.md) in `tillage.til` |

### Changes from SWAT 2009

* Splits tillage mixing into separate routines depending on the soil carbon modeling option (standard vs. coupled carbon–nitrogen cycling), and adds wet mixing for puddled paddy soils.
* Moves moisture-condition-II curve number updates into separate operations instead of optional tillage-line inputs.
* Omits active bacterial incorporation and bulk-density updates from the mechanical tillage mixers.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:1.6, pp. 360–361. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=387)
