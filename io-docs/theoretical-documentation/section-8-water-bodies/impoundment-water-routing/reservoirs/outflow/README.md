# Outflow

A reservoir alters the timing and magnitude of downstream flow. A spillway releases water as water level rises, while an operating rule can hold water back or release it to meet downstream demand. Where discharge observations exist, they can prescribe the intended release.

Daily inflow and direct rain can supply the requested release along with carried storage, after accounting for any separate withdrawals. When there is insufficient water, the reservoir releases only what is available. Evaporation and seepage losses are deducted after release.

- [Measured Daily Outflow](measured-daily-outflow.md) describes how prescribed flows enter the water balance.
- [Fixed-Rate and Inflow-Based Releases](average-annual-release-rate-for-uncontrolled-reservoir.md) describes constant-rate, percentage, and inflow-based release actions.
- [Drawdown and Emergency Spill Releases](drawdown-and-emergency-spill.md) describes drawdown-day, combined drawdown-and-rate, and emergency spill actions.
- [Broad-Crested Weir Outflow](broad-crested-weir.md) describes head-based weir discharge over daily hourly steps.
- [Natural Lake Release](natural-lake-release.md) describes the power-law natural lake outflow formulation.
- [Target Release for Controlled Reservoir](target-release-for-controlled-reservoir.md) describes the inflow-augmented storage target rule.
- [Hanasaki Irrigation and Non-Irrigation Rules](hanasaki-irrigation-and-non-irrigation-rules.md) describes the rolling-memory irrigation and non-irrigation release rules.
- [Seasonal Hydropower Release](seasonal-hydropower-release.md) describes the seasonal and storage-limited turbine release rule.
- [Rising and Receding Outflow Lag](outflow-smoothing-lag.md) describes exponential smoothing of rising and receding release requests.

### Model Implementation

Before the reservoir's operational year and month, SWAT+ passes incoming flow directly downstream without detention. Once operational, release selection is controlled by the [rel](../../../../../introduction-1/reservoirs/reservoir.res/rel.md) column in [reservoir.res](../../../../../introduction-1/reservoirs/reservoir.res/README.md).

Most names select a decision table in [res_rel.dtl](../../../../../introduction-1/decision-tables/res_rel.dtl/README.md). Each day, SWAT+ evaluates the table conditions, sums the requested releases from all matching actions, applies rising or receding outflow smoothing lag, and then runs reservoir sediment routing. Names beginning with ctbl\_ instead select a condition table in [res_conds.dat](../../../../../introduction-1/reservoirs/res_conds.dat/README.md). That branch currently skips outflow lag smoothing and sediment settling/export, compares day-of-year conditions against a static zero, and assigns an unused variable rather than daily outflow when no top-level condition matches (leaving daily outflow at zero). Whichever path sets the requested release, SWAT+ later caps actual daily outflow at available storage plus direct precipitation.

### Changes from SWAT 2009

- SWAT 2009 selected one of four fixed release methods with an operating code: measured daily outflow, measured monthly outflow, average annual release rate, or target release.
- SWAT+ uses configurable decision tables that can select and combine release actions as operating conditions change, including weir, natural lake, Hanasaki, and hydropower rules.
- SWAT+ also supports an alternative tabular condition-based release path.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:1.1.5, p. 517. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=546)
