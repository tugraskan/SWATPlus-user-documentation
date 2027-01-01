# Fertilizer Application

The fertilizer operation applies fertilizer or manure to the soil. The amount applied and its composition determine how much nitrogen and phosphorus are added. The depth of placement determines how much of it can be carried off in surface runoff, which is assumed to interact with the top 10 mm of soil.

The user sets the fraction that is placed in the surface layer. The rest goes into the layer below:

$$
F_{l} =
\begin{cases}
s\,F, & l = 1\\
(1 - s)\,F, & l = 2
\end{cases} \qquad \text{6:1.7.1}
$$

where:

* $F_{l}$ is the mass applied to soil layer $l$ (kg/ha),
* $l$ is the soil layer: 1 is the surface layer and 2 is the layer below it,
* $s$ is the fraction placed in the surface layer (dimensionless), and
* $F$ is the total mass applied (kg/ha).

For manure, the mass applied is dry mass.

### Mineral Nutrients

Mineral nitrogen is divided between nitrate and ammonium:

$$
NO3_{\text{fert}} = f_{\text{minN}}\,(1 - f_{\text{NH4}})\,F_{l} \qquad \text{6:1.7.2}
$$

where:

* $NO3_{\text{fert}}$ is the nitrate added to the layer (kg N/ha),
* $f_{\text{minN}}$ is the fraction of mineral nitrogen in the fertilizer (dimensionless),
* $f_{\text{NH4}}$ is the fraction of the mineral nitrogen that is ammonium (dimensionless), and
* $F_{l}$ is the mass applied to the layer (kg/ha).

$$
NH4_{\text{fert}} = f_{\text{minN}}\,f_{\text{NH4}}\,F_{l} \qquad \text{6:1.7.3}
$$

where:

* $NH4_{\text{fert}}$ is the ammonium added to the layer (kg N/ha),
* $f_{\text{minN}}$ is the fraction of mineral nitrogen in the fertilizer (dimensionless),
* $f_{\text{NH4}}$ is the fraction of the mineral nitrogen that is ammonium (dimensionless), and
* $F_{l}$ is the mass applied to the layer (kg/ha).

Mineral phosphorus is added to the soluble phosphorus in the soil:

$$
P_{\text{sol,fert}} = f_{\text{minP}}\,F_{l} \qquad \text{6:1.7.4}
$$

where:

* $P_{\text{sol,fert}}$ is the soluble phosphorus added to the layer (kg P/ha),
* $f_{\text{minP}}$ is the fraction of mineral phosphorus in the fertilizer (dimensionless), and
* $F_{l}$ is the mass applied to the layer (kg/ha).

### Organic Nutrients

Organic nitrogen and phosphorus are divided between fresh organic matter, which decays quickly, and humus, which decays slowly:

$$
X_{\text{frsh}} = r\,f_{\text{org}}\,F_{l} \qquad \text{6:1.7.5}
$$

where:

* $X_{\text{frsh}}$ is the nitrogen or phosphorus added to fresh organic matter in the layer (kg/ha),
* $r$ is the fraction of the organic nutrient that is fresh (dimensionless),
* $f_{\text{org}}$ is the fraction of organic nitrogen or phosphorus in the fertilizer (dimensionless), and
* $F_{l}$ is the mass applied to the layer (kg/ha).

$$
X_{\text{hum}} = (1 - r)\,f_{\text{org}}\,F_{l} \qquad \text{6:1.7.6}
$$

where:

* $X_{\text{hum}}$ is the nitrogen or phosphorus added to humus in the layer (kg/ha),
* $r$ is the fraction of the organic nutrient that is fresh (dimensionless),
* $f_{\text{org}}$ is the fraction of organic nitrogen or phosphorus in the fertilizer (dimensionless), and
* $F_{l}$ is the mass applied to the layer (kg/ha).

The fresh fraction is 0.5 unless it is changed.

### Water in Manure

Manure also adds the water it contains:

$$
W_{l} = 10^{-4}\,F_{l}\,\frac{w}{1 - w} \qquad \text{6:1.7.7}
$$

where:

* $W_{l}$ is the water added to the layer (mm),
* $F_{l}$ is the dry mass of manure applied to the layer (kg/ha), and
* $w$ is the fraction of water in the wet manure (dimensionless).

The factor $10^{-4}$ converts kg/ha of water to mm.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Placement by layer | 6:1.7.1 | Direct in [`pl_fert.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L72-L78) and [`pl_manure.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L71-L79) |
| Mineral nitrogen and phosphorus | 6:1.7.2–6:1.7.4 | Direct in [`pl_fert.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L80-L86) and in the manure routine ([nitrate](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L84-L85), [ammonium and phosphorus](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L167-L171)) |
| Organic nitrogen and phosphorus | 6:1.7.5–6:1.7.6 | Same division in [`pl_fert.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L99-L108) and [`pl_manure.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L87-L96), but not all of it reaches the intended pools; see known implementation issues below |
| Water in manure | 6:1.7.7 | Direct in [`pl_manure.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L67-L82) |

