# Bacteria Decay

A first-order decay function is used to calculate changes in bacteria concentrations in water bodies (Bowie et al., 1985):

$$bact_{\text{lpres},i} = bact_{\text{lpres},i-1} \cdot \exp(-\mu_{\text{lpres,die}}) \qquad \text{8:5.1.1}$$

where:

- $bact_{\text{lpres},i}$ is the concentration of less-persistent bacteria in the water body on day $i$ ($\text{\# cfu/100 mL}$),
- $bact_{\text{lpres},i-1}$ is the concentration of less-persistent bacteria in the water body on day $i-1$ ($\text{\# cfu/100 mL}$), and
- $\mu_{\text{lpres,die}}$ is the rate constant for die-off of less-persistent bacteria in water bodies ($\text{day}^{-1}$).

$$bact_{\text{pres},i} = bact_{\text{pres},i-1} \cdot \exp(-\mu_{\text{pres,die}}) \qquad \text{8:5.1.2}$$

where:

- $bact_{\text{pres},i}$ is the concentration of persistent bacteria in the water body on day $i$ ($\text{\# cfu/100 mL}$),
- $bact_{\text{pres},i-1}$ is the concentration of persistent bacteria in the water body on day $i-1$ ($\text{\# cfu/100 mL}$), and
- $\mu_{\text{pres,die}}$ is the rate constant for die-off of persistent bacteria in water bodies ($\text{day}^{-1}$).

The die-off rate constants are adjusted for water temperature using:

$$\mu_{\text{lpres,die}} = \mu_{\text{lpres,die,20}} \cdot \theta_{\text{bact}}^{(T_{\text{water}} - 20)} \qquad \text{8:5.1.3}$$

where:

- $\mu_{\text{lpres,die}}$ is the rate constant for die-off of less-persistent bacteria in water bodies ($\text{day}^{-1}$),
- $\mu_{\text{lpres,die,20}}$ is the rate constant for die-off of less-persistent bacteria in water bodies at $20\,^\circ\text{C}$ ($\text{day}^{-1}$),
- $\theta_{\text{bact}}$ is the temperature adjustment factor for bacteria die-off and regrowth (dimensionless), and
- $T_{\text{water}}$ is the water temperature ($^\circ\text{C}$).

$$\mu_{\text{pres,die}} = \mu_{\text{pres,die,20}} \cdot \theta_{\text{bact}}^{(T_{\text{water}} - 20)} \qquad \text{8:5.1.4}$$

where:

- $\mu_{\text{pres,die}}$ is the rate constant for die-off of persistent bacteria in water bodies ($\text{day}^{-1}$),
- $\mu_{\text{pres,die,20}}$ is the rate constant for die-off of persistent bacteria in water bodies at $20\,^\circ\text{C}$ ($\text{day}^{-1}$),
- $\theta_{\text{bact}}$ is the temperature adjustment factor for bacteria die-off and regrowth (dimensionless), and
- $T_{\text{water}}$ is the water temperature ($^\circ\text{C}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 8:5.1.1 Less-persistent bacteria die-off | $bact_{\text{lpres},i} = bact_{\text{lpres},i-1} \cdot \exp(-\mu_{\text{lpres,die}})$ | **Not implemented for water bodies** (`res_water%path` and `res_benthic%path` are initialized in `res_initial` and never updated in `res_control` or `wetland_control`) |
| 8:5.1.2 Persistent bacteria die-off | $bact_{\text{pres},i} = bact_{\text{pres},i-1} \cdot \exp(-\mu_{\text{pres,die}})$ | **Not implemented for water bodies** (SWAT+ replaces fixed persistent and less-persistent pools with generalized multi-pathogen arrays, unexecuted in reservoirs and wetlands) |
| 8:5.1.3 Less-persistent die-off temperature adjustment | $\mu_{\text{lpres,die}} = \mu_{\text{lpres,die,20}} \cdot \theta_{\text{bact}}^{(T_{\text{water}} - 20)}$ | **Not implemented for water bodies** (`path_db(:)%do_res` and `path_db(:)%t_adj` are parsed from `pathogens.pth`, but never evaluated in reservoirs or wetlands) |
| 8:5.1.4 Persistent die-off temperature adjustment | $\mu_{\text{pres,die}} = \mu_{\text{pres,die,20}} \cdot \theta_{\text{bact}}^{(T_{\text{water}} - 20)}$ | **Not implemented for water bodies** (no water-body routine calls `Theta` for pathogens) |

In the current SWAT+ code, the only executable reservoir pathogen code loads initial water and benthic pathogen counts during reservoir initialization in [`res_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90):

[res_initial.f90#L116-L121](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L116-L121)

```fortran
          !! initialize pathogens in reservoir water and benthic from input data
          init = res_init(i)%path
          do ipath = 1, cs_db%num_paths
            res_water(ires)%path(ipath) = path_water_ini(init)%water(ipath)
            res_benthic(ires)%path(ipath) = path_water_ini(init)%benthic(ipath)
          end do
```

By source reading, water-body pathogen storage, parameter parsing, and execution status are as follows:

- **Allocation and initialization:** [`res_allo.f90#L64-L66`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_allo.f90#L64-L66) allocates `res_water(ires)%path(cs_db%num_paths)` (without `source = 0.`) and `res_benthic(ires)%path(cs_db%num_paths)` (with `source = 0.`). [`res_read.f90#L102-L103`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read.f90#L102-L103) resolves the [path](../../../introduction-1/reservoirs/initial.res/path.md) record in `initial.res`, which [`res_initial.f90#L116-L121`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L116-L121) copies when a reservoir is active at simulation start (reservoirs with operational delays skip initialization at [`res_initial.f90#L92-L93`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L92-L93)). For wetlands, [`wet_initial.f90#L66-L70`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L66-L70) resolves `wet_init%path` without allocating or populating wetland pathogen pools.
- **Unreferenced reservoir decay and growth parameters:** [`pathogen_data_module.f90#L12`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pathogen_data_module.f90#L12) and [`pathogen_data_module.f90#L23-L24`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pathogen_data_module.f90#L23-L24) declare `path_db(:)%t_adj`, `path_db(:)%do_res` (`1/day`, reservoir die-off factor), and `path_db(:)%gr_res` (`1/day`, reservoir growth factor), read from `pathogens.pth` by [`path_parm_read.f90#L49`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_parm_read.f90#L49). Neither `do_res` nor `gr_res` is read anywhere during simulation; `t_adj` is read only by HRU pathogen decay ([`path_ls_process.f90#L53`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_process.f90#L53), [`#L63`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_process.f90#L63)) and channel pathogen routing ([`ch_rtpath.f90#L90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpath.f90#L90)).
- **No daily execution, output, or calibration:** Neither [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90) nor [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90) updates or routes water-body pathogens, the reservoir output call `!call res_pathogen_output (j)` is commented out at [`command.f90#L608`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L608), and no pathogen parameters (`do_res`, `gr_res`, `t_adj`) are exposed in [`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $bact_{\text{lpres},i}$, $bact_{\text{lpres},i-1}$, $bact_{\text{pres},i}$, $bact_{\text{pres},i-1}$ | `res_water(ires)%path(ipath)` (static; not updated daily) | Allocated in [`res_allo.f90#L65`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_allo.f90#L65) and initialized from `path_water_ini%water` via [path](../../../introduction-1/reservoirs/initial.res/path.md) (`initial.res`) at [`res_initial.f90#L119`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L119) |
| $\mu_{\text{lpres,die}}$, $\mu_{\text{pres,die}}$ | Not computed for water bodies | No water-body pathogen decay routine is called in `res_control` or `wetland_control` |
| $\mu_{\text{lpres,die,20}}$, $\mu_{\text{pres,die,20}}$ | `path_db(:)%do_res` (`1/day`, unexecuted) | Input column [do\_res](../../../introduction-1/databases/pathogens.pth/do_res.md) in `pathogens.pth` ([`pathogen_data_module.f90#L23`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pathogen_data_module.f90#L23)) |
| $\theta_{\text{bact}}$ | `path_db(:)%t_adj` (unexecuted for water bodies) | Input column [t\_adj](../../../introduction-1/databases/pathogens.pth/t_adj.md) in `pathogens.pth` ([`pathogen_data_module.f90#L12`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pathogen_data_module.f90#L12)) |
| $T_{\text{water}}$ | Not evaluated for water-body pathogens | No water-body pathogen temperature adjustment is executed |

### Changes from SWAT 2009

SWAT 2009 simulated daily reservoir die-off for persistent and less-persistent bacteria (Equations 8:5.1.1–8:5.1.4) using basin-wide `.bsn` parameters (legacy Table 8:5-1). SWAT+ replaces those two fixed classes with a generalized multi-pathogen database (`pathogens.pth`, adding `gr_res` alongside `do_res` and `t_adj`) and allocates and initializes `res_water%path` and `res_benthic%path` storage, but leaves reservoir and wetland pathogen decay, routing, and reservoir pathogen output unimplemented.

| SWAT 2009 `.bsn` variable | SWAT+ Fortran / input mapping | SWAT+ input file |
| --- | --- | --- |
| `WDPRES` | [do\_res](../../../introduction-1/databases/pathogens.pth/do_res.md) (`path_db(:)%do_res`, unexecuted) | `pathogens.pth` |
| `WDLPRES` | [do\_res](../../../introduction-1/databases/pathogens.pth/do_res.md) (`path_db(:)%do_res`, unexecuted) | `pathogens.pth` |
| `THBACT` | [t\_adj](../../../introduction-1/databases/pathogens.pth/t_adj.md) (`path_db(:)%t_adj`, unexecuted for water bodies) | `pathogens.pth` |

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:5.1, Eqs. 8:5.1.1–8:5.1.4. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=593)
- Bowie, G. L., W. B. Mills, D. B. Porcella, C. L. Campbell, J. R. Pagenkopf, G. L. Rupp, K. M. Johnson, P. W. H. Chan, and S. A. Gherini. (1985). *Rates, Constants, and Kinetic Formulations in Surface Water Quality Modeling* (2nd ed.). EPA/600/3-85/040, U.S. Environmental Protection Agency, Athens, GA.
