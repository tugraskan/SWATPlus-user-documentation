# Bacteria Decay

A first-order decay function is used to calculate changes in bacteria concentrations in water bodies (Bowie et al., 1985):

$$bact_{\text{lpres},i} = bact_{\text{lpres},i-1} \cdot \exp(-\mu_{\text{lpres,die}}) \qquad \text{8:5.1.1}$$

$$bact_{\text{pres},i} = bact_{\text{pres},i-1} \cdot \exp(-\mu_{\text{pres,die}}) \qquad \text{8:5.1.2}$$

where $bact_{\text{lpres},i}$ and $bact_{\text{lpres},i-1}$ are less-persistent bacteria concentrations on day $i$ and $i-1$ ($\text{\# cfu/100 mL}$), $\mu_{\text{lpres,die}}$ is the water-body die-off rate constant for less-persistent bacteria ($\text{day}^{-1}$), $bact_{\text{pres},i}$ and $bact_{\text{pres},i-1}$ are persistent bacteria concentrations on day $i$ and $i-1$ ($\text{\# cfu/100 mL}$), and $\mu_{\text{pres,die}}$ is the water-body die-off rate constant for persistent bacteria ($\text{day}^{-1}$). The die-off rate constants are adjusted for temperature:

$$\mu_{\text{lpres,die}} = \mu_{\text{lpres,die,20}} \cdot \theta_{\text{bact}}^{(T_{\text{water}} - 20)} \qquad \text{8:5.1.3}$$

$$\mu_{\text{pres,die}} = \mu_{\text{pres,die,20}} \cdot \theta_{\text{bact}}^{(T_{\text{water}} - 20)} \qquad \text{8:5.1.4}$$

where $\mu_{\text{lpres,die,20}}$ and $\mu_{\text{pres,die,20}}$ are die-off constants at $20\,^\circ\text{C}$ ($\text{day}^{-1}$), $\theta_{\text{bact}}$ is the temperature adjustment factor, and $T_{\text{water}}$ is water temperature ($^\circ\text{C}$).

### Source Code Implementation

**Classification: Not implemented in SWAT+ (`res_initial` copies initial water and benthic pathogen values into `res_water%path` and `res_benthic%path`, and `pathogens.pth` parses `do_res` and `t_adj`, but no routine evaluates Equations 8:5.1.1–8:5.1.4).**

[res_initial.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90) loads initial reservoir pathogen counts from `path_water_ini`:

[res_initial.f90#L116-L121](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L116-L121)

```fortran
          !! initialize pathogens in reservoir water and benthic from input data
          init = res_init(i)%path
          do ipath = 1, cs_db%num_paths
            res_water(ires)%path(ipath) = path_water_ini(init)%water(ipath)
            res_benthic(ires)%path(ipath) = path_water_ini(init)%benthic(ipath)
          end do
```

Table 8:5-1 reconciles the historical `.bsn` bacteria variables against generalized `pathogens.pth` parameters (currently unexecuted for water bodies).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| `WDPRES` / `WDLPRES` ($1/\text{day}$) | `path_db(:)%do_res` (unexecuted) | [do\_res](../../../introduction-1/databases/pathogens.pth/do_res.md) in `pathogens.pth` |
| `THBACT` ($\theta_{\text{bact}}$) | `path_db(:)%t_adj` (unexecuted) | [t\_adj](../../../introduction-1/databases/pathogens.pth/t_adj.md) in `pathogens.pth` |
| Reservoir initial counts | `res_water%path`, `res_benthic%path` | [path](../../../introduction-1/reservoirs/initial.res/path.md) (`initial.res`) |

### Related literature

- Bowie, G.L., et al. 1985. *Rates, Constants, and Kinetic Formulations in Surface Water Quality Modeling*, 2nd ed.

### Changes from SWAT 2009

SWAT+ replaces fixed basin-wide `WDPRES` and `WDLPRES` parameters with multi-pathogen `do_res` records in `pathogens.pth` and allocates `res_water%path` / `res_benthic%path` storage, but leaves reservoir and wetland pathogen decay unimplemented.
