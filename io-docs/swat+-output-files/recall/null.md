---
description: "Numeric water-temperature component printed as null"
---

# null

**Code reference:** `rec_d(irec)%temp` and `brec_d%temp` ([daily writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/recall_output.f90#L23); [declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L49); [header label](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L564)).

Numeric water-temperature component printed under the column heading `null`. It is a numeric temperature value, not a blank separator.

**Unit:** deg C (`degc` in TXT and `basin_psc_*.csv` via `hyd_hdr_units`; blank in `recall_*.csv` via `hyd_hdr_units3`).

When summing across days, months, years, or recall objects, [`hydout_add`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L1358-L1362) computes a water-volume-weighted mean temperature:

$$T_{1+2} = \begin{cases} \dfrac{Q_1 T_1 + Q_2 T_2}{Q_1 + Q_2}, & Q_1 + Q_2 > 10^{-6}\text{ m}^3 \\[6pt] 0, & \text{otherwise} \end{cases}$$

where $T_{1+2}$ is the combined temperature (`deg C`), $Q_1$ and $Q_2$ are the operand water volumes (`m3`), and $T_1$ and $T_2$ are their respective temperatures (`deg C`). Average-annual division by `time%yrs_prt` leaves `temp` unchanged ([`hydout_div_const`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L1499)). In both `recall_aa.csv` and `basin_psc_*.csv`, omitting one identifier shifts the temperature value into column 23 (`grv`), leaving column 24 (`null`) empty. See the [family warning](README.md).

[Back to the Individual Recall schema](individual-recall.md); [Basin Recall schema](basin-recall.md).
