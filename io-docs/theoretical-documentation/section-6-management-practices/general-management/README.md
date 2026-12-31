# General Management

Management operations control the plant growth cycle, the timing of fertilizer and pesticide applications, soil disturbance, and the removal of plant biomass. These timings govern when a plant accesses water and nutrients, how much protective cover remains on the soil surface, and what material is available for transport in surface runoff and subsurface flow. Water management and urban areas are summarized in subsequent chapters.

SWAT+ simulates multiple plant species growing and competing within a plant community—such as crops and weeds, trees and grasses, different tree species in a forest, or grasses and shrubs on rangeland—tracking the growth and harvest status of individual plants within each hydrologic response unit (HRU).

Scheduled management operations list events in order and may be triggered either by calendar date (matching a specified month and day) or by accumulated thermal time. When heat-unit scheduling is used, the scheduler compares a positive threshold fraction against the base-zero heat-unit fraction before growth starts or against the plant's accumulated heat-unit fraction toward maturity while growing; the operation triggers once the current fraction strictly exceeds the threshold. See [heat-unit scheduling](../../section-5-land-cover-plant/growth-cycle/heat-units/heat-unit-scheduling.md) for the thermal-time equations. Conditional decision tables complement ordered schedules by evaluating simulated conditions—such as soil water, plant growth status, calendar date, or rotation year—across multiple alternatives and triggering assigned actions whenever an alternative matches.

This chapter covers:

* [Planting/Beginning of Growing Season](planting-beginning-of-growing-season.md) — initiating annual crops, perennial growth, and transplanted stands.
* [Harvest Operation](harvest-operation.md) — removing biomass without killing the plant.
* [Grazing Operation](grazing-operation.md) — biomass consumption, trampling, and manure deposition.
* [Harvest & Kill Operation](harvest-and-kill-operation.md) — harvesting yield and terminating the crop.
* [Kill/End of Growing Season](kill-end-of-growing-season.md) — ending plant growth and converting biomass to residue.
* [Tillage](tillage/README.md) — mechanical soil and residue mixing, including [Biological Mixing](tillage/biological-mixing.md).
* [Fertilizer Application](fertilizer-application.md) — scheduled mineral fertilizer and manure additions.
* [Auto-Application of Fertilizer](auto-application-of-fertilizer.md) — stress-triggered nutrient additions.
* [Pesticide Application](pesticide-application.md) — foliar and soil-applied pesticide additions.
* [Burn Operation](burn-operation.md) — fire removal of humus, residue, and aboveground biomass.
* [Paddy Irrigation, Puddling and Weirs](paddy-operations.md) — ponded rice field water and soil operations.

### Model Implementation

Each simulation day, SWAT+ reads scheduled operations for each HRU from [management.sch](../../../introduction-1/landuse-and-management/management.sch/README.md) and checks the current entry first by calendar month and day (capping same-date dispatch at one full pass through the schedule so wrapped same-day entries cannot loop indefinitely) and then by the positive strict heat-unit threshold. When an operation executes, the schedule pointer advances and wraps back to the first entry after the end of the schedule, except that a skip-year entry pauses dispatch for the remainder of the year without advancing the pointer.

Separately from ordered schedules, SWAT+ evaluates automatic decision tables from [lum.dtl](../../../introduction-1/decision-tables/lum.dtl/README.md) each day and executes an action whenever at least one matching alternative enables it. Scheduled dispatch and decision-table actions cover plant cycle operations, tillage, fertilizer, manure, pesticide, grazing, burning, and paddy weir, irrigation, and puddling operations. Specific parameter mappings, implementation caveats, and known source-code discrepancies are documented on the individual operation pages linked above.

### Changes from SWAT 2009

* Adds conditional decision-table scheduling alongside ordered calendar-date and heat-unit management schedules, replacing the separate legacy automatic-operation and management-practice setup.
* Expands single-species management tracking to multiple plant species growing together in an HRU plant community.
* Removes the legacy continuous fertilizer operation (repeat applications at fixed intervals over a set period); SWAT+ uses individual fertilizer and manure operations and decision-table rules instead.
* Adds a same-day calendar iteration cap preventing wrapped schedules with all entries on one date from executing repeatedly on the same day.
* Adds explicit burn and paddy operations (weir adjustment, paddy irrigation, and puddling) to the general management chapter.

### Related literature

* Arnold, J. G., K. Bieger, M. J. White, R. Srinivasan, J. D. Dunbar, and P. M. Allen. (2018). Use of decision tables to simulate management in SWAT+. *Water*, 10(6), 713. [DOI](https://doi.org/10.3390/w10060713)
* Bieger, K., J. G. Arnold, H. Rathjens, M. J. White, D. D. Bosch, P. M. Allen, M. Volk, and R. Srinivasan. (2017). Introduction to SWAT+, a completely restructured version of the Soil and Water Assessment Tool. *Journal of the American Water Resources Association*, 53(1), 115–130. [DOI](https://doi.org/10.1111/1752-1688.12482)
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Chapter 6:1, p. 355. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=382)
