# Fertilizer Application

A fertilizer or manure application adds nitrogen and phosphorus to a hydrologic response unit (HRU). Product composition determines the nutrient mass delivered. For soil applications, the placement fraction assigns part of the application to the surface layer in contact with runoff and the rest to the next model layer.

$$F_{\ell} = \begin{cases}sF & \ell=1 \\ (1-s)F & \ell=2\end{cases}$$

where $F_{\ell}$ is the amount applied to layer $\ell$ (kg product/ha), $\ell$ is the layer index (1 for the surface, normally the top 10 mm, and 2 for the layer below), $s$ is the surface placement fraction (dimensionless), and $F$ is the total application (kg product/ha).

Mineral nitrogen enters as nitrate and ammonium. Mineral phosphorus enters the labile pool.

$$N_{\text{nitrate}} = F_{\ell} f_{\text{min N}}(1-a) \qquad \text{6:1.7.1}$$

where $N_{\text{nitrate}}$ is the nitrate addition (kg N/ha), $F_{\ell}$ is the layer application (kg product/ha), $f_{\text{min N}}$ is the mineral nitrogen mass fraction of the product, and $a$ is the ammonium fraction of mineral nitrogen. Both fractions are dimensionless.

$$N_{\text{ammonium}} = F_{\ell} f_{\text{min N}}a \qquad \text{6:1.7.2}$$

where $N_{\text{ammonium}}$ is the ammonium addition (kg N/ha), $F_{\ell}$ is the layer application (kg product/ha), $f_{\text{min N}}$ is the mineral nitrogen mass fraction of the product, and $a$ is the ammonium fraction of mineral nitrogen. Both fractions are dimensionless.

$$P_{\text{labile}} = F_{\ell} f_{\text{min P}} \qquad \text{6:1.7.5}$$

where $P_{\text{labile}}$ is the labile phosphorus addition (kg P/ha), $F_{\ell}$ is the layer application (kg product/ha), and $f_{\text{min P}}$ is the mineral phosphorus mass fraction of the product (dimensionless).

For the static carbon formulation, the nominal fresh organic share replaces the historical half of the organic input in equations 6:1.7.3 and 6:1.7.6.

$$X_{\text{fresh}} = r F_{\ell} f_{\text{org},X}$$

where $X_{\text{fresh}}$ is the fresh organic addition (kg N/ha or kg P/ha), $r$ is the fresh organic fraction (dimensionless), $F_{\ell}$ is the layer application (kg product/ha), and $f_{\text{org},X}$ is the product's organic mass fraction of nutrient $X$ (dimensionless), with $X$ denoting N or P.

The complementary nominal humus allocation corresponds to equations 6:1.7.4 and 6:1.7.7. The receiving pools depend on the carbon model and on whether the operation uses the fertilizer or manure composition database.

$$X_{\text{humus}} = (1-r) F_{\ell} f_{\text{org},X}$$

where $X_{\text{humus}}$ is the nominal humus addition (kg N/ha or kg P/ha), $r$ is the fresh organic fraction (dimensionless), $F_{\ell}$ is the layer application (kg product/ha), and $f_{\text{org},X}$ is the product's organic mass fraction of nutrient $X$ (dimensionless), with $X$ denoting N or P.

A manure application also adds the water associated with its dry matter.

$$W_{\ell} = k F_{\ell}\frac{w}{1-w}$$

where $W_{\ell}$ is water depth added to layer $\ell$ (mm), $F_{\ell}$ is the dry-manure application to that layer (kg/ha), $w$ is the water mass fraction of wet manure (dimensionless, less than one), and $k$ is the water-depth conversion factor ($10^{-4}$ mm per kg/ha).

### Source Code Implementation

[mgt_operatn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L46-L72) dispatches scheduled operations by calendar date or heat units. [read_mgtops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L107-L141) resolves the product and application method, and [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L375-L409) dispatches scheduled `fert` and `manu` operations. The corresponding decision-table actions are `fertilize` and `manure` in [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L366-L385) and [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L399-L411). The surface fraction comes from the chemical application method. In the standard soil initialization, the first layer is 10 mm deep. When the first input horizon exceeds 19.5 mm, the second model layer extends to the original first horizon's bottom. The application code always uses modeled layers 1 and 2, including with custom layer depths. [soils_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L69-L81), [soils_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L95-L99).

