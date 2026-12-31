# Fixed-Rate and Inflow-Based Releases

Fixed-rate and inflow-based rules compute a requested daily release from a prescribed discharge, a percentage of principal spillway storage, or incoming daily flow. The equations below give the requested release for one daily action acting alone; the [outflow water balance](README.md) limits final release to available water.

A fixed flow rate represents a constant average operating discharge. Its daily volume is the same each day the action applies.

$$
V_{\text{fixed}} = 86400 q_{\text{fixed}} \qquad \text{8:1.1.11}
$$

where:

- $V_{\text{fixed}}$ is requested daily release ($\text{m}^3$).
- $q_{\text{fixed}}$ is prescribed discharge ($\text{m}^3\,\text{s}^{-1}$).
- $86400$ is the number of seconds in a day.

A fixed volume can instead be specified as a share of principal storage.

$$
V_{\text{percent}} = \frac{P}{100} V_{\text{pr}} \qquad \text{8:1.1.12}
$$

where:

- $V_{\text{percent}}$ is requested daily release ($\text{m}^3$).
- $P$ is the daily percentage of principal storage (%).
- $V_{\text{pr}}$ is principal spillway storage ($\text{m}^3$).

An inflow-based rule can add a signed offset to incoming volume and enforce a minimum release rate.

$$
V_{\text{offset}} = \max(V_{\text{in}} + 86400 q_{\text{adj}},\, 86400 q_{\min}) \qquad \text{8:1.1.13}
$$

where:

- $V_{\text{offset}}$ is requested daily release ($\text{m}^3$).
- $V_{\text{in}}$ is daily incoming volume ($\text{m}^3$).
- $q_{\text{adj}}$ is the signed discharge offset ($\text{m}^3\,\text{s}^{-1}$).
- $q_{\min}$ is the minimum discharge ($\text{m}^3\,\text{s}^{-1}$).
- $86400$ converts flow rates to daily volumes.

An inflow fraction lets the release follow changes in incoming volume directly.

$$
V_{\text{fraction}} = f V_{\text{in}} \qquad \text{8:1.1.14}
$$

where:

- $V_{\text{fraction}}$ is requested daily release ($\text{m}^3$).
- $f$ is the dimensionless inflow multiplier.
- $V_{\text{in}}$ is daily incoming volume ($\text{m}^3$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Fixed discharge | 8:1.1.11 | Direct in `res_hydro` (`case ("rate")`); see known implementation issues below |
| Percentage of principal volume | 8:1.1.12 | Direct in `res_hydro` (`case ("rate_pct")`) |
| Inflow with offset and minimum | 8:1.1.13 | Direct in `res_hydro` (`case ("inflo_rate")`); applies `const` as a lower bound (`max`) |
| Inflow fraction | 8:1.1.14 | Direct in `res_hydro` (`case ("inflo_frac")`) |

All four actions are evaluated inside the release loop ([`res_hydro.f90#L85-L99`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L85-L99)):

[res_hydro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L104-L118)

```fortran
            case ("rate")
              !! release at constant rate
              ht2%flo = ht2%flo + d_tbl%act(iac)%const * 86400.

            case ("rate_pct")
              !! release at percentage of principal volume
              ht2%flo = ht2%flo + d_tbl%act(iac)%const * pvol_m3 / 100.

            case ("inflo_rate")
              !! JK: added functionality to use const2 to reduce/increase inflow variable - const is max release
              ht2%flo = ht2%flo + max (ht1%flo + dtbl_res(id)%act(iac)%const2 * 86400., dtbl_res(id)%act(iac)%const * 86400.)

            case ("inflo_frac")
              !! release at fraction of inflow
              ht2%flo = ht2%flo + ht1%flo * dtbl_res(id)%act(iac)%const
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Requested releases $V_{\text{fixed}}, V_{\text{percent}}, V_{\text{offset}}, V_{\text{fraction}}$ | `ht2%flo` increment | Computed in `res_hydro` per selected [option](../../../../../introduction-1/decision-tables/res_rel.dtl/option.md) via [rel](../../../../../introduction-1/reservoirs/reservoir.res/rel.md) (m³) |
| Primary parameter $q_{\text{fixed}}, P, q_{\min}, f$ | `d_tbl%act(iac)%const` | [const](../../../../../introduction-1/decision-tables/res_rel.dtl/const.md) |
| Discharge offset $q_{\text{adj}}$ | `dtbl_res(id)%act(iac)%const2` | [const2](../../../../../introduction-1/decision-tables/res_rel.dtl/const2.md) (m³/s) |
| Principal storage $V_{\text{pr}}$ | `pvol_m3` | [vol_ps](../../../../../introduction-1/reservoirs/hydrology.res/vol_ps.md) (m³) |
| Daily incoming volume $V_{\text{in}}$ | `ht1%flo` | Routed upstream inflow (`ob(icmd)%hin%flo`, m³) |
| Seconds per day | `86400.` | Built-in conversion factor (s/d) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Releases are multiplied in sub-daily runs:** `rate`, `rate_pct`, `inflo_rate`, and `inflo_frac` add a full daily volume on every pass of the sub-daily loop ([`res_hydro.f90#L85-L118`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L85-L118)) (from source reading).

</details>

### Changes from SWAT 2009

- The SWAT 2009 average annual release method (`IRESCO = 0`, Eqs. 8:1.1.9–8:1.1.12) combined an average release rate with excess storage above the principal and emergency spillways.
- SWAT+ splits those behaviors into independent decision-table actions: fixed-rate and inflow-based rules here, [Drawdown and Emergency Spill Releases](drawdown-and-emergency-spill.md), [Broad-Crested Weir Outflow](broad-crested-weir.md), and [Natural Lake Release](natural-lake-release.md).

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:1.1.5.3, Eqs. 8:1.1.9–8:1.1.12, p. 518. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=547)
