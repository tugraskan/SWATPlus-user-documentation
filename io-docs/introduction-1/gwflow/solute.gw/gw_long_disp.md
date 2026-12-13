---
description: "Longitudinal dispersivity, m"
---

# gw_long_disp

**Code reference:** `gw_long_disp` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_module.f90#L494), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L1681)).

Longitudinal dispersivity of the aquifer, in m, for all solutes ([`gwflow_solute.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_solute.f90#L80-L92)). The dispersive mass flux between a cell and each neighbor is

$$J = \alpha \, \frac{C_{n} - C_{i}}{L} \, \bar b$$

where:
- $J$ is the dispersive mass flux into the cell ($\text{g}/\text{day}$),
- $\alpha$ is `gw_long_disp` (m),
- $C_{n}$ and $C_{i}$ are the solute concentrations in neighbor cell $n$ and cell $i$ ($\text{g}/\text{m}^3$),
- $L$ is the connection width between the two cells ($\sqrt{\min(A_{i}, A_{n})}$, m), and
- $\bar b$ is the mean saturated thickness at the interface (m).
