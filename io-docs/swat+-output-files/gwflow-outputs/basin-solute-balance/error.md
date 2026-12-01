---
description: "Daily solute mass-balance residual"
---

# error

**Code reference:** `mass_error` ([calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1136-L1143), [daily writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1153)).

**Printed header value:** `error` ([daily header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L332)).

Appears only in `gwflow_basin_sol_<solute>_day.txt`. Calculated when `sol_grid_maft > 0` (otherwise `0`):

$$\text{error} = 100 \times \left(1 - \frac{M_{\text{bef}} + \sum F_{\text{sol,\,excl.\,sorb}}}{M_{\text{aft}}}\right)$$

where $\text{error}$ is the mass-balance residual (`%`), $M_{\text{bef}}$ is `mbef` (`kg`), $M_{\text{aft}}$ is `maft` (`kg`), and $\sum F_{\text{sol,\,excl.\,sorb}}$ sums all printed flux columns except `sorption` (`kg`). Because `sol_grid_sorb` (`sorption`) is omitted from the numerator while `gwflow_solute` reduces `m_change` by the retardation factor (`gwsol_sorb`), `error` is nonzero whenever sorption is active (`gwsol_sorb /= 1`) ([Solute update](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_solute.f90#L102-L112)).

**Type:** real (format `e13.4`). **Unit:** %.

[Back to the output table](../basin-solute-balance.md).
