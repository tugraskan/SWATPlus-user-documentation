---
description: "Nitrogen lost from nitrate pool by denitrification"
---

# denit

**Code reference:** `bnb_d%denit` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L89)).

Nitrogen lost from soil layer nitrate pools by denitrification, populated in both carbon modes (`nut_nminrl` for `cswat = 0`, skipping active septic layers; `cbn_zhang2` for `cswat = 2`). When soil water factor `sut` meets or exceeds the threshold `bsn_prm%sdnco`, each layer's loss `wdn` is computed exponentially from nitrate mass, denitrification rate coefficient `cdn`, temperature factor `cdg`, and organic carbon `cbn`, and summed into `hnb_d(j)%denit`. [Static denitrification](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_nminrl.f90#L195-L206), [SWAT-C denitrification](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cbn_zhang2.f90#L438-L444).

$$W_{\text{dn},k} = N_{\text{NO3},k} \left(1 - \exp\!\left(-k_{\text{cdn}} \, f_{\text{cdg},k} \, \frac{C_{\text{org},k}}{100}\right)\right)$$

where:
- $W_{\text{dn},k}$ is daily denitrification loss in layer $k$ (`kg N/ha`) when water factor $\ge \text{sdnco}$
- $N_{\text{NO3},k}$ is layer nitrate mass `soil1(j)%mn(k)%no3` (`kg N/ha`)
- $k_{\text{cdn}}$ is denitrification exponential rate coefficient `bsn_prm%cdn`
- $f_{\text{cdg},k}$ is soil temperature nutrient-cycling factor (`cdg` / `org_con%cdg`)
- $C_{\text{org},k}$ is layer organic carbon content `soil1(j)%cbn(k)` (`%`)

**Unit:** kg N/ha for daily, monthly, and yearly rows; kg N/ha/year for average-annual rows (units line prints `kgha`).

See [spatial and time aggregation](README.md#spatial-and-time-aggregation) for how daily values are combined.

[Back to the output table](README.md).
