---
description: "Nitrate nitrogen added to the soil by wet and dry atmospheric deposition"
---

# no3atmo

**Code reference:** `bnb_d%no3atmo` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L97)).

The daily value combines nitrate nitrogen deposited in rainfall with the day's share of dry deposition and adds the total to the nitrate pool in the top soil layer (`soil1(j)%mn(1)%no3`). In `nut_nrain`, monthly mode (`atmodep_cont%timestep == "mo"`) divides dry deposition by the number of days in the current calendar month, whereas yearly (`"yr"`) and average-annual (`"aa"`) modes divide by `365.`. The `"aa"` branch sits outside the `ist` array-bounds guard (`ist > 0 .and. ist <= atmodep_cont%num`). [Deposition calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_nrain.f90#L46-L66).

$$\text{no3atmo} = 0.01 \, C_{\text{NO3}} \, P + \frac{D_{\text{NO3}}}{N_{\text{days}}}$$

where $\text{no3atmo}$ is daily atmospheric nitrate addition (`kg N/ha`), $C_{\text{NO3}}$ is nitrate concentration in rainfall (`mg/L`), $P$ is daily precipitation `w%precip` (`mm`), $D_{\text{NO3}}$ is period dry nitrate deposition (`kg N/ha`), and $N_{\text{days}}$ is calendar month length (`mo` mode) or `365` (`yr`/`aa` modes).

**Unit:** kg N/ha for daily, monthly, and yearly rows; kg N/ha/year for average-annual rows (units line prints `kgha`).

See [spatial and time aggregation](README.md#spatial-and-time-aggregation) for how daily values are combined.

[Back to the output table](README.md).
