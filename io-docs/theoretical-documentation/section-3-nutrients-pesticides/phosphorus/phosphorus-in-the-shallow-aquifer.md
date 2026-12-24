# Phosphorus in the Shallow Aquifer

Groundwater flow entering a channel from the shallow aquifer can carry soluble phosphorus. SWAT+ does not simulate a dynamic soluble P pool in the shallow aquifer. Instead, the user specifies a fixed concentration of soluble P in the aquifer, and the daily soluble P load leaving the aquifer is that concentration multiplied by a water volume:

$$P_{\text{gw}} = \frac{V\, C_{P}}{1000}$$

where:

* $P_{\text{gw}}$ is the soluble P load leaving the aquifer ($\text{kg P}$),
* $V$ is the water volume applied to the load ($\text{m}^{3}$), and
* $C_{P}$ is the fixed aquifer soluble P concentration ($\text{mg P}\,\text{L}^{-1}$).

In SWAT+, this volume is the water entering the aquifer as recharge on that day rather than the groundwater flow leaving it, so the soluble P load follows recharge rather than baseflow. The concentration never changes dynamically during the simulation, and no P is added to or removed from an aquifer P store.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Shallow-aquifer soluble P loading ($P_{\text{gw}}$) | — | Modified from SWAT 2009 (replaces Eq. 3:2.5.1). Multiplies constant concentration `aqu_dat(iaq)%minp` by daily incoming recharge volume `ob(icmd)%hin%flo` ($\text{m}^{3}$) rather than groundwater return flow `aqu_d(iaq)%flo`, and executes identically twice per step. |

The daily soluble P calculation appears twice in [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L173-L175) (after nitrate seepage, and again at [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L273-L275)) with identical assignments:

[`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L173-L175)

```fortran
      !! compute mineral p flow (constant concentration) from aquifer - m^3 * ppm * 1000 kg/m^3 = 1/1000
      aqu_d(iaq)%minp = ob(icmd)%hin%flo * aqu_dat(iaq)%minp / 1000.
      ob(icmd)%hd(1)%solp = aqu_d(iaq)%minp
```

At initialization, `aqu_d(iaq)%minp` is set from the aquifer's initial flow and area in [`aqu_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_initial.f90#L177), though the first daily step overwrites it; calibrating `minp_init` updates `aqu_dat(ielem)%minp` in [`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L947-L949) for daily `aqu_1d_control` calculations:

[`aqu_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_initial.f90#L177-L177)

```fortran
        aqu_d(iaq)%minp = (10. * aqu_d(iaq)%flo * aqu_prm(iaq)%area_ha) * aqu_dat(iaq)%minp / 1000.
```

The aquifer water balance is documented in [Chapter 2:4 Groundwater](../../section-2-hydrology/chapter-2-4-groundwater/README.md) and nitrate in [Nitrate in the Shallow Aquifer](../chapter-3-1-nitrogen/3-1.9-nitrate-in-the-shallow-aquifer.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $P_{\text{gw}}$ | `aqu_d(iaq)%minp`, `ob(icmd)%hd(1)%solp` | Soluble P load passed downstream ($\text{kg P}$) |
| $V$ | `ob(icmd)%hin%flo` | Recharge water volume entering the aquifer object ($\text{m}^{3}$, not return flow `aqu_d(iaq)%flo`) |
| $C_{P}$ | `aqu_dat(iaq)%minp` | [`sol\_p`](../../../introduction-1/aquifers/aquifer.aqu/sol_p.md) in `aquifer.aqu` ($\text{mg P}\,\text{L}^{-1}$, calibratable via `minp_init`) |

### Changes from SWAT 2009

* The fixed concentration is read per aquifer object from `aquifer.aqu` (`sol_p`) rather than `GWSOLP` in `.gw`, and it is multiplied by incoming recharge volume (`ob(icmd)%hin%flo`) instead of groundwater return flow (SWAT 2009 Eq. 3:2.5.1).

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:2.5, Eq. 3:2.5.1. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
