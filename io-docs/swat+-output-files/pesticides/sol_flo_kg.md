---
description: "Dissolved pesticide mass exported in aquifer return flow (kg)."
---

# sol_flo_kg

**Code reference:** `aqupst_d(j)%pest(ipest)%sol_flo` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_module.f90#L7); [mixing and export](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L339-L374)).

Dissolved pesticide mass routed out of the 1-D aquifer in groundwater return flow (`obcs(icmd)%hd(1)%pest(ipest)`). In [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L340-L366), after daily reaction, the mixing concentration $c$ (zeroed if `< 1.e-9`) multiplies return-flow depth `flo`, and both `sol_flo` and `sol_perc` scale proportionally if their sum exceeds available storage $M_{\text{aqu}}$:

$$
c = \frac{M_{\text{aqu}}}{S\,\gamma_{\text{gw}} + Q_{\text{flo}} + Q_{\text{revap}} + Q_{\text{seep}}}, \qquad M_{\text{flo}} = \min\!\left(M_{\text{aqu}},\;c\,Q_{\text{flo}} + c\,Q_{\text{seep}}\right)\,\frac{c\,Q_{\text{flo}}}{c\,Q_{\text{flo}} + c\,Q_{\text{seep}}}
$$

where $S$ is remaining aquifer storage depth (`aqu_d%stor`, `mm`), $\gamma_{\text{gw}}$ is `bsn_prm%pestgwfact`, $Q_{\text{flo}}$, $Q_{\text{revap}}$, and $Q_{\text{seep}}$ are return-flow, revap, and seepage depths (`mm`), and $M_{\text{flo}}$ is `sol_flo_kg` (`kg`). Revap enters the mixing denominator but carries no pesticide load; companion `sor_flo_kg` is always `0.`.

**Unit:** `kg`.

Monthly and yearly rows report period totals, and average-annual rows divide the accumulated yearly totals by `time%yrs_prt` (omitting any trailing partial month from `_yr` and `_aa`; [operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_module.f90#L102-L122)). Basin files sum across aquifers.

[Back to schema](aquifer-pesticide-balance.md).
