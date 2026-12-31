# Grazing Operation

The grazing operation removes plant biomass and deposits manure each day over a period of time. It represents pasture or range grazed by animals. Grazing can start on a calendar date or at a heat unit fraction, or be triggered by a decision table.

Grazing differs from a harvest because it removes a set amount of biomass each day instead of a fraction. Over time this can reduce the cover enough to increase erosion. To prevent this, a minimum aboveground biomass can be set. On days when the biomass is below the minimum, the animals do not graze and no manure is deposited. The minimum is checked before grazing, so one day's intake can still bring the biomass below it.

### Biomass Intake

All plants in the community are grazed in proportion to their aboveground biomass. The fraction eaten is:

$$
f_{\text{eat}} = \frac{I}{B}
$$

where:

* $f_{\text{eat}}$ is the fraction of aboveground biomass eaten on the day (dimensionless),
* $I$ is the daily intake of dry matter (kg/ha), and
* $B$ is the aboveground biomass of all plants before grazing (kg/ha).

If the intake exceeds the biomass, all of it is eaten. Seed, leaves, and stems, with their carbon, nitrogen, and phosphorus, are all reduced by this fraction.

### Regrowth

Grazing lowers the leaf area index and the accumulated heat units, which moves the plant back to an earlier stage of growth. One unit of leaf area is assumed to be lost for every 1000 kg/ha eaten:

$$
L' = L - \frac{I}{1000}
$$

where:

* $L'$ is the leaf area index after grazing ($\text{m}^{2}\text{/m}^{2}$),
* $L$ is the leaf area index before grazing ($\text{m}^{2}\text{/m}^{2}$), and
* $I$ is the daily intake of dry matter (kg/ha).

The accumulated heat units are reduced in proportion:

$$
H' = H \left(1 - \frac{I}{1000}\right)
$$

where:

* $H'$ is the fraction of heat units accumulated after grazing (dimensionless),
* $H$ is the fraction of heat units accumulated before grazing (dimensionless), and
* $I$ is the daily intake of dry matter (kg/ha).

A dense stand is not set back. Neither value changes when a plant has 2500 kg/ha or more of aboveground biomass.

### Manure

Manure is deposited on the soil surface at a set daily rate that does not depend on how much is eaten. The nitrogen or phosphorus it supplies is:

$$
m_{\text{nut}} = M\,(f_{\text{min}} + f_{\text{org}})
$$

where:

* $m_{\text{nut}}$ is the mass of the nutrient deposited (kg/ha),
* $M$ is the dry mass of manure deposited per day (kg/ha),
* $f_{\text{min}}$ is the mineral fraction of the nutrient in the manure (dimensionless), and
* $f_{\text{org}}$ is the organic fraction of the nutrient in the manure (dimensionless).

The manure is added to the top soil layer, which interacts with surface runoff. See [Fertilizer Application](fertilizer-application.md) for how it is divided among the soil pools.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Fraction of biomass eaten | Unnumbered | Direct in [`pl_graze.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L38-L56), limited to 1; see known implementation issues below |
| Leaf area and heat units after grazing | Unnumbered | Direct in [`pl_graze.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L70-L80); see known implementation issues below |
| Nutrients in deposited manure | Unnumbered | Direct in [`pl_graze.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L89-L96); see known implementation issues below |

**Starting and stopping.** A `graz` operation in [management.sch](../../../introduction-1/landuse-and-management/management.sch/README.md) names a record in [graze.ops](../../../introduction-1/management-practices/graze.ops/README.md) and gives the number of days in [op_data3](../../../introduction-1/landuse-and-management/management.sch/op_data3.md). Grazing then [runs daily](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L374-L385) for that period. A `graze` action in [lum.dtl](../../../introduction-1/decision-tables/lum.dtl/README.md) [grazes for one day](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L776-L789) each time its conditions are met, with no yearly limit.

**Intake.** The minimum biomass is checked first, and then each plant is reduced. [`pl_graze.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L38-L56):

```fortran
      if (pl_mass(j)%ab_gr_com%m < graze%biomin) return

      do ipl = 1, pcom(j)%npl
        !! set initial biomass before eating and trampling
        dmi = pl_mass(j)%ab_gr(ipl)%m
        if (dmi < 1.e-6) exit

        !! remove biomass eaten - assume evenly divided by biomass of plant
        !! later we can add preferences - by animal type or simply by n and p content
        eat_plant =  graze%eat / pl_mass(j)%ab_gr_com%m
        eat_plant = amin1 (eat_plant, 1.)

        !! remove biomass and organics from plant pools
        !! update remaining plant organic pools
        pl_mass(j)%seed(ipl) = pl_mass(j)%seed(ipl) - eat_plant * pl_mass(j)%seed(ipl)
        pl_mass(j)%leaf(ipl) = pl_mass(j)%leaf(ipl) - eat_plant * pl_mass(j)%leaf(ipl)
        pl_mass(j)%stem(ipl) = pl_mass(j)%stem(ipl) - eat_plant * pl_mass(j)%stem(ipl)
        pl_mass(j)%tot(ipl) = pl_mass(j)%tot(ipl) - eat_plant * pl_mass(j)%ab_gr(ipl)
        pl_mass(j)%ab_gr(ipl) = pl_mass(j)%ab_gr(ipl) - eat_plant * pl_mass(j)%ab_gr(ipl)
```

**Regrowth.** The biomass test uses each plant's mass before grazing. A plant with 1 kg/ha or less gets a leaf area index of 0.05 and no accumulated heat units. [`pl_graze.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L70-L80):