**Starting an application.** In [management.sch](../../../introduction-1/landuse-and-management/management.sch/README.md), `fert` applies a product from [fertilizer.frt](../../../introduction-1/databases/fertilizer.frt/README.md) and `manu` applies one from [manure_db.frt](../../../introduction-1/databases/manure_db.frt/README.md). The matching actions in [lum.dtl](../../../introduction-1/decision-tables/lum.dtl/README.md) are `fertilize` and `manure`. Each also names a method in [chem_app.ops](../../../introduction-1/management-practices/chem_app.ops/README.md), which sets the surface fraction.

**Fertilizer.** [`pl_fert.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L73-L86):

```fortran
      do l = 1, 2
        if (l == 1) then
          fr_ly = chemapp_db(fertop)%surf_frac
        else
          fr_ly = 1. - chemapp_db(fertop)%surf_frac
        endif

        !! add mineral n and p for all methods
        soil1(j)%mn(l)%no3 = soil1(j)%mn(l)%no3 + fr_ly * frt_kg *          &
                       (1. - fertdb(ifrt)%fnh3n) * fertdb(ifrt)%fminn
        soil1(j)%mn(l)%nh4 = soil1(j)%mn(l)%nh4 + fr_ly * frt_kg *          &
                       fertdb(ifrt)%fnh3n * fertdb(ifrt)%fminn
        soil1(j)%mp(l)%lab = soil1(j)%mp(l)%lab + fr_ly * frt_kg *          &
                       fertdb(ifrt)%fminp
```

**Organic part, static soil carbon.** [`pl_fert.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L99-L108):

```fortran
        if (bsn_cc%cswat == 0) then
          soil1(j)%pl(1)%rsd(l)%abg%n = soil1(j)%pl(1)%rsd(l)%abg%n + rtof * fr_ly *            &
                       frt_kg * fertdb(ifrt)%forgn
          soil1(j)%pl(1)%rsd(l)%abg%p = soil1(j)%pl(1)%rsd(l)%abg%p + rtof * fr_ly * frt_kg *   &
                       fertdb(ifrt)%forgp
          soil1(j)%hact(l)%n = soil1(j)%hact(l)%n + (1. - rtof) * fr_ly *               &
                       frt_kg * fertdb(ifrt)%forgn
          soil1(j)%hact(l)%p = soil1(j)%hsta(l)%p + (1. - rtof) * fr_ly * frt_kg *      &
                       fertdb(ifrt)%forgp
        end if
```

**Organic part, five-pool carbon model.** The humus share goes to slow humus. The fresh share is divided between metabolic and structural litter, for [fertilizer](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L110-L136) and for [manure](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L109-L163).

