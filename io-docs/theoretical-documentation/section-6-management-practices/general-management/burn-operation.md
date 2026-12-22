# Burn Operation

A burn removes a specified fraction of standing aboveground biomass, surface plant residue and humus in the top soil layer. SWAT+ accounts for the carbon removed from these three pools as separate emissions. A user-specified change in runoff curve number represents the change in runoff potential after fire.

### Biomass and nutrient accounting

Each affected pool is reduced by the same fraction in a single application of the SWAT+ burn formulation.

$$
X_{\text{burned}}=f_{\text{burn}}X_{\text{before}}, \quad X_{\text{after}}=(1-f_{\text{burn}})X_{\text{before}} \qquad \text{6:1.11.1}
$$

where:

- $X_{\text{burned}}$ is the amount removed by the burn (kg/ha).
- $f_{\text{burn}}$ is the burn fraction (dimensionless).
- $X_{\text{before}}$ is the pool content before the burn (kg/ha).
- $X_{\text{after}}$ is the pool content after the burn (kg/ha).

Burned carbon is added to the corresponding soil, residue or live-plant emission total. Burned nitrogen is removed from the affected organic pools. Phosphorus removed from surface humus and residue is transferred to stable humus in the surface layer.

$$
P_{\text{stable,new}}=(1-f_{\text{burn}})P_{\text{stable,old}}+P_{\text{humus,burned}}+P_{\text{residue,burned}} \qquad \text{6:1.11.2}
$$

where:

- $P_{\text{stable,new}}$ is the stable-humus phosphorus in the surface layer after the burn (kg P/ha).
- $f_{\text{burn}}$ is the burn fraction (dimensionless).
- $P_{\text{stable,old}}$ is the stable-humus phosphorus in the surface layer before the burn (kg P/ha).
- $P_{\text{humus,burned}}$ is phosphorus removed from both surface humus pools (kg P/ha).
- $P_{\text{residue,burned}}$ is phosphorus removed from the surface residues of all plants (kg P/ha).

### Runoff curve number

The burn adds a fixed increment to the current curve number for average antecedent moisture conditions and caps the result.

$$
CN_{\text{new}}=\min(98,\ CN_{\text{old}}+\Delta CN) \qquad \text{6:1.11.3}
$$

where:

- $CN_{\text{new}}$ is the curve number for average moisture after the burn (dimensionless).
- $CN_{\text{old}}$ is the curve number for average moisture before the burn (dimensionless).
- $\Delta CN$ is the dimensionless change in curve-number points.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:1.11.1 Fractional removal | $X_{\text{burned}}=f_{\text{burn}}X_{\text{before}}, \quad X_{\text{after}}=(1-f_{\text{burn}})X_{\text{before}}$ | **SWAT+ addition**. Surface humus, surface residue and aboveground biomass supply three carbon emission increments. [pl_burnop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L42-L68) |
| 6:1.11.2 Phosphorus return to stable humus | $P_{\text{stable,new}}=(1-f_{\text{burn}})P_{\text{stable,old}}+P_{\text{humus,burned}}+P_{\text{residue,burned}}$ | **SWAT+ addition**. Stable humus receives burned humus and residue phosphorus. Live-shoot phosphorus is omitted. [pl_burnop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L45-L48) [pl_burnop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L54-L73) |
| 6:1.11.3 Curve number after burning | $CN_{\text{new}}=\min(98,\ CN_{\text{old}}+\Delta CN)$ | **SWAT+ addition**. The result is capped at 98 and written through `curno`, which updates the retention parameters. The independent `cnup` and `cn_update` operations use `chg_par`. [pl_burnop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L33-L38) [curno.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/curno.f90#L55-L81) [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L453-L458) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1285-L1292) |
| Separate N emission or ash deposition | Not an equation | **Not implemented**. Organic nitrogen declines with the burned mass. [pl_burnop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L40-L73) |
| Near-zero organic-mass multiplication | Not an equation | **Code-only safeguard**. The helper zeros a component below an absolute magnitude of `1.e-30` before multiplying. [organic_mineral_mass_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/organic_mineral_mass_module.f90#L387-L394) [organic_mineral_mass_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/organic_mineral_mass_module.f90#L488-L496) |
| Scheduled and conditional execution | Not an equation | **SWAT+ addition**. The schedule calls the routine once. The decision-table path has the nested-loop defect described above. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L466-L468) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1263-L1271) |

#### Inputs

