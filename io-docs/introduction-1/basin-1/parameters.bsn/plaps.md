---
description: Precipitation lapse rate
---

# plaps

**Code reference:** `bsn_prm%plaps` ([declaration](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_module.f90#L117), [read](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_read_prm.f90#L24)).

Elevation-based precipitation lapse rate (`mm/km`, struct default `0.`). When [lapse](../codes.bsn/lapse.md) = `1`, SWAT+ [computes an offset](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_lapse.f90#L21-L27) for each object:

$$
\Delta P = \text{plaps} \cdot \frac{z_{\text{obj}} - z_{\text{gage}}}{1000}
$$

where $\Delta P$ is the daily precipitation offset (`mm`), and $z_{\text{obj}}$ and $z_{\text{gage}}$ are the object and precipitation-gage (or weather generator station) elevations (`m`).

The offset is [added to standard HRUs every day](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L126-L128), including days without rain (confirmed by run), and the result is not allowed to fall below zero. The value is therefore a daily amount, not an annual rate: `1` with an HRU 500 m above the gage adds 0.5 mm a day, about 183 mm a year. Channels and reservoirs do not receive the offset (confirmed by run), and simplified HRUs (HRU-LTEs) and sub-daily precipitation steps are not adjusted (from source reading). A value set through calibration does not reach HRUs in a model without channels or reservoirs (confirmed by run for `plaps`). Check that object elevations are filled in before turning the adjustment on.
