---
description: "Chlorophyll-a storage in the reservoir"
---

# chla_stor

**Code reference:** `res(j)%chla` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L38)).

Chlorophyll-a remaining in the reservoir on the reporting date. In SWAT+ dev (`aa4179fe`), the nutrient routine resets `wbody%chla` daily, comments out the empirical `chlaco` equation, and assigns a fixed concentration of $10^{-6}\ \text{kg/m}^3$ ($1\ \mu\text{g/L}$) whenever total phosphorus concentration exceeds $10^{-4}\ \text{mg/L}$ before partitioning between storage and release (`wbody%flo >= 1.e-6`):

$$
M_{\text{chla,stor}} = \begin{cases} 10^{-6} V_{\text{stor}} & \text{if } \text{TP} > 10^{-4}\ \text{mg/L} \text{ and } V_{\text{stor}} \ge 10^{-6}\ \text{m}^3 \\ 0 & \text{otherwise} \end{cases}
$$

where $M_{\text{chla,stor}}$ is the stored chlorophyll-a mass (`kg`), $V_{\text{stor}}$ is end-of-day storage volume `wbody%flo` (`m3`), and $\text{TP}$ is `tpco` (`mg/L`). [Chlorophyll-a calculation and export](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_nutrient.f90#L35-L144)

**Unit:** kg.

The writer reports the current end-of-period storage snapshot in all four periods (`res(j)%chla` or basin sum `bres%chla`). [Individual period writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/reservoir_output.f90#L20-L85)

[Back to the output table](README.md).
