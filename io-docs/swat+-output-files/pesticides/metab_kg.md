---
description: "Daughter metabolite mass formed in the 1-D aquifer (order-sensitive due to loop reset) (kg)."
---

# metab_kg

**Code reference:** `aqupst_d(j)%pest(ipest)%metab` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_module.f90#L11); [metabolite loop](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L317-L336)).

Daughter pesticide mass formed from parent reaction decay in the 1-D aquifer, using `soil_fr` and the daughter-to-parent molecular-weight ratio:

$$
M_{\text{metab,aqu}} = R_{\text{aqu},p}\,f_{\text{soil}}\,\frac{\text{MW}_d}{\text{MW}_p}
$$

where $M_{\text{metab,aqu}}$ is the daughter increment (`kg`), $R_{\text{aqu},p}$ is parent reaction loss (`kg`), $f_{\text{soil}}$ is `soil_fr`, and $\text{MW}_{d} / \text{MW}_{p}$ is the molecular-weight ratio.

Because [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L318) executes `aqupst_d(iaq)%pest(ipest)%metab = 0.` at the start of each pesticide's iteration, any formation added by an earlier parent in the pesticide list (`ipest < ipseq`) is cleared from this output diagnostic when the daughter runs, even though that mass remains in live storage `cs_aqu`. Only formation from parents processed after the daughter survives in `metab_kg`.

**Unit:** `kg`.

Monthly and yearly rows report period totals, and average-annual rows divide accumulated yearly totals by `time%yrs_prt` (omitting any trailing partial month; [operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_module.f90#L102-L126)). Basin files sum across aquifers.

[Back to schema](aquifer-pesticide-balance.md).
