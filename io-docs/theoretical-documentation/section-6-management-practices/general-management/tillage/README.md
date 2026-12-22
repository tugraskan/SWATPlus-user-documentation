# Tillage

Mechanical tillage incorporates surface residue and redistributes soil constituents through the depth reached by the implement. The mixing depth locates the disturbed soil. The mixing efficiency specifies the fraction of each disturbed portion that enters a common pool. A layer cut by the implement contributes in proportion to the part of that layer reached.

$$
f_i = E\,\frac{h_i}{H_i} \qquad \text{6:1.6.1}
$$

where:

- $f_i$ is the dimensionless fraction of layer $i$ mixed.
- $E$ is the dimensionless implement mixing efficiency.
- $h_i$ is the thickness of layer $i$ within the mixing depth (mm).
- $H_i$ is its full thickness (mm).

The mixed portions of all layers form one pool:

$$
Q_{\text{mix}} = \sum_i f_i Q_i \qquad \text{6:1.6.2}
$$

where:

- $Q_{\text{mix}}$ is the total mixed mass of a constituent (kg/ha), $i$ indexes the soil layers.
- $f_i$ is the dimensionless fraction of layer $i$ mixed.
- $Q_i$ is its initial mass in layer $i$ (kg/ha).

Each layer keeps its unmixed share and receives part of the pool in proportion to its depth:

$$
Q'_i = (1-f_i)Q_i + \frac{h_i}{D}Q_{\text{mix}} \qquad \text{6:1.6.3}
$$

where:

- $Q'_i$ is the constituent mass after mixing in layer $i$ (kg/ha).
- $f_i$ is the dimensionless fraction of layer $i$ mixed.
- $Q_i$ is its initial mass in layer $i$ (kg/ha).
- $h_i$ is the thickness of layer $i$ within the mixing depth (mm).
- $D$ is the mixing depth (mm).
- $Q_{\text{mix}}$ is the total mixed mass of a constituent (kg/ha), $i$ indexes the soil layers.

For example, a cultivator reaching 100 mm at 30% efficiency mixes 15 kg N/ha from a 0–10 mm layer containing 50 kg N/ha of nitrate and 7.5 kg N/ha from a 10–100 mm layer containing 25 kg N/ha. The two layers receive 10% and 90% of the pooled 22.5 kg N/ha, leaving 37.25 and 37.75 kg N/ha, respectively. When the layers span the full mixing depth, the redistribution weights sum to one.