- Fire operation record link: `fire_db(iburn)%name`. Input: [name_fire](../../../introduction-1/management-practices/fire.ops/name_fire.md) via [mgt_read_fireops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_read_fireops.f90#L44-L47), [mgt_operations_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operations_module.f90#L40-L45)
- Scheduled burn dispatch: `op_typ` (`burn`), `op_data1` (`op_char`). Input: [op_typ](../../../introduction-1/landuse-and-management/management.sch/op_typ.md), [op_data1](../../../introduction-1/landuse-and-management/management.sch/op_data1.md) via [read_mgtops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L167-L173), [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L466-L468)
- Decision-table burn action: `act_typ` (`burn`), `option`, `const2`. Input: [act_typ](../../../introduction-1/decision-tables/lum.dtl/act_typ.md), [option](../../../introduction-1/decision-tables/lum.dtl/option.md), [const2](../../../introduction-1/decision-tables/lum.dtl/const2.md) via [dtbl_lum_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dtbl_lum_read.f90#L273-L279), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1262-L1282)

#### Pool updates and dispatch

The routine applies the curve-number increment as shown in [pl_burnop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L33-L38).

```fortran
      !!update curve number
      cnop = cn2(j) + fire_db(iburn)%cn2_upd
      if (cnop > 98.0) then
        cnop = 98.0
      end if
      call curno(cnop, j)
```

It then burns both surface humus pools once per call, as shown in [pl_burnop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L45-L49).

```fortran
      pl_burn = fire_db(iburn)%fr_burn * (soil1(j)%hs(1) + soil1(j)%hp(1))
      soil1(j)%hs(1) = (1. - fire_db(iburn)%fr_burn) * soil1(j)%hs(1)
      soil1(j)%hp(1) = (1. - fire_db(iburn)%fr_burn) * soil1(j)%hp(1)
      burn_p = burn_p + pl_burn%p                          ! + humus P
      hsc_d(j)%emit_c = hsc_d(j)%emit_c + pl_burn%c        ! burned humus C -> soil carbon emission
```

The plant loop subtracts each burned residue portion from the plant-specific pool and the HRU residue total. It reduces live aboveground biomass and its stem, leaf and seed components. The organic-mass operations include dry matter, C, N and P. The scalar multiplication helper suppresses pool components below an absolute magnitude of `1.e-30`. The routine books carbon emissions in separate soil, residue and live-plant totals. It supplies no separate gaseous-N flux, and its phosphorus return omits the phosphorus removed from live shoots. The live-shoot P omission is a suspected mass-balance bug in the current SWAT+ source. [organic_mineral_mass_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/organic_mineral_mass_module.f90#L7-L12) [organic_mineral_mass_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/organic_mineral_mass_module.f90#L387-L394) [organic_mineral_mass_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/organic_mineral_mass_module.f90#L488-L496) [pl_burnop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L51-L73)

The decision-table path contains a second suspected bug in the current SWAT+ source. It calls the HRU-wide burn inside a plant loop, and both routines use the same module-level plant index. The inner loop therefore modifies the active outer loop variable, making the number of burn applications unreliable. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L6-L7) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1263-L1271) [pl_burnop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L13-L18) [pl_burnop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L51-L70)

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Burn fraction $f_{\text{burn}}$ | `fire_db(iburn)%fr_burn` | Input ([frac_burn](../../../introduction-1/management-practices/fire.ops/frac_burn.md)) |
| Curve-number change $\Delta CN$ | `fire_db(iburn)%cn2_upd` | Input ([chg_cn2](../../../introduction-1/management-practices/fire.ops/chg_cn2.md)) |
| $X_{\text{before}}$, $X_{\text{after}}$ (kg/ha) | `soil1(j)%hs(1)`, `soil1(j)%hp(1)`, `pl_mass(j)%abg_rsd(ipl)`, `pl_mass(j)%ab_gr(ipl)` | Updated in place in `pl_burnop` |
| $X_{\text{burned}}$ (kg/ha) | `pl_burn` | Its carbon is added to the emission totals |
| $P_{\text{stable,old}}$, $P_{\text{stable,new}}$ (kg P/ha) | `soil1(j)%hp(1)%p` | Updated once, after the plant loop |
| $P_{\text{humus,burned}}$, $P_{\text{residue,burned}}$ (kg P/ha) | `pl_burn%p` | Accumulated in `burn_p` |
| $CN_{\text{old}}$, $CN_{\text{new}}$ | `cn2(j)` | Passed to `curno` |

### Changes from SWAT 2009

The SWAT 2009 general-management chapter documents operations such as harvest and tillage. SWAT+ adds a dedicated burn operation with fractional removal from surface organic pools, explicit carbon emission totals and a fire-specific curve-number increment. A management schedule or decision table can select the operation.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Chapter 6:1. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Arnold, J.G., K. Bieger, M.J. White, R. Srinivasan, J.D. Dunbar, and P.M. Allen. 2018. Use of decision tables to simulate management in SWAT+. _Water_ 10(6):713. [doi:10.3390/w10060713](https://doi.org/10.3390/w10060713).
