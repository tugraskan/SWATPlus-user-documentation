# Reservoir Outflow

Reservoir discharge depends on the release rule. Release options can use a fixed rate, a target storage, reference outflow data, a weir, or storage and demand relationships. A release sequence may also be smoothed as a function of the previous outflow.

* [Fixed-rate and uncontrolled releases](average-annual-release-rate-for-uncontrolled-reservoir.md)
* [Measured outflow](measured-daily-outflow.md)
* [Target releases](target-release-for-controlled-reservoir.md)

### Source Code Implementation

[res_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L128-L166) evaluates a release decision table or the release-conditions pathway, depending on reservoir configuration. In the decision-table pathway, [res_hydro](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L76-L122) evaluates enabled actions at the configured timestep. [res_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L147-L159) smooths rising and falling releases using separate coefficients. The final balance constrains the release to available water ([res_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L178-L185)).

See [Reservoir release decision tables](../../../../../introduction-1/decision-tables/res_rel.dtl/README.md) for setup.
