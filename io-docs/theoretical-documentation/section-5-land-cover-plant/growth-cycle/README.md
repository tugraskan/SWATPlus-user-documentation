# Growth Cycle

The growth cycle of a plant community is governed by crop parameters in the plant growth database and management operations scheduled by date, decision tables, or accumulated heat units. In SWAT+, a hydrologic response unit may contain a multi-species plant community, with each plant tracked independently for heat unit accumulation, dormancy status, biomass production, root development, leaf area expansion and senescence, seed development, biomass partitioning, and annual mortality.

This chapter reviews the SWAT+ plant-type classifications, daily heat unit and base-zero thermal index calculations, heat unit scheduling mechanics, and photoperiod dormancy rules. Water uptake, potential growth, nutrient uptake, growth constraints, and harvest operations are covered in [Chapter 5:2](../optimal-growth/README.md), [Chapter 5:3](../actual-growth/README.md), and [Chapter 6:1](../../section-6-management-practices/general-management/README.md).

### Changes from SWAT 2009

SWAT 2009 followed one land cover per HRU. SWAT+ loops over every plant in the community, separates the phenology trigger (temperature or moisture) from the plant life-form category, and applies perennial mortality once a year, independently of daily biomass accumulation.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Chapter 5:1. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
