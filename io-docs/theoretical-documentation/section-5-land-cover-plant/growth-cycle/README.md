# Growth Cycle

The growth cycle of a plant community is governed by crop parameters in the plant growth database and management operations scheduled by date, decision tables, or accumulated heat units. In SWAT+, a hydrologic response unit may contain a multi-species plant community, with each plant tracked independently for heat unit accumulation, dormancy status, biomass production, root development, leaf area expansion and senescence, seed development, biomass partitioning, and annual mortality.

This chapter reviews the SWAT+ plant-type classifications, daily heat unit and base-zero thermal index calculations, heat unit scheduling mechanics, and photoperiod dormancy rules. Water uptake, potential growth, nutrient uptake, growth constraints, and harvest operations are covered in [Chapter 5:2](../optimal-growth/README.md), [Chapter 5:3](../actual-growth/README.md), and [Chapter 6:1](../../section-6-management-practices/general-management/README.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Heat units and nutrient demand | See [Heat Units](heat-units/README.md) | `pl_grow` first calls `pl_nut_demand`, which adds the day's heat units and computes nutrient demand. |
| Dormancy | See [Dormancy](dormancy.md) | `pl_dormant` runs each day for growing plants with the temperature trigger. |
| Daily growth and senescence | See [Chapter 5:2](../optimal-growth/README.md) and [Chapter 5:3](../actual-growth/README.md) | Six routines run in a fixed order for each growing, non-dormant plant. |
| Annual mortality | None on this page | `pl_mortality` runs for every plant on the last simulated day of the year. |

`hru_control` calls `pl_grow` each day during the HRU land phase. `pl_grow` calls `pl_nut_demand` once ([line 22](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_grow.f90#L22)) and then loops over every plant, `ipl = 1, pcom(j)%npl`. For each plant it checks temperature-triggered dormancy, simulates growth and senescence when the plant is active (`gro == "y"`) and not dormant (`idorm == "n"`), and checks year-end mortality (`time%end_yr == 1`, December 31 in a full year). The loop is in [`pl_grow.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_grow.f90#L27-L59):

```fortran
      do ipl = 1, pcom(j)%npl
        !! zero biomass increase and nutrient uptake
        pl_mass_up = plt_mass_z

        !! check for start and end of dormancy of temp-based growth plant
        if (pcom(j)%plcur(ipl)%gro == "y") then
            idp = pcom(j)%plcur(ipl)%idplt
            if (pldb(idp)%trig == "temp_gro") then
              call pl_dormant
            end if
        end if


        !! plant will not undergo stress if dormant
        if (pcom(j)%plcur(ipl)%idorm == "n" .and. pcom(j)%plcur(ipl)%gro == "y") then

          call pl_biomass_gro

          call pl_root_gro(j)

          call pl_leaf_gro

          call pl_leaf_senes

          call pl_seed_gro(j)

          call pl_partition(j, 0)

        end if

        if (time%end_yr == 1) call pl_mortality

      end do    ! loop for number of plants
```

`pl_dormant` is called only when `pldb(idp)%trig == "temp_gro"`. `pl_mortality` is called for every plant in the community regardless of plant type or dormancy, but it removes biomass only when above-ground biomass exceeds the plant's [maximum biomass](../../../introduction-1/databases/plants.plt/bm_tree_max.md) ([`pl_mortality.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_mortality.f90#L24-L25)).

These state variables control the cycle:

- **Number of plants**, `pcom(j)%npl`: set from the HRU's plant community ([plant.ini](../../../introduction-1/landuse-and-management/plant.ini/README.md)) in `plant_init`.
- **Growing status**, `pcom(j)%plcur(ipl)%gro`: starts from [lc\_status](../../../introduction-1/landuse-and-management/plant.ini/lc_status.md). Planting operations set it to `"y"` and kill operations set it to `"n"`. The monsoon rules for moisture-triggered plants can also set it to `"y"`.
- **Dormant status**, `pcom(j)%plcur(ipl)%idorm`: the starting value comes from the daylength on the first simulation day in [`hydro_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L118-L124). `pl_dormant` then changes it. Kill operations and the monsoon rules reset it to `"n"`, and so does planting, which acts only on a plant that is not already growing.
- **Phenology trigger**, `pldb(idp)%trig`: `"temp_gro"` or `"moisture_gro"`; see [Plant Types](plant-types.md).
- **Heat-unit fractions**, `phuacc` for the plant and `phubase(j)` for the base-zero index: see [Heat Units](heat-units/README.md) and [Heat Unit Scheduling](heat-units/heat-unit-scheduling.md).

### Changes from SWAT 2009

SWAT+ replaces SWAT 2009's single-land-cover HRU state with a multi-plant loop (`pcom(j)%npl`) inside `pl_grow`, splits phenology triggers (`trig`) from plant life-form categories (`typ`), and isolates annual mortality (`pl_mortality`) from daily biomass accumulation.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report 406. Chapter 5:1 describes the growth cycle. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=330)
