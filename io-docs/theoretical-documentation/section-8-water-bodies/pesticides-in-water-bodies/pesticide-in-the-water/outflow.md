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
| Dissolved pesticide outflow | 8:4.1.9 | Applied in `res_pest` (`ht2%flo * fd1 * tpest1 / res(jres)%flo`, limited to `tpest1`); see known implementation issues below |
| Particulate pesticide outflow | 8:4.1.10 | Applied in `res_pest` after the dissolved outflow; see known implementation issues below |

In [`res_pest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90), dissolved and particulate outflow are evaluated at the end of the daily water-column process sequence using `ht2%flo / res(jres)%flo`:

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

The outgoing pesticide `hcs2%pest = solpesto + sorpesto` is routed downstream, and water-column mass below `1.e-10` is set to zero ([`res_pest.f90#L193-L203`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L193-L203)); see [Mass Balance](../mass-balance.md). Before the reservoir's operational month and year, incoming pesticide passes through unchanged ([`res_control.f90#L262`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L262)). The routine is skipped when stored water is 1 cubic meter or less ([`res_pest.f90#L40`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L40)).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{sol,o}}$ | `respst_d(jres)%pest(ipst)%sol_out = solpesto` | Dissolved pesticide outflow recorded in [`res_pest.f90#L173-L189`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L173-L189) (`kg`) |
| $pst_{\text{sorb,o}}$ | `respst_d(jres)%pest(ipst)%sor_out = sorpesto` | Particulate pesticide outflow recorded in [`res_pest.f90#L182-L190`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L182-L190) (`kg`) |
| $Q$ | `ht2%flo` ($\text{m}^3$) | Daily reservoir outflow volume ([Reservoir Outflow](../../impoundment-water-routing/reservoirs/outflow/README.md)) |
| $F_d$ | `fd1` | Water-column dissolved fraction from [Solid-Liquid Partitioning](solid-liquid-partitioning.md) |
| $F_p$ | `fp1` | Water-column particulate fraction (`1. - fd1`) from [Solid-Liquid Partitioning](solid-liquid-partitioning.md) |
| $pst_{\text{lkwtr}}$ | `tpest1` | Water-column mass sequentially updated after [degradation](degradation.md), [volatilization](volatilization.md), [settling](settling.md), [resuspension](../pesticide-in-the-sediment/resuspension.md), and [diffusion](../pesticide-in-the-sediment/diffusion.md) (`kg`) |
| $V$ | `res(jres)%flo` ($\text{m}^3$) | Post-water-balance stored volume (`> 1.` $\text{m}^3$, [Impoundment Water Routing](../../impoundment-water-routing/README.md)) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Sorbed pesticide outflow is too low:** `solpesto` is removed from `tpest1` before `sorpesto` is computed, so the sorbed share is taken from what is left ([`res_pest.f90#L172-L188`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L172-L188)) (from source reading).
* **The exported share is overstated:** `ht2%flo` is divided by `res(jres)%flo` after outflow, evaporation, and seepage have been removed, not by the storage before release. During a large release the share can exceed the whole mass and is then capped ([`res_control.f90#L178-L199`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L178-L199), [`res_pest.f90#L174-L177`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L174-L177)) (from source reading).

</details>

### Changes from SWAT 2009

- SWAT 2009 (§8:4.1.5, former Equations 8:4.1.14–8:4.1.15, renumbered here to 8:4.1.9–8:4.1.10) evaluated dissolved and particulate outflow simultaneously from a single water-column pesticide mass in mg and reservoir volume.
- SWAT+ zeroes residual water storage below `1.e-10` before routing `hcs2%pest = solpesto + sorpesto` downstream in `kg`, passes incoming pesticide through before the reservoir operates, and skips the routine when stored volume is `<= 1.` cubic meter.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:4.1.5, Eqs. 8:4.1.14–8:4.1.15, p. 555. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=584)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