```fortran
        !! reset leaf area index and fraction of growing season
        if (dmi > 1.) then
          !! assume lai doesn't start decreasing until 2,500 kg/ha at 1.0 lai per 1000 kg/ha
          if (dmi < 2500.) then
            pcom(j)%plg(ipl)%lai = pcom(j)%plg(ipl)%lai - graze%eat / 1000.
            pcom(j)%plcur(ipl)%phuacc = pcom(j)%plcur(ipl)%phuacc * (1. - graze%eat / 1000.)
          end if
        else
          pcom(j)%plg(ipl)%lai = 0.05
          pcom(j)%plcur(ipl)%phuacc = 0.
        endif
```

**Manure.** The manure is applied by the [same routine](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L71-L182) as a manure operation, all of it to the top layer. [`pl_graze.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L89-L96):

```fortran
        it = graze%manure_id
        manure_kg = graze%manure
        if (manure_kg > 0. .and. it > 0) then
          call pl_manure (it, manure_kg, 1.0)
          !! grazing manure N and P for the grazn/grazp landscape output
          grazn = manure_kg * (manure_om(it)%forgn + manure_om(it)%fminn)
          grazp = manure_kg * (manure_om(it)%forgp + manure_om(it)%fminp)
        end if
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $f_{\text{eat}}$ | `eat_plant` | Calculated |
| $I$ | `graze%eat` | [bm_eat](../../../introduction-1/management-practices/graze.ops/eat.md) |
| $B$ | `pl_mass(j)%ab_gr_com%m` | Current plant biomass |
| $L$, $L'$ | `pcom(j)%plg(ipl)%lai` | Before and after grazing |
| $H$, $H'$ | `pcom(j)%plcur(ipl)%phuacc` | Before and after grazing |
| $m_{\text{nut}}$ | `grazn`, `grazp` | Calculated |
| $M$ | `graze%manure` | [man_amt](../../../introduction-1/management-practices/graze.ops/manure.md) |
| $f_{\text{min}}$ | `manure_om(it)%fminn`, `%fminp` | [manure_om.frt](../../../introduction-1/databases/manure_om.frt/README.md) |
| $f_{\text{org}}$ | `manure_om(it)%forgn`, `%forgp` | [manure_om.frt](../../../introduction-1/databases/manure_om.frt/README.md) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (9)</summary>

* **Trampling:** The [bm_tramp](../../../introduction-1/management-practices/graze.ops/tramp.md) value has no effect, because the trampled fraction is [set to zero](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L58-L60) (from source reading).
* **Length of the grazing period:** Days skipped because of low biomass [still count](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L376-L384) toward the period. A period of zero days never ends (from source reading).
* **Leaf area below zero:** The setback uses the [full intake entered](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L73-L76) for every plant, not the plant's share or the amount available, and has no lower limit. Leaf area can become negative in a sparse stand (from source reading).
* **Later plants skipped:** The calculation [stops at the first plant](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L40-L43) without aboveground biomass, so plants listed after it are not grazed (from source reading).
* **Manure name not found:** The [fert](../../../introduction-1/management-practices/graze.ops/fertnm.md) name is looked up in [manure_db.frt](../../../introduction-1/databases/manure_db.frt/README.md), not in the fertilizer file. If it is missing there, [no manure is applied](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_read_grazeops.f90#L53-L61) and no warning is given (from source reading).
* **Manure composition:** The composition is taken from the row of `manure_om.frt` with the [same number](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L89-L95) as the `manure_db.frt` row, not from the record that row [names](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/manure_db_read.f90#L51-L57) (from source reading).
* **Manure counted twice in output:** The nutrient balance reports grazing manure both as grazing and [as fertilizer](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L181-L182). The soil receives it once (from source reading).
* **Bacteria in manure:** No bacteria are added with the [manure](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L71-L182) (from source reading).
* **Decision table for another HRU:** An action that names another HRU [grazes the current HRU](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_graze.f90#L35) instead (from source reading).

</details>

### Changes from SWAT 2009

* A decision table can trigger grazing one day at a time.
* Manure composition comes from the manure files instead of the fertilizer database.
* Leaf area and heat units are set back by an amount based on the daily intake. SWAT 2009 reduced them by the fraction of biomass removed.

The grazing inputs of SWAT 2009 (Table 6:1-3) correspond to these SWAT+ inputs:

| SWAT 2009 input | SWAT+ input |
| --- | --- |
| MONTH/DAY or HUSC | [mon](../../../introduction-1/landuse-and-management/management.sch/mon.md) and [day](../../../introduction-1/landuse-and-management/management.sch/day.md), or [hu_sch](../../../introduction-1/landuse-and-management/management.sch/hu_sch.md) |
| MGT_OP = 9 | [op_typ](../../../introduction-1/landuse-and-management/management.sch/op_typ.md) `graz`, or decision-table action `graze` |
| GRZ_DAYS | [op_data3](../../../introduction-1/landuse-and-management/management.sch/op_data3.md) |
| BIO_EAT | [bm_eat](../../../introduction-1/management-practices/graze.ops/eat.md) |
| MANURE_ID | [fert](../../../introduction-1/management-practices/graze.ops/fertnm.md) |
| MANURE_KG | [man_amt](../../../introduction-1/management-practices/graze.ops/manure.md) |
| BIO_TRMP | [bm_tramp](../../../introduction-1/management-practices/graze.ops/tramp.md) (read but has no effect) |
| BIO_MIN | [grz_bm_min](../../../introduction-1/management-practices/graze.ops/bio_min.md) |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 6:1.3, Table 6:1-3, pp. 358–359. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=385)
