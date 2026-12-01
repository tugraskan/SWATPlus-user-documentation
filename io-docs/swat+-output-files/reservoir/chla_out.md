---
description: "Chlorophyll-a leaving the reservoir"
---

# chla_out

**Code reference:** `res_out_d(j)%chla` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L38)).

Chlorophyll-a exported with the computed release (`res_out_d(j)%chla`). Because `res_nutrient` comments out `chlaco` and overwrites `wbody%chla` to $10^{-6}(V_{\text{stor}} + V_{\text{out}})$ whenever total phosphorus exceeds $10^{-4}\ \text{mg/L}$, exported chlorophyll-a equals:

$$
M_{\text{chla,out}} = \begin{cases} 10^{-6} V_{\text{out}} & \text{if } \text{TP} > 10^{-4}\ \text{mg/L},\ V_{\text{stor}} \ge 10^{-6}\ \text{m}^3, \text{ and } V_{\text{out}} \ge 10^{-6}\ \text{m}^3 \\ 0 & \text{otherwise} \end{cases}
$$

where $M_{\text{chla,out}}$ is the exported chlorophyll-a mass (`kg`), $V_{\text{out}}$ is `ht2%flo` (`m3`), $V_{\text{stor}}$ is `wbody%flo` (`m3`), and $\text{TP}$ is `tpco` (`mg/L`). [Chlorophyll-a calculation and export](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_nutrient.f90#L35-L137)

**Unit:** kg.

Monthly and yearly records sum completed months, and average annual divides yearly sums by `time%yrs_prt`. [Individual periods](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/reservoir_output.f90#L30-L85)

[Back to the output table](README.md).
