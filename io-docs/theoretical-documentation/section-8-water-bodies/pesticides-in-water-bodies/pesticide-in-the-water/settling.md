# Settling

Pesticide in the particulate phase may be removed from the water column by settling, which transfers sorbed pesticide mass from the water layer to the active benthic sediment layer. In reservoirs, the surface-area-to-volume ratio $SA / V$ enters as the reciprocal of mean water depth $\text{depth} = V / SA$ (see [Volatilization](volatilization.md)).

The mass of pesticide removed from the water due to settling is:

$$pst_{\text{stl,wtr}} = v_s \cdot SA \cdot \frac{F_p \cdot pst_{\text{lkwtr}}}{V} \qquad \text{8:4.1.6}$$

where:

- $pst_{\text{stl,wtr}}$ is the mass of pesticide removed from the water due to settling ($\text{kg}$),
- $v_s$ is the settling velocity ($\text{m/day}$),
- $SA$ is the surface area of the water body ($\text{m}^2$),
- $F_p$ is the fraction of water-column pesticide in the particulate phase (dimensionless),
- $pst_{\text{lkwtr}}$ is the mass of pesticide in the water prior to settling ($\text{kg}$), and
- $V$ is the water volume ($\text{m}^3$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 8:4.1.6 Particulate pesticide settling | $pst_{\text{stl,wtr}} = v_s \cdot SA \cdot (F_p \cdot pst_{\text{lkwtr}}) / V$ | **Implemented with sequential update and total-pool cap in `res_pest`** (`aq_settle * fp1 * tpest1 / depth`, capped at post-degradation/post-volatilization `tpest1`, subtracted from `tpest1`, and added to benthic `tpest2`) |

In [`res_pest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90), settling executes immediately after water-column degradation and volatilization using `depth` from [`res_pest.f90#L52`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L52) (`SA / V = 1 / depth`), caps the flux against remaining `tpest1`, transfers the settled mass into benthic `tpest2`, and logs `respst_d(jres)%pest(ipst)%settle`:

[res_pest.f90#L99-L109](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L99-L109)

```fortran
        !! determine amount of pesticide settling to sediment layer
        setlpst = pestdb(ipest_db)%aq_settle * fp1 * tpest1 / depth
        if (setlpst > tpest1) then
          setlpst = tpest1
          tpest1 = 0.
          tpest2 = tpest2 + setlpst
        else
          tpest1 = tpest1 - setlpst
          tpest2 = tpest2 + setlpst
        end if
        respst_d(jres)%pest(ipst)%settle = setlpst
```

By source reading, five code-level behaviors govern reservoir pesticide settling in `res_pest`:

- **Sequential update and total-pool cap:** Settling operates on post-degradation, post-volatilization `tpest1`. Unlike channel routing, which caps settling at the particulate pool `frsrb * chpstmass` ([`ch_rtpest.f90#L154`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L154)), [`res_pest.f90#L101-L108`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L101-L108) caps `setlpst` against total remaining `tpest1` rather than particulate `fp1 * tpest1`.
- **Immediate addition to benthic storage:** Lines [`104`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L104) and [`107`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L107) add `setlpst` directly to `tpest2` before same-day [resuspension](../pesticide-in-the-sediment/resuspension.md), [diffusion](../pesticide-in-the-sediment/diffusion.md), benthic [degradation](../pesticide-in-the-sediment/degradation.md), and [burial](../pesticide-in-the-sediment/burial.md), so newly settled pesticide participates immediately in benthic fluxes on the same day.
- **Post-water-balance depth and volume gate:** `depth` at [`res_pest.f90#L52`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L52) uses `res(jres)%flo` and `res_wat_d(jres)%area_ha` updated after precipitation, outflow, evaporation, and seepage in [`res_control.f90#L178-L206`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L178-L206). Execution is guarded by `res(jres)%flo > 1.` cubic meters at [`res_pest.f90#L40`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L40) (when `<= 1.` cubic meters, `res_pest` is skipped without zeroing `respst_d`, retaining prior-day diagnostics), and line 52 has no explicit `area_ha > 0.` guard.
- **Input origin and calibration:** [`pest_parm_read.f90#L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_parm_read.f90#L48) reads `aq_settle` (`m/day`, declared at [`pesticide_data_module.f90#L16`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pesticide_data_module.f90#L16)) into `pestdb(ipest_db)%aq_settle`. Calibrating `pst_aq_settle` in [`cal_parm_select.f90#L662-L664`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L662-L664) updates `pestdb(ielem)%aq_settle` directly and takes effect in `res_pest`.
- **Unit comment mismatch:** Comments at [`res_pest.f90#L16-L17`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L16-L17) and [`reservoir_module.f90#L7`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_module.f90#L7) label `tpest1`, `tpest2`, and `setlpst` as `mg pst`, whereas [`res_pesticide_module.f90#L12`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pesticide_module.f90#L12) and [`res_pesticide_module.f90#L52`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pesticide_module.f90#L52) declare and print `respst_d(jres)%pest(ipst)%settle` (`settle_kg`) in `kg`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{stl,wtr}}$ | `respst_d(jres)%pest(ipst)%settle = setlpst` | Settling transfer recorded in [`res_pest.f90#L100-L109`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L100-L109) (`kg`, commented as `mg pst`) |
| $v_s$ | `pestdb(ipest_db)%aq_settle` ($\text{m/day}$) | Input column [aq\_settle](../../../../introduction-1/databases/pesticide.pes/aq_settle.md) in `pesticide.pes` (calibratable via `pst_aq_settle`) |
| $SA$ | `res_wat_d(jres)%area_ha * 10000.` ($\text{m}^2$) | Daily reservoir surface area ([Surface Area](../../impoundment-water-routing/reservoirs/surface-area.md)), entering via `depth = V / SA` at [`res_pest.f90#L52`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L52) |
| $F_p$ | `fp1` | Water-column particulate fraction (`1. - fd1`) from [Solid-Liquid Partitioning](solid-liquid-partitioning.md) |
| $pst_{\text{lkwtr}}$ | `tpest1` | Post-[degradation](degradation.md) and post-[volatilization](volatilization.md) water-column pesticide mass (`kg`, commented as `mg pst`) |
| $V$ | `res(jres)%flo` ($\text{m}^3$) | Post-water-balance stored volume (`> 1.` $\text{m}^3$, [Impoundment Water Routing](../../impoundment-water-routing/README.md)), entering via `depth = V / SA` at [`res_pest.f90#L52`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L52) |

### Changes from SWAT 2009

SWAT 2009 (§8:4.1.4, former Equation 8:4.1.13, renumbered here to 8:4.1.6) obtained the settling velocity from per-reservoir `.lwq` inputs (`LKPST_STL`), evaluated settling from start-of-day water-column pesticide mass (expressed as $\text{mg pst}$), and treated water-column and benthic fluxes independently within the daily step. SWAT+ moves `aq_settle` to the shared `pesticide.pes` database (calibratable via `pst_aq_settle`), evaluates settling sequentially on post-degradation, post-volatilization `tpest1` (in `kg`, though inline comments retain `mg pst`), caps the loss at total remaining `tpest1` rather than only the particulate pool, and adds settled mass immediately to benthic `tpest2` prior to same-day benthic processes.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:4.1.4, Eq. 8:4.1.13. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=583)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
