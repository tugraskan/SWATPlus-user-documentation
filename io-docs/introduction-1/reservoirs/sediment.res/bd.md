---
description: Bulk density of benthic sediment
---

# bd

**Code reference:** `res_sed(ires)%bd` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reservoir_data_module.f90#L103)).

Bulk density of benthic sediment (`t/m3`; Fortran struct default: `0.`). During reservoir initialization ([`res_initial.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_initial.f90#L113-L114)), SWAT+ uses `bd` from the reservoir's own sediment record (`res_sed(res_dat(idat)%sed)`) to compute the water–benthic pesticide mixing velocity applied in [`res_pest.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_pest.f90#L124):

$$v_{\text{mix}} = M_w^{-0.6666} \left(1 - \frac{\rho_b}{2.65}\right) \frac{69.35}{365}$$

where $v_{\text{mix}}$ is the diffusive mixing velocity, $M_w$ is the pesticide molecular weight, $\rho_b$ is `bd` (`t/m3`), and `2.65` is sediment particle density (`t/m3`); this is the same formula channels use. SWAT+ dev before `5698db0` and `bb5edbf` (including `aa4179fe`) used $M_w (1 - \rho_b/2.65)$ with the sediment record at the reservoir's object index. In [`res_pest.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_pest.f90#L63-L69), `bd` also enters the solid-to-water ratio before the benthic dissolved fraction `fd2` is overwritten with $1 / (0.8 + 0.026 \, K_d)$:

$$r_{\text{sw}} = \frac{\rho_b}{1 - \rho_b / 2.65}$$

where $r_{\text{sw}}$ is the benthic sediment-to-water mass ratio (dimensionless) and $\rho_b$ is `bd` (`t/m3`).
