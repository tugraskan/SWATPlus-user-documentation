---
description: "Daughter metabolite mass formed in the water column (plus reservoir sediment-branch bug) (kg)."
---

# metab_h2o_kg

**Code reference:** `chpst_d(j)%pest(ipest)%metab` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_pesticide_module.f90#L15); [channel daughter increment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_rtpest.f90#L132-L140); [reservoir water branch](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L79-L86); [reservoir sediment branch](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L152-L159)).

Mass of daughter pesticide formed from parent decay, reported on the daughter pesticide's row. In [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_rtpest.f90#L132-L140), channels compute the water-column increment only using `aq_fr`:

$$
M_{\text{metab,ch}} = R_{\text{h2o},p}\,f_{\text{aq}}\,\frac{\text{MW}_d}{\text{MW}_p}
$$

where $R_{\text{h2o},p}$ is parent water reaction loss (`kg`), $f_{\text{aq}}$ is the aqueous formation fraction (`aq_fr`), and $\text{MW}_{d} / \text{MW}_{p}$ is the daughter-to-parent molecular-weight ratio.

In [`res_pest.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L79-L86), reservoirs add both water-branch and sediment-branch metabolite updates to `metab`, using the parent water reaction field (`react`), the soil formation fraction (`soil_fr`), and without resetting `respst_d` between days—while adding the entire accumulated `respst_d%metab` to `res_water` and `res_benthic` on every update ([reservoir sediment branch](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L152-L159)).

**Unit:** `kg`.

Longer periods follow the channel `chpest_ave` multiplication and reservoir unscaled-sum rules without yearly resets, omitting any trailing partial month ([period rules](channel-reservoir-pesticide-balance.md#how-to-read-the-reporting-periods)).

[Back to schema](channel-reservoir-pesticide-balance.md).
