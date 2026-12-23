# Growth Cycle

The growth cycle of a plant community is governed by crop parameters in the plant growth database and management operations scheduled by date, decision tables, or accumulated heat units. In SWAT+, a hydrologic response unit may contain a multi-species plant community, with each plant tracked independently for heat unit accumulation, dormancy status, biomass production, root development, leaf area expansion and senescence, seed development, biomass partitioning, and annual mortality.

This chapter reviews the SWAT+ plant-type classifications, daily heat unit and base-zero thermal index calculations, heat unit scheduling mechanics, and photoperiod dormancy rules. Water uptake, potential growth, nutrient uptake, growth constraints, and harvest operations are covered in [Chapter 5:2](../optimal-growth/README.md), [Chapter 5:3](../actual-growth/README.md), and [Chapter 6:1](../../section-6-management-practices/general-management/README.md).

### Source Code Implementation

**Classification: Direct community-loop dispatch (`pl_grow`).**

Each day during HRU land-phase simulation, `hru_control` invokes [`pl_grow.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_grow.f90#L27-L59) after computing nutrient demands in `pl_nut_demand`. Inside the loop over every plant `ipl = 1, pcom(j)%npl`, `pl_grow` checks temperature-triggered dormancy in `pl_dormant`, simulates growth and senescence processes when the plant is active (`gro == "y"`) and non-dormant (`idorm == "n"`), and triggers year-end biomass mortality on December 31 (`time%end_yr == 1`):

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

Notice in `pl_grow` that `pl_dormant` is only called when `pldb(idp)%trig == "temp_gro"`, while `pl_mortality` executes on the final day of every year for every plant in the community regardless of plant type or dormancy.

Table 5:1-0: SWAT+ routines and state flags controlling the HRU plant growth cycle.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Plant community count | `pcom(j)%npl` | HRU plant community initialized in `plant_init` |
| Growing & dormant status flags | `pcom(j)%plcur(ipl)%gro`, `%idorm` | Initialized in `plant_init`, toggled by `mgt_sched`/`pl_dormant` |
| Phenology trigger mode | `pldb(idp)%trig` | `"temp_gro"` or `"moisture_gro"`; see [Plant Types](plant-types.md) |
| Potential & base-zero heat fractions | `phuacc`, `phubase(j)` | See [Heat Units](heat-units/README.md) and [Heat Unit Scheduling](heat-units/heat-unit-scheduling.md) |

### Related literature

The SWAT+ thermal-time phenology and dormancy framework follows Neitsch et al. (2011) with multi-plant community extensions described in [Chapter 5:2](../optimal-growth/README.md) and [Chapter 6:1](../../section-6-management-practices/general-management/README.md).

### Changes from SWAT 2009

SWAT+ replaces SWAT 2009's single-land-cover HRU state with a multi-plant loop (`pcom(j)%npl`) inside `pl_grow`, splits phenology triggers (`trig`) from plant life-form categories (`typ`), and isolates annual mortality (`pl_mortality`) from daily biomass accumulation.