#### Inputs used in application

| Input | How SWAT+ uses it |
| --- | --- |
| [Schedule product](../../../introduction-1/landuse-and-management/management.sch/op_data1.md), [method](../../../introduction-1/landuse-and-management/management.sch/op_data2.md), [application rate](../../../introduction-1/landuse-and-management/management.sch/op_data3.md) | Selects the product, chemical application method and event mass per area. |
| [Decision-table product](../../../introduction-1/decision-tables/lum.dtl/option.md), [method](../../../introduction-1/decision-tables/lum.dtl/fp.md), [application rate](../../../introduction-1/decision-tables/lum.dtl/const.md) | Supplies the same choices for the immediate fertilizer and manure actions. |
| [Surface fraction](../../../introduction-1/management-practices/chem_app.ops/surf_frac.md) | Sets the share assigned to layer 1; the complement goes to layer 2. This is the current counterpart of the historical surface placement input. |
| [Fertilizer composition](../../../introduction-1/databases/fertilizer.frt/README.md) | Provides mineral and organic N and P fractions and the ammonium fraction of mineral N. [fert_parm_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/fert_parm_read.f90#L46-L49) |
| [Manure catalog](../../../introduction-1/databases/manure_db.frt/README.md), [manure composition](../../../introduction-1/databases/manure_om.frt/README.md) | Supply the product identifier, mineral and organic N and P, ammonium fraction, organic carbon and water. The composition lookup caveat is below. [manure_db_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/manure_db_read.f90#L46-L57), [manure_orgmin_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/manure_orgmin_read.f90#L46-L50) |
| [Fresh organic fraction](../../../introduction-1/carbon/carbon.bsn/rtof.md) | Supplies the organic partition coefficient. [carbon_bsn_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/carbon_bsn_read.f90#L74) |
| [Salt composition](../../../introduction-1/databases/salt_fertilizer.frt/README.md), [constituent composition](../../../introduction-1/databases/fertilizer.frt_cs/README.md) | Supply the ion and selenium/boron fractions used by the corresponding addition routines. |

#### Soil, standing water and manure allocation

[pl_fert.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L80-L84)

```fortran
        !! add mineral n and p for all methods
        soil1(j)%mn(l)%no3 = soil1(j)%mn(l)%no3 + fr_ly * frt_kg *          &
                       (1. - fertdb(ifrt)%fnh3n) * fertdb(ifrt)%fminn
        soil1(j)%mn(l)%nh4 = soil1(j)%mn(l)%nh4 + fr_ly * frt_kg *          &
                       fertdb(ifrt)%fnh3n * fertdb(ifrt)%fminn
```

For fertilizer under the static carbon option, the source adds the fresh share to plant residue and the complementary share to active humus. The active-humus phosphorus assignment uses the stable-humus phosphorus pool as its base, overwriting the prior active-pool value. This is a suspected bug. [pl_fert.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L88-L107).

Under SWAT-C, the fertilizer routine estimates organic carbon at ten times organic N. The code uses the applied organic carbon mass divided by the sum of mineral and organic N **fractions** plus a small offset in its partition calculation. It bounds the metabolic fraction to 0.01–0.7. Both the slow-humus addition and the fresh metabolic/structural additions use the complementary share of the fresh organic fraction. The repeated use of that share is a suspected pool-allocation bug. [pl_fert.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L46-L70), [pl_fert.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L110-L131).

The manure routine adds water, nitrate, ammonium and labile phosphorus to the two layers. The static carbon option updates total organic N and P, active humus N and stable humus P. SWAT-C uses the measured manure carbon fraction, updates manure C/N/P and slow-humus pools, and allocates C and N to metabolic and structural litter. Its partition calculation uses applied N **mass** plus a small offset, then bounds the metabolic fraction to 0.01–0.7. A water fraction of one would divide by zero. The manure action passes the manure catalog row directly to the composition routine, which uses that row to index the composition array even when the catalog's linked composition is on a different row. This lookup is a suspected bug. [pl_manure.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L67-L105), [pl_manure.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L109-L160), [pl_manure.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L167-L171), [manure_db_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/manure_db_read.f90#L51-L57), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L405-L409).

Both direct manure paths call the salt and constituent routines. Their guards require enabled constituents of the relevant class and a linked organic/mineral row greater than one. Salts go to both layers. Selenium and boron use the two shares but both writes target layer 1, a suspected placement bug. The manure catalog reads pathogen and heavy-metal names, but these application paths have no transfer from those fields. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L402-L409), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L399-L411), [salt_fert.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/salt_fert.f90#L28-L53), [cs_fert.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cs_fert.f90#L27-L47), [manure_db_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/manure_db_read.f90#L46-L57).

Scheduled fertilizer routes to the standing-water branch whenever standing water is present and calls the wet salt and constituent routines there. The immediate decision-table fertilizer action requires both standing water and a surface fraction of exactly one for wet routing. The wet nutrient routine adds N and P to storage only under SWAT-C, but increments fertilizer summaries outside that condition, a suspected missed nutrient transfer in other carbon modes. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L375-L393), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L370-L385), [pl_fert_wet.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert_wet.f90#L62-L77).

The [manure allocation](../../../introduction-1/landuse-and-management/manure_allo.mnu/README.md) controller calls the soil fertilizer routine with the source's fertilizer database row. Its production update and storage test can access source index zero before the request sets the source and amount. This is a suspected bug in the allocation path. [mallo_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mallo_control.f90#L25-L35), [mallo_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mallo_control.f90#L50-L64).

#### Equation-to-code status

| Equation or behavior | Status | Implementation at 43ce5456 |
| --- | --- | --- |
| Layer placement | Direct | [pl_fert.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L73-L78) and [pl_manure.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L71-L82) use the surface fraction and its complement. |
| 6:1.7.1, 6:1.7.2, 6:1.7.5 | Direct | Mineral additions use layer-specific application mass in [pl_fert.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L80-L86), [pl_manure.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L84-L85) and [pl_manure.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L167-L171). |
| 6:1.7.3–6:1.7.4, 6:1.7.6–6:1.7.7 | Modified | The historical 50:50 organic split is replaced by a configurable fraction and carbon-model-specific pools, with the assignment caveats above. [pl_fert.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L88-L131), [pl_manure.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L87-L142) |
| Manure water addition | Direct | Converts dry rate to associated water and applies the layer share. [pl_manure.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L67-L82) |
| SWAT-C litter fraction bounds | Code-only safeguard | Both routines bound their calculated metabolic fraction. [pl_fert.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L59-L70), [pl_manure.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L119-L128) |
| Manure salts and selenium/boron | Modified | Optional constituent loading uses the chemical placement method with the layer-index caveat above. [salt_fert.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/salt_fert.f90#L28-L53), [cs_fert.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cs_fert.f90#L27-L47) |
| 6:1.7.8–6:1.7.14 | Not implemented | The historical bacterial cover and loading equations are absent from these fertilizer and manure operations. |
| Standing-water and allocation paths | Modified | Wet routing depends on the caller, while manure allocation dispatches the soil fertilizer routine. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L375-L393), [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L370-L385), [mallo_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mallo_control.f90#L50-L64) |
| Standalone continuous fertilizer | Not implemented | No corresponding schedule or decision-table operation at this revision. |

### Changes from SWAT 2009

The mineral equations carry over to each receiving layer. The fixed organic split and the historical bacterial loading equations belong to the older formulation. The standalone continuous fertilizer operation in section 6:1.9, formerly documented as *Continuous Application of Fertilizer*, is retired at this revision. Repeated events can be expressed using management schedules or decision tables.

### Related literature

- **Tier A (primary checked).** Neitsch et al. (2011), *SWAT Theoretical Documentation, Version 2009*, sections 6:1.7 and 6:1.9, pp. 362–365 and 368–369. The original report documents the numbered nutrient and bacteria equations and the continuous operation. This report is listed in [References](../../references.md). [TR-406](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=389)
- **Tier E (code-only safeguard).** The SWAT-C metabolic-fraction bounds follow the two application routines cited above.
