---
description: "Daughter metabolite mass formed in channel benthic sediment (zero in reservoirs) (kg)."
---

# metab_benth_kg

**Code reference:** `chpst_d(j)%pest(ipest)%metab_bot` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_pesticide_module.f90#L21); [channel benthic production](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ch_rtpest.f90#L227-L235); [reservoir sediment-branch assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L152-L159)).

In SD channels, daughter pesticide mass formed in benthic sediment from parent benthic decay, reported on the daughter pesticide's row and added to `ch_benthic`:

$$
M_{\text{metab,benth}} = R_{\text{benth},p}\,f_{\text{ben}}\,\frac{\text{MW}_d}{\text{MW}_p}
$$

where $R_{\text{benth},p}$ is parent benthic reaction loss (`kg`), $f_{\text{ben}}$ is the benthic formation fraction (`ben_fr`), and $\text{MW}_{d} / \text{MW}_{p}$ is the daughter-to-parent molecular-weight ratio.

In reservoirs, `res_pest` never assigns `metab_bot`—it writes both water- and sediment-branch metabolite production into [metab_h2o_kg](metab_h2o_kg.md), leaving `metab_benth_kg` at `0.` in all reservoir output files ([reservoir branch](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pest.f90#L152-L159)).

**Unit:** `kg`.

Longer periods follow the channel `chpest_ave` multiplication and reservoir unscaled-sum rules without yearly resets, omitting any trailing partial month ([period rules](channel-reservoir-pesticide-balance.md#how-to-read-the-reporting-periods)).

[Back to schema](channel-reservoir-pesticide-balance.md).
