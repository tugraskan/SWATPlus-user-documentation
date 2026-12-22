# Outflow

Pesticide is exported from the reservoir water body with released outflow in both dissolved and particulate (sediment-sorbed) phases.

The mass of dissolved pesticide removed via outflow is:

$$pst_{\text{sol,o}} = Q \cdot \frac{F_d \cdot pst_{\text{lkwtr}}}{V} \qquad \text{8:4.1.9}$$

where:

- $pst_{\text{sol,o}}$ is the mass of dissolved pesticide removed via outflow ($\text{kg}$),
- $Q$ is the reservoir outflow volume during the day ($\text{m}^3$),
- $F_d$ is the fraction of water-column pesticide in the dissolved phase (dimensionless),
- $pst_{\text{lkwtr}}$ is the mass of pesticide in the water prior to outflow ($\text{kg}$), and
- $V$ is the water volume ($\text{m}^3$).

The mass of particulate pesticide removed via outflow is:

$$pst_{\text{sorb,o}} = Q \cdot \frac{F_p \cdot pst_{\text{lkwtr}}}{V} \qquad \text{8:4.1.10}$$

where:

- $pst_{\text{sorb,o}}$ is the mass of particulate pesticide removed via outflow ($\text{kg}$),
- $Q$ is the reservoir outflow volume during the day ($\text{m}^3$),
- $F_p$ is the fraction of water-column pesticide in the particulate phase (dimensionless),
- $pst_{\text{lkwtr}}$ is the mass of pesticide in the water prior to outflow ($\text{kg}$), and
- $V$ is the water volume ($\text{m}^3$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 8:4.1.9 Dissolved pesticide outflow | $pst_{\text{sol,o}} = Q \cdot (F_d \cdot pst_{\text{lkwtr}}) / V$ | **Implemented with pool cap and post-balance volume in `res_pest`** (`ht2%flo * fd1 * tpest1 / res(jres)%flo` capped at `tpest1`, using post-outflow/post-loss `res(jres)%flo`) |
| 8:4.1.10 Particulate pesticide outflow | $pst_{\text{sorb,o}} = Q \cdot (F_p \cdot pst_{\text{lkwtr}}) / V$ | **Evaluated on `solpesto`-reduced `tpest1` in `res_pest`** (`#L178` deducts `solpesto` before `#L182` evaluates `sorpesto`, lowering `sorpesto` by $(1 - F_d \cdot Q / V)$ or zeroing it if `solpesto` hits the cap) |

In [`res_pest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90), dissolved and particulate outflow are evaluated at the end of the daily water-column process sequence using `ht2%flo / res(jres)%flo`, with `solpesto` deducted from `tpest1` before `sorpesto` is computed:

[res_pest.f90#L172-L190](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L172-L190)

```fortran
        !! calculate soluble pesticide transported out of reservoir
        solpesto = ht2%flo * fd1 * tpest1 / res(jres)%flo
        if (solpesto > tpest1) then
          solpesto = tpest1
          tpest1 = 0.
        else
          tpest1 = tpest1 - solpesto
        end if

        !! calculate sorbed pesticide transported out of reservoir
        sorpesto = ht2%flo * fp1 * tpest1 / res(jres)%flo
        if (sorpesto > tpest1) then
          sorpesto = tpest1
          tpest1 = 0.
        else
          tpest1 = tpest1 - sorpesto
        end if
        respst_d(jres)%pest(ipst)%sol_out = solpesto
        respst_d(jres)%pest(ipst)%sor_out = sorpesto
```

By source reading, four code-level behaviors and suspected defects govern reservoir pesticide outflow:

- **Sequential `solpesto` deduction (`#L178` before `#L182`):** Because [`res_pest.f90#L178`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L178) subtracts `solpesto` from `tpest1` immediately before [`res_pest.f90#L182`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L182) evaluates `sorpesto`, particulate outflow is scaled down by `1 - fd1 * ht2%flo / res(jres)%flo` (or forced to `0.` whenever `solpesto` reaches the `tpest1` cap at [`res_pest.f90#L175-L176`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L175-L176)) instead of being computed from the same pre-outflow `tpest1` as `solpesto`.
- **Post-water-balance volume denominator:** In `res_control`, [`res_control.f90#L178-L199`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L178-L199) adds precipitation and deducts `ht2%flo`, evaporation (`evap`), and seepage (`seep`) from `res(jres)%flo` before calling `res_pest` at [`res_control.f90#L218`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L218). Thus `res(jres)%flo` at [`res_pest.f90#L173`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L173) and [`res_pest.f90#L182`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L182) is end-of-day storage $V_{\text{end}}$ rather than pre-outflow storage ($V_{\text{end}} + Q$). When `ht2%flo` is large relative to `res(jres)%flo`, `ht2%flo / res(jres)%flo` overstates the export fraction and can exceed `1.` even while `res(jres)%flo > 1.` cubic meters, triggering the `tpest1` cap (in contrast to channel routing at [`ch_rtpest.f90#L247`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L247), which divides by `1.e-6 + ht2%flo + ch_stor(jrch)%flo`).
- **Downstream routing, `1.e-10` cleanup, and operational gating:** After computing outflow, [`res_pest.f90#L193-L203`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L193-L203) zeroes residual `tpest1 < 1.e-10`, saves `res_water(jres)%pest(ipst)` and `respst_d(jres)%pest(ipst)%water` (see [Mass Balance](../mass-balance.md)), and sets `hcs2%pest(ipst) = solpesto + sorpesto`, which [`res_control.f90#L219`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L219) and [`res_control.f90#L237-L239`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L237-L239) copy to `obcs(icmd)%hd(1)%pest`. Before the reservoir's operational month and year (`iyres` and `mores` at [`res_control.f90#L43-L44`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L43-L44)), [`res_control.f90#L262`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L262) forwards incoming `obcs(icmd)%hin(1)` unchanged without calling `res_pest`. Once operational, when `res(jres)%flo <= 1.` cubic meters ([`res_pest.f90#L40`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L40)), `res_pest` is skipped, outgoing `hcs2%pest` stays `0.` ([`res_control.f90#L41`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L41)), and `respst_d(jres)` is not zeroed.
- **Unit comment mismatch:** Comments at [`res_pest.f90#L24-L25`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L24-L25) label `solpesto` and `sorpesto` as `mg pst`, whereas [`res_pesticide_module.f90#L7-L8`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pesticide_module.f90#L7-L8), [`res_pesticide_module.f90#L47-L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pesticide_module.f90#L47-L48), and `obcs(icmd)%hd(1)%pest` store and output the same unscaled quantities (`sol_out_kg`, `sor_out_kg`) in `kg`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{sol,o}}$ | `respst_d(jres)%pest(ipst)%sol_out = solpesto` | Dissolved pesticide outflow recorded in [`res_pest.f90#L173-L189`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L173-L189) (`kg`, commented as `mg pst`) |
| $pst_{\text{sorb,o}}$ | `respst_d(jres)%pest(ipst)%sor_out = sorpesto` | Particulate pesticide outflow recorded in [`res_pest.f90#L182-L190`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L182-L190) (`kg`, commented as `mg pst`) |
| $Q$ | `ht2%flo` ($\text{m}^3$) | Daily reservoir outflow volume ([Reservoir Outflow](../../impoundment-water-routing/reservoirs/outflow/README.md)) |
| $F_d$ | `fd1` | Water-column dissolved fraction from [Solid-Liquid Partitioning](solid-liquid-partitioning.md) |
| $F_p$ | `fp1` | Water-column particulate fraction (`1. - fd1`) from [Solid-Liquid Partitioning](solid-liquid-partitioning.md) |
| $pst_{\text{lkwtr}}$ | `tpest1` | Water-column mass sequentially updated after [degradation](degradation.md), [volatilization](volatilization.md), [settling](settling.md), [resuspension](../pesticide-in-the-sediment/resuspension.md), and [diffusion](../pesticide-in-the-sediment/diffusion.md) (`solpesto` deducted before `sorpesto`; `kg`, commented as `mg pst`) |
| $V$ | `res(jres)%flo` ($\text{m}^3$) | Post-water-balance stored volume (`> 1.` $\text{m}^3$, [Impoundment Water Routing](../../impoundment-water-routing/README.md)) |

### Changes from SWAT 2009

SWAT 2009 (§8:4.1.5, former Equations 8:4.1.14–8:4.1.15, renumbered here to 8:4.1.9–8:4.1.10) evaluated dissolved and particulate outflow simultaneously from a single water-column pesticide mass (expressed as $\text{mg pst}$) and reservoir volume. SWAT+ subtracts `solpesto` from `tpest1` before computing `sorpesto`, uses post-water-balance end-of-day storage `res(jres)%flo` in the denominator while capping each export at remaining `tpest1`, zeroes residual water storage below `1.e-10` before routing `hcs2%pest = solpesto + sorpesto` downstream (in `kg`, though inline comments retain `mg pst`), passes incoming constituents straight through prior to `iyres`/`mores`, and skips `res_pest` when stored volume is `<= 1.` cubic meter.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:4.1.5, Eqs. 8:4.1.14–8:4.1.15. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=583)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