**Manure water.** [`pl_manure.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L67-L69):

```fortran
      frac_solids = (1. - manure_om(ifrt)%frac_water)
      liq_manure_kg = frt_kg/(frac_solids) - frt_kg
      liq_manure_mm = liq_manure_kg * .0001 !this results in mm/ha units
```

**Ponded fields.** When water is standing on the field, a `fert` operation adds the nutrients [to the water](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L380-L383) instead of the soil. A `fertilize` action does so only when [all of it is placed on the surface](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L376-L377).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $F$ | `frt_kg` | [op_data3](../../../introduction-1/landuse-and-management/management.sch/op_data3.md) or [const](../../../introduction-1/decision-tables/lum.dtl/const.md) |
| $F_{l}$ | `fr_ly * frt_kg` | Calculated |
| $s$ | `chemapp_db(fertop)%surf_frac` | [surf_frac](../../../introduction-1/management-practices/chem_app.ops/surf_frac.md) |
| $f_{\text{minN}}$, $f_{\text{minP}}$ | `%fminn`, `%fminp` | [fertilizer.frt](../../../introduction-1/databases/fertilizer.frt/README.md) or [manure_om.frt](../../../introduction-1/databases/manure_om.frt/README.md) |
| $f_{\text{NH4}}$ | `%fnh3n` | [fertilizer.frt](../../../introduction-1/databases/fertilizer.frt/README.md) or [manure_om.frt](../../../introduction-1/databases/manure_om.frt/README.md) |
| $f_{\text{org}}$ | `%forgn`, `%forgp` | [fertilizer.frt](../../../introduction-1/databases/fertilizer.frt/README.md) or [manure_om.frt](../../../introduction-1/databases/manure_om.frt/README.md) |
| $NO3_{\text{fert}}$, $NH4_{\text{fert}}$, $P_{\text{sol,fert}}$ | Additions to `soil1(j)%mn(l)%no3`, `%nh4`, and `%mp(l)%lab` | Calculated |
| $X_{\text{frsh}}$, $X_{\text{hum}}$ | Additions to the residue, litter, and humus pools | Calculated |
| $r$ | `man_coef%rtof` | [rtof](../../../introduction-1/carbon/carbon.bsn/rtof.md) with the five-pool carbon model; 0.5 otherwise |
| $W_{l}$ | `fr_ly * liq_manure_mm` | Calculated |
| $w$ | `manure_om(ifrt)%frac_water` | [frac_water](../../../introduction-1/databases/manure_om.frt/frac_water.md) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (12)</summary>

With static soil carbon:

* **Fresh part of manure:** The fresh half of the organic nitrogen and phosphorus in manure is added only to a [running total](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L87-L96) that neither mineralization nor erosion uses. It never becomes available to plants (from source reading).
* **Humus phosphorus in fertilizer:** The humus half of the organic phosphorus goes to the [active humus pool](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L104-L107), but mineralization and erosion take phosphorus from the [stable pool](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nminrl.f90#L130-L142). It is therefore never released. The same line also overwrites what the active pool held (from source reading).
* **Ponded fields:** Fertilizer applied to standing water is reported in the output, but its nutrients are [not added](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert_wet.f90#L62-L77) (from source reading).

With the five-pool carbon model:

* **Manure nitrogen:** The humus share is added to slow humus, and then [all of the organic nitrogen](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L137-L142) is added to litter. With the default fraction, 1.5 times the organic nitrogen applied is added (from source reading).
* **Fresh share of fertilizer:** Litter receives the [humus fraction](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L118-L125) instead of the fresh fraction. The total is right only when the fraction is 0.5 (from source reading).
* **Division of fertilizer litter:** The carbon to nitrogen ratio is calculated from [a mass divided by a fraction](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L54-L62), so at usual rates only 1 percent goes to the fast metabolic pool (from source reading).

In general:

* **Manure composition:** The composition is taken from the row of `manure_om.frt` with the same number as the `manure_db.frt` row, not from the record that row [names](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/manure_db_read.f90#L51-L57) (from source reading).
* **Salts and other constituents:** Scheduled fertilizer on a field without standing water [adds none](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L391-L393). For manure, constituents meant for the second layer go to the [surface layer](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cs_fert.f90#L34-L52) (from source reading).
* **Bacteria in manure:** No bacteria are added to the soil or to plants (from source reading).
* **Manure allocation:** Manure can be drawn from sources listed in [manure_allo.mnu](../../../introduction-1/landuse-and-management/manure_allo.mnu/README.md), but in practice none is applied. The routine applies manure only if [the amount exceeds what is stored](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mallo_control.f90#L52-L56), and it makes that test before the amount and the source have been set, so the amount is still zero. Monthly production is also added to [a source that does not exist](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mallo_control.f90#L31-L36), always with the January value (from source reading).
* **Unknown application method:** A method name that is not in [chem_app.ops](../../../introduction-1/management-practices/chem_app.ops/README.md) is not reported. Its [surface fraction is zero](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operations_module.f90#L104), so all of the fertilizer or manure goes into the second soil layer (from source reading).
* **Decision table for another HRU:** An action that names another HRU fertilizes the [current HRU](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L44) instead (from source reading).

</details>

### Changes from SWAT 2009

* Manure has its own composition files and adds water to the soil.
* The fresh fraction of organic nutrients can be changed when the five-pool carbon model is used. SWAT 2009 always used 0.5.
* Fertilizer can be applied to standing water in a ponded field.
* The equations for bacteria on plants and in the soil (SWAT 2009 equations 6:1.7.8 to 6:1.7.14) are not used.
* The continuous fertilizer operation (Section 6:1.9) is removed. Repeated applications use individual operations or decision tables.

The fertilizer inputs of SWAT 2009 (Table 6:1-7) correspond to these SWAT+ inputs:

| SWAT 2009 input | SWAT+ input |
| --- | --- |
| MONTH/DAY or HUSC | [mon](../../../introduction-1/landuse-and-management/management.sch/mon.md) and [day](../../../introduction-1/landuse-and-management/management.sch/day.md), or [hu_sch](../../../introduction-1/landuse-and-management/management.sch/hu_sch.md) |
| MGT_OP = 3 | [op_typ](../../../introduction-1/landuse-and-management/management.sch/op_typ.md) `fert` or `manu`, or decision-table action `fertilize` or `manure` |
| FERT_ID | [op_data1](../../../introduction-1/landuse-and-management/management.sch/op_data1.md) |
| FRT_KG | [op_data3](../../../introduction-1/landuse-and-management/management.sch/op_data3.md) |
| FRT_SURFACE | [surf_frac](../../../introduction-1/management-practices/chem_app.ops/surf_frac.md) |
| FMINN, FMINP, FORGN, FORGP, FNH3N | The matching columns of [fertilizer.frt](../../../introduction-1/databases/fertilizer.frt/README.md) and [manure_om.frt](../../../introduction-1/databases/manure_om.frt/README.md) |
| BACTPDB, BACTLPDB, BACTKDDB, BACT_SWF | None |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 6:1.7, Equations 6:1.7.1–6:1.7.14, Table 6:1-7, pp. 362–365 ([Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=389)), and Section 6:1.9, pp. 368–369 ([Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=395)).
