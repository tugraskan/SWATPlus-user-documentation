# Natural Lake Release

Natural lake outflow increases nonlinearly with active storage above an inactive pool. The inactive pool is the volume below which this release mechanism ceases in the underlying formulation. The equation gives the requested release for one daily action acting alone; the [outflow water balance](README.md) limits final release to available water.

$$
V_{\text{lake}} = \kappa \Delta t\,(V - V_0)
\left(\frac{V - V_0}{V_{\text{pr}} - V_0}\right)^{1.5}
\qquad (V \ge V_0,\ V_{\text{pr}} > V_0) \qquad \text{8:1.1.19}
$$

where:

- $V_{\text{lake}}$ is requested daily lake outflow ($\text{m}^3$).
- $\kappa$ is the release coefficient ($\text{d}^{-1}$).
- $\Delta t$ is one day.
- $V$ is current storage ($\text{m}^3$).
- $V_0$ is inactive storage ($\text{m}^3$), specified as a fraction of principal storage.
- $V_{\text{pr}}$ is principal spillway storage ($\text{m}^3$), the reference for nominal maximum active storage.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Natural lake release | 8:1.1.19 | Direct in `res_hydro` (`case ("natlake")`); see known implementation issues below |

`case ("natlake")` evaluates equation 8:1.1.19 directly, with `const` multiplying `pvol_m3` as a fraction:

[res_hydro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L245-L251)

```fortran
                so    = dtbl_res(id)%act(iac)%const * pvol_m3                                   ! Inactive storage (% of Pvol)
                smax  = pvol_m3                                                                 ! Max lake storage coefficient (% of Pvol) - defined on dtl
                sto   = vol - so                                                                ! Current effective storage
                kr    = dtbl_res(id)%act(iac)%const2                                            ! 0.01 ! 1/d  Release coefficient
                alpha = 1.50                                                                    ! Exponent

                ht2%flo = ht2%flo + ((sto/(smax - so)) ** alpha) * sto * kr
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Requested lake outflow $V_{\text{lake}}$ | `ht2%flo` increment | Computed in `res_hydro` for [`option = "natlake"`](../../../../../introduction-1/decision-tables/res_rel.dtl/option.md) via [rel](../../../../../introduction-1/reservoirs/reservoir.res/rel.md) (m³) |
| Release coefficient $\kappa$ | `dtbl_res(id)%act(iac)%const2` | [const2](../../../../../introduction-1/decision-tables/res_rel.dtl/const2.md) (1/d) |
| Time step $\Delta t$ | Implicit daily step (`1.`) | One day |
| Current storage $V$ | `vol` | Reservoir storage in `res_hydro` (m³) |
| Inactive storage $V_0$ | `so = const * pvol_m3` | [const](../../../../../introduction-1/decision-tables/res_rel.dtl/const.md) fraction of principal storage (m³) |
| Principal storage $V_{\text{pr}}$ | `smax = pvol_m3` | [vol_ps](../../../../../introduction-1/reservoirs/hydrology.res/vol_ps.md) (m³) |
| Power-law exponent | `alpha = 1.50` | Built-in constant in `res_hydro` |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Storage below the inactive pool is not handled:** when `vol < so`, a negative number is raised to the power `1.50`, which gives an invalid number or stops the run. When `const` is 1, `smax - so` is zero and the calculation divides by zero ([`res_hydro.f90#L245-L251`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L245-L251)). A release table that applies this action only above the inactive pool avoids the first problem (from source reading).
* **Releases are multiplied in sub-daily runs:** the full daily release is added on every time step ([`res_hydro.f90#L85-L99`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L85-L99), [`res_hydro.f90#L251`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L251)) (from source reading).

</details>

### Changes from SWAT 2009

- SWAT 2009 did not include a dedicated power-law natural lake outflow option.
- SWAT+ adds `natlake` as a `res_rel.dtl` action based on the Döll et al. (2003) lake-release formulation. See also [Fixed-Rate and Inflow-Based Releases](average-annual-release-rate-for-uncontrolled-reservoir.md), [Drawdown and Emergency Spill Releases](drawdown-and-emergency-spill.md), and [Broad-Crested Weir Outflow](broad-crested-weir.md).

### Related literature

- Döll, P., F. Kaspar, and B. Lehner. (2003). A global hydrological model for deriving water availability indicators: model tuning and validation. *Journal of Hydrology*, 270(1–2):105–134, Eq. 5. [DOI](https://doi.org/10.1016/S0022-1694(02)00283-4)
