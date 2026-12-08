# Burn Operation

A burn removes a specified fraction of standing aboveground biomass, surface plant residue and humus in the top soil layer. SWAT+ accounts for the carbon removed from these three pools as separate emissions. A user-specified change in runoff curve number represents the change in runoff potential after fire.

#### Biomass and nutrient accounting

Each affected pool is reduced by the same fraction in a single application of the SWAT+ burn formulation.

$$
X_{\text{burned}}=f_{\text{burn}}X_{\text{before}}, \qquad X_{\text{after}}=(1-f_{\text{burn}})X_{\text{before}}
$$

where $X_{\text{before}}$, $X_{\text{burned}}$ and $X_{\text{after}}$ are the original, removed and remaining pool contents (kg/ha of dry matter, C, N or P, according to the quantity tracked), and $f_{\text{burn}}$ is the dimensionless burn fraction.

Burned carbon is added to the corresponding soil, residue or live-plant emission total. Burned nitrogen is removed from the affected organic pools. Phosphorus removed from surface humus and residue is transferred to stable humus in the surface layer.

$$
P_{\text{stable,new}}=(1-f_{\text{burn}})P_{\text{stable,old}}+P_{\text{humus,burned}}+P_{\text{residue,burned}}
$$

where:

- $P_{\text{stable,new}}$ and $P_{\text{stable,old}}$ are the surface stable-humus phosphorus stocks after and before the operation (kg P/ha).
- $f_{\text{burn}}$ is the dimensionless burn fraction.
- $P_{\text{humus,burned}}$ is phosphorus removed from both surface humus pools (kg P/ha).
- $P_{\text{residue,burned}}$ is phosphorus removed from the surface residues of all plants (kg P/ha).

#### Runoff curve number

The burn adds a fixed increment to the current curve number for average antecedent moisture conditions and caps the result.

$$
CN_{\text{new}}=\min(98,\ CN_{\text{old}}+\Delta CN)
$$

where $CN_{\text{new}}$ and $CN_{\text{old}}$ are dimensionless curve numbers after and before the burn, and $\Delta CN$ is the dimensionless change in curve-number points.

### Source Code Implementation

#### Inputs

| Input | How SWAT+ uses it |
| --- | --- |
| [Fire record name](../../../introduction-1/management-practices/fire.ops/name_fire.md) | Identifies the operation row read into the fire database. [mgt_read_fireops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_read_fireops.f90#L44-L47) [mgt_operations_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operations_module.f90#L40-L45) |
| [Burn fraction](../../../introduction-1/management-practices/fire.ops/frac_burn.md) | Supplies `fr_burn` for biomass, surface residue and top-layer humus. The routine uses the entered fraction directly. |
| [Curve-number change](../../../introduction-1/management-practices/fire.ops/chg_cn2.md) | Supplies `cn2_upd`, the additive change to the current curve number. |
| [Scheduled operation](../../../introduction-1/landuse-and-management/management.sch/op_typ.md), [operation data 1](../../../introduction-1/landuse-and-management/management.sch/op_data1.md) | `burn` resolves the fire record from `op_char` and invokes it once for the HRU. [read_mgtops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L167-L173) [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L466-L468) |
| [Decision-table action](../../../introduction-1/decision-tables/lum.dtl/act_typ.md), [option](../../../introduction-1/decision-tables/lum.dtl/option.md), [second constant](../../../introduction-1/decision-tables/lum.dtl/const2.md) | `burn` matches the option to the fire record and runs when its action count is at most the integer second constant. Both dispatch paths use the name `burn`. [dtbl_lum_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dtbl_lum_read.f90#L273-L279) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1262-L1282) |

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

The plant loop subtracts each burned residue portion from the plant-specific pool and the HRU residue total. It reduces live aboveground biomass and its stem, leaf and seed components. The organic-mass operations include dry matter, C, N and P. The scalar multiplication helper suppresses pool components below an absolute magnitude of `1.e-30`. The routine books carbon emissions in separate soil, residue and live-plant totals. It supplies no separate gaseous-N flux, and its phosphorus return omits the phosphorus removed from live shoots. The live-shoot P omission is a suspected mass-balance bug in 43ce5456. [organic_mineral_mass_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/organic_mineral_mass_module.f90#L7-L12) [organic_mineral_mass_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/organic_mineral_mass_module.f90#L387-L394) [organic_mineral_mass_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/organic_mineral_mass_module.f90#L488-L496) [pl_burnop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L51-L73)

The decision-table path contains a second suspected bug in 43ce5456. It calls the HRU-wide burn inside a plant loop, and both routines use the same module-level plant index. The inner loop therefore modifies the active outer loop variable, making the number of burn applications unreliable. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L6-L7) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1263-L1271) [pl_burnop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L13-L18) [pl_burnop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L51-L70)

#### Equation-to-code status

| SWAT+ formulation or rule | Status | Implementation at 43ce5456 |
| --- | --- | --- |
| Fractional removal and carbon emission accounting | SWAT+ addition | Surface humus, surface residue and aboveground biomass supply three carbon emission increments. [pl_burnop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L42-L68) |
| Phosphorus return | SWAT+ addition | Stable humus receives burned humus and residue phosphorus. Live-shoot phosphorus is omitted. [pl_burnop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L45-L48) [pl_burnop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L54-L73) |
| Separate N emission or ash deposition | Not implemented | Organic nitrogen declines with the burned mass. [pl_burnop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L40-L73) |
| Curve-number increment and upper bound | SWAT+ addition | The result is capped at 98 and written through `curno`, which updates the retention parameters. The independent `cnup` and `cn_update` operations use `chg_par`. [pl_burnop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L33-L38) [curno.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/curno.f90#L55-L81) [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L453-L458) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1285-L1292) |
| Near-zero organic-mass multiplication | Code-only safeguard | The helper zeros a component below an absolute magnitude of `1.e-30` before multiplying. [organic_mineral_mass_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/organic_mineral_mass_module.f90#L387-L394) [organic_mineral_mass_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/organic_mineral_mass_module.f90#L488-L496) |
| Scheduled and conditional execution | SWAT+ addition | The schedule calls the routine once. The decision-table path has the nested-loop defect described above. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L466-L468) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1263-L1271) |

### Changes from SWAT 2009

The SWAT 2009 general-management chapter documents operations such as harvest and tillage. SWAT+ adds a dedicated burn operation with fractional removal from surface organic pools, explicit carbon emission totals and a fire-specific curve-number increment. A management schedule or decision table can select the operation.

### Related literature

- **Tier A (Primary checked).** Neitsch et al. (2011), *SWAT Theoretical Documentation, Version 2009*, chapter 6:1, establishes the legacy management scope. [References](../../references.md) · [TR-406, p. 355](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=382)
- **Tier D (SWAT+ module paper).** Arnold et al. (2018), section 2.1, explains how decision tables select management actions. The burn mass accounting comes from the pinned implementation. [Water 10, 713](https://doi.org/10.3390/w10060713)
