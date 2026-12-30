# Model Assumptions

After septic tank effluent (STE) passes through the biozone, it enters the underlying soil layers, where ordinary soil-water and constituent transport processes continue. Based on laboratory observations and published knowledge, Siegrist et al. (2005) established seven simplifying assumptions for the biozone algorithm (Neitsch et al., 2011, p. 402):

1. Typical biozone thickness is 2–5 cm.
2. The biozone receives a continuous daily loading of septic tank effluent; intermittent dosing within a day is not resolved.
3. Depending on climate, bermudagrass or a similar grass is the typical vegetation above the drainfield.
4. No effluent inflow occurs when soil temperature falls below freezing, and biozone processes become inactive.
5. After hydraulic failure, the failure-duration clock begins only once effluent completely saturates the overlying soil layers, so the initial days after hydraulic failure are not counted toward the failing period.
6. A failing system automatically resets to a fresh active system after a user-specified failing period (typically 2–3 months).
7. Total solids and total dissolved solids (TDS) concentrations in septic tank effluent are assumed equal.

### Model Implementation

Biozone thickness is supplied as a configurable input in millimeters via [thk_bioz](../../../../introduction-1/structural-practices/septic.str/thk_bioz.md), and the model computes bulk biozone volume as that thickness multiplied by the full hydrologic response unit (HRU) area. No septic-specific vegetation requirement is enforced for drainfield cover.

The daily biozone routine executes when the [operation flag](../../../../introduction-1/structural-practices/septic.str/operation.md) is nonzero, the simulation year has reached the [start year](../../../../introduction-1/structural-practices/septic.str/yr.md), and the biozone soil temperature exceeds freezing. Before that check, soil-temperature initialization adjusts layers at or below the biozone that are colder than 10 °C ninety percent of the way toward 10 °C once the system is active, which can raise subfreezing temperatures above 0 °C. Continuous temperature scaling on biological rates is fixed at one.

In the plaque balance, SWAT+ uses [total suspended solids](../../../../introduction-1/databases/septic.sep/tss.md) multiplied by the [plaque conversion factor](../../../../introduction-1/structural-practices/septic.str/tds_conv.md) rather than total dissolved solids. Several departures from the historical assumptions are recorded as suspected defects in the model-issues log: the daily effluent inflow depth stays zero across both soil-water routing and biozone calculations, and the failing-system counter increments only if already positive, so a positive [repair duration](../../../../introduction-1/structural-practices/septic.str/t_fail.md) never expires from its initial zero value.

### Changes from SWAT 2009

* SWAT+ retains the configurable thin-layer structure, above-freezing gate, and subsoil transfer of the seven historical biozone assumptions.
* SWAT+ uses total suspended solids in the plaque loading term, warms sub-10 °C soil layers at and below the biozone toward 10 °C, and holds the biological temperature multiplier at one.

### Related literature

* Neitsch et al. (2011), Section 6:4.1.8, p. 402, lists the seven biozone assumptions in prose (no numbered equations). Included in the [theory references](../../../references.md). [SWAT 2009 Theoretical Documentation, p. 402](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=429).
* Siegrist et al. (2005), Project No. WU-HT-00-27, developed the underlying biozone algorithm (included in the [theory references](../../../references.md)).