Surface residue starts as a separate pool. Tillage moves material from that pool into soil-layer residue, where it becomes available for decomposition. [Biological mixing](biological-mixing.md) can redistribute material between mechanical disturbances.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:1.6.1 Fraction of a layer mixed | $f_i = E\,\frac{h_i}{H_i}$ | **Direct**. [mgt_newtillmix_cswat0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L131-L150) and [mgt_newtillmix_cswat1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L135-L158) use the full or intersected thickness. |
| 6:1.6.2 Mixed pool | $Q_{\text{mix}} = \sum_i f_i Q_i$ | **Direct**. [mgt_newtillmix_cswat0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L149-L162) and [mgt_newtillmix_cswat1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L157-L182) pool soil water and mineral and organic constituents. Texture percentages first become masses. |
| 6:1.6.3 Redistribution to layers | $Q'_i = (1-f_i)Q_i + \frac{h_i}{D}Q_{\text{mix}}$ | **Direct**. [mgt_newtillmix_cswat0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L189-L197) and [mgt_newtillmix_cswat1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L202-L209) use the unmixed fraction plus the share of the mixed pool for mineral and total organic pools. The implement depth is used as the denominator even when it exceeds the modeled profile, making the receiving weights sum to less than one in that case. |
| Surface and soil residue | Not an equation | **Modified**. [mgt_newtillmix_cswat0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L164-L167), [mgt_newtillmix_cswat0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L199-L208) and [mgt_newtillmix_cswat1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L190-L219) incorporate surface material with the suspected mass-balance issues above. |
| Pesticides | Not an equation | **Modified**. The standard mixer resets the pesticide pool in each layer and its writeback loop has `npmx` initialized to zero and never assigned. The carbon-specific mixer uses the active pesticide count, but accumulates into shared `csmix` without clearing it for each operation, a suspected bug. [mgt_newtillmix_cswat0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L47-L47), [mgt_newtillmix_cswat0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L169-L175), [mgt_newtillmix_cswat0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L233-L236), [pesticide_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pesticide_init.f90#L35-L35), [mgt_newtillmix_cswat1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L184-L188) and [mgt_newtillmix_cswat1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L244-L247) |
| Bacteria, pathogens and salts | Not an equation | **Not implemented**. The pathogen blocks in [mgt_newtillmix_cswat0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L118-L121) and [mgt_newtillmix_cswat1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L114-L117) contain no assignments. The soil writeback updates the pools described above, with no salt or bacterial redistribution. |
| Bulk density and direct hydraulic or curve-number adjustment | Not an equation | **Not implemented**. [mgt_newtillmix_cswat0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L221-L235) and [mgt_newtillmix_cswat1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L232-L246) update texture and water storage, with inactive bulk-density assignments. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L343-L350) calls only the mixer. |
| Shallow mixing depth | Not an equation | **Code-only safeguard**. Both mixers change a positive eligible depth below 10 mm to 11 mm, which can exceed a shallow profile. [mgt_newtillmix_cswat0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L123-L132) and [mgt_newtillmix_cswat1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L120-L136) |
| Ponded-soil mixing during puddling | Not an equation | **Modified**. With more than 1 mm of ponded water, puddling selects the wet mixer. That routine uses the combined soil and ponded depth for selected N and P pools and mixes soil pesticides. It clears the added water-column nutrient masses before calculating the final distribution. It also redistributes soluble P using the active soil P pool, while redistributing labile soil P separately. Both are suspected bugs. The puddling dispatch separately updates the wet hydraulic conductivity when its input is positive. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L589-L616), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L971-L991), [mgt_newtillmix_wet.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L66-L92), [mgt_newtillmix_wet.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L116-L127), [mgt_newtillmix_wet.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L137-L142) and [mgt_newtillmix_wet.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L169-L204) |

#### Inputs used in tillage

- Tillage implement parameters: `till_db` (`effmix`, `deptil`). Input: [name_tilldb](../../../../introduction-1/databases/tillage.til/name_tilldb.md), [mix_eff](../../../../introduction-1/databases/tillage.til/mix_eff.md), [mix_dp](../../../../introduction-1/databases/tillage.til/mix_dp.md)
- Scheduled and conditional tillage triggers: `sched` (`TILL`), `dtbl_lum` tillage action. Input: [management.sch](../../../../introduction-1/landuse-and-management/management.sch/README.md), [lum.dtl](../../../../introduction-1/decision-tables/lum.dtl/README.md)
- Soil carbon mode and tillage decomposition option: `bsn_cc%carbon`, `bsn_cc%idc_till`. Input: [carbon](../../../../introduction-1/basin-1/codes.bsn/carbon.md), [idc_till](../../../../introduction-1/basin-1/codes.bsn/idc_till.md)
- Tillage disturbance and settling coefficients: `tillmix_a`, `tillmix_b`, `tillmix_c`, `till_consf`. Input: [tillmix_a](../../../../introduction-1/carbon/carbon.bsn/tillmix_a.md), [tillmix_b](../../../../introduction-1/carbon/carbon.bsn/tillmix_b.md), [tillmix_c](../../../../introduction-1/carbon/carbon.bsn/tillmix_c.md), [till_consf](../../../../introduction-1/carbon/carbon.bsn/till_consf.md)

#### Routing and soil pools

