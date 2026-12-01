---
description: "Ammonium nitrogen added to the soil by wet and dry atmospheric deposition"
---

# nh4atmo

**Code reference:** `bnb_d%nh4atmo` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L98)).

The daily value combines ammonium nitrogen deposited in rainfall with the day's share of dry deposition and adds the total to the ammonium pool in the top soil layer (`soil1(j)%mn(1)%nh4`). In `nut_nrain`, monthly mode (`atmodep_cont%timestep == "mo"`) divides dry deposition by the number of days in the current calendar month, whereas yearly (`"yr"`) and average-annual (`"aa"`) modes divide by `365.`. The `"aa"` branch sits outside the `ist` array-bounds guard (`ist > 0 .and. ist <= atmodep_cont%num`). [Deposition calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_nrain.f90#L46-L66).

$$\text{nh4atmo} = 0.01 \, C_{\text{NH4}} \, P + \frac{D_{\text{NH4}}}{N_{\text{days}}}$$

where $\text{nh4atmo}$ is daily atmospheric ammonium addition (`kg N/ha`), $C_{\text{NH4}}$ is ammonium concentration in rainfall (`mg/L`), $P$ is daily precipitation `w%precip` (`mm`), $D_{\text{NH4}}$ is period dry ammonium deposition (`kg N/ha`), and $N_{\text{days}}$ is calendar month length (`mo` mode) or `365` (`yr`/`aa` modes).

**Unit:** kg N/ha for daily, monthly, and yearly rows; kg N/ha/year for average-annual rows (units line prints `kgha`).

See [spatial and time aggregation](README.md#spatial-and-time-aggregation) for how daily values are combined.

[Back to the output table](README.md).