[till_parm_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/till_parm_read.f90#L46-L54) reads the implement records. [mgt_operatn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L42-L61) and [mgt_operatn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L64-L79) handle the schedule triggers. [read_mgtops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L86-L92) and [dtbl_lum_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dtbl_lum_read.f90#L130-L136) look up the named implement. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L343-L350) and [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L430-L441) use the carbon-specific mixer when carbon mode is 2 and the standard mixer otherwise. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L453-L458) updates the moisture-condition-II runoff curve number through a separate CNUP operation. Neither tillage dispatch changes that curve number.

Both routines pool mineral N and P and redistribute organic matter pools including C, N and P. They also update stored soil water, texture and, for mechanical tillage, rock fraction. Bulk-density updates are commented out and saturated hydraulic conductivity is not recalculated by these mixers. [mgt_newtillmix_cswat0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L149-L162), [mgt_newtillmix_cswat0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L210-L235), [mgt_newtillmix_cswat1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L157-L182) and [mgt_newtillmix_cswat1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L221-L246)

The carbon-specific mixer computes mixed soil mass and uses the share of total tillage depth to allocate the mixed pool. [mgt_newtillmix_cswat1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L143-L146)

```fortran
            soil1(jj)%emix(l) = emix * ((dtil - soil(jj)%phys(l-1)%d) / soil(jj)%phys(l)%thick)
            sol_msm(l) = emix * sol_mass(l) * ((dtil - soil(jj)%phys(l-1)%d) / soil(jj)%phys(l)%thick)
            sol_msn(l) =  sol_mass(l) - sol_msm(l)
            frac_dep(l) = (dtil - soil(jj)%phys(l-1)%d) / dtil
```

The standard mixer uses the same depth weights for mineral nutrients. Its soil residue collection uses the surface residue pool rather than the soil-layer residue pool, then adds another surface-residue transfer while deducting only the latter from the surface. The carbon-specific mixer weights the soil-residue contribution by redistribution weight times efficiency, while withdrawing soil residue by the disturbed fraction. It also pools surface residue from its initial value, then deducts the layer increments sequentially from the shrinking surface pool. These mismatched terms can break the residue mass balance and are suspected bugs in the current SWAT+ source. [mgt_newtillmix_cswat0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L160-L167), [mgt_newtillmix_cswat0.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L189-L208), [mgt_newtillmix_cswat1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L190-L219)

Once incorporated residue reaches an unfrozen soil layer, the carbon routine transfers the above- and below-ground components to metabolic and structural litter pools. It uses the lignin-to-N ratio to determine the partition, keeping the lignin portion within the structural fraction. The disturbance factor can also affect decomposition when the basin selects tillage factor option 3. [cbn_rsd_transfer.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_rsd_transfer.f90#L66-L81), [cbn_rsd_transfer.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_rsd_transfer.f90#L99-L111), [mgt_newtillmix_cswat1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L245-L250), [mgt_tillfactor.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_tillfactor.f90#L59-L110) and [cbn_zhang2.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_zhang2.f90#L395-L398)

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $E$ | `tilldb(idtill)%effmix`, passed as `emix` | [mix\_eff](../../../../introduction-1/databases/tillage.til/mix_eff.md) in `tillage.til` |
| $D$ (mm) | `tilldb(idtill)%deptil`, held in `dtil` | [mix\_dp](../../../../introduction-1/databases/tillage.til/mix_dp.md) in `tillage.til` |
| $h_i$, $H_i$ (mm) | Intersected depth and `soil(jj)%phys(l)%thick` | Evaluated layer by layer in the mixers |
| $f_i$ | `frac_mixed` | Mixing efficiency times the share of the layer reached |
| $Q_i$, $Q'_i$ (kg/ha) | `soil1(jj)%mn(l)`, `%mp(l)`, and organic pools | Updated in place |
| $Q_{\text{mix}}$ (kg/ha) | `mix_mn`, `mix_mp`, `mix_org` | Pooled totals |

### Changes from SWAT 2009

SWAT 2009 described a common depth-weighted calculation for residue, nutrients, pesticides and bacteria, with mortality for bacteria mixed below the surface. It also allowed a curve-number override within a tillage operation. The core layer calculation carries over for the nutrient pools listed above. In this SWAT+ revision, residue and pesticide handling depends on the carbon mode, pathogen incorporation is inactive, and curve-number adjustment has a separate operation. Puddling can select a separate mixer for ponded soils.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:1.6. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
