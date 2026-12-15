# Phosphorus in the Shallow Aquifer

Groundwater flow entering a channel from the shallow aquifer can carry soluble phosphorus. SWAT+ does not simulate a soluble P pool in the shallow aquifer. Instead, the user specifies a fixed concentration of soluble P in the aquifer, and the daily soluble P load leaving the aquifer is that concentration multiplied by a water volume:

$$P_{gw}=\frac{V\,C_{P}}{1000}$$

where $P_{gw}$ is the soluble P load leaving the aquifer (kg P), $V$ is the water volume that the load is applied to (m$^3$), and $C_{P}$ is the fixed aquifer soluble P concentration (mg P/L). In SWAT+ this volume is the water entering the aquifer as recharge on that day, not the groundwater flow leaving it, so the P load follows recharge rather than baseflow. The concentration never changes during the simulation, and no P is added to or removed from an aquifer P store. The concentration is read from the aquifer input file.

### Source Code Implementation

**Classification: Modified.** SWAT 2009 describes a constant concentration times groundwater flow; SWAT+ applies the constant concentration to incoming recharge flow. The calculation appears twice in the daily aquifer routine ([`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L173-L175), after nitrate seepage, and again at [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L273-L275)) with identical results. This page covers only the P calculation; the aquifer water balance is in [Chapter 2:4 Groundwater](../../section-2-hydrology/chapter-2-4-groundwater/README.md) and nitrate is in [Nitrate in the Shallow Aquifer](../chapter-3-1-nitrogen/3-1.9-nitrate-in-the-shallow-aquifer.md).

[aqu_1d_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L173-L175)

```fortran
      !! compute mineral p flow (constant concentration) from aquifer - m^3 * ppm * 1000 kg/m^3 = 1/1000
      aqu_d(iaq)%minp = ob(icmd)%hin%flo * aqu_dat(iaq)%minp / 1000.
      ob(icmd)%hd(1)%solp = aqu_d(iaq)%minp
```

At initialization the stored value is set from the aquifer's initial flow and area instead ([`aqu_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_initial.f90#L177)); the following daily step overwrites it:

[aqu_initial.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_initial.f90#L177-L177)

```fortran
        aqu_d(iaq)%minp = (10. * aqu_d(iaq)%flo * aqu_prm(iaq)%area_ha) * aqu_dat(iaq)%minp / 1000.
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $C_{P}$ | `aqu_dat(iaq)%minp` | [`sol_p`](../../../introduction-1/aquifers/aquifer.aqu/sol_p.md) in `aquifer.aqu` (mg P/L) |
| $V$ | `ob(icmd)%hin%flo` | Recharge inflow to the aquifer object (m$^3$); not the aquifer return flow `aqu_d(iaq)%flo` |
| $P_{gw}$ | `aqu_d(iaq)%minp`, `ob(icmd)%hd(1)%solp` | Load passed to the downstream object (kg P) |

### Changes from SWAT 2009

* The fixed concentration is read per aquifer object from `aquifer.aqu` (`sol_p`) rather than `GWSOLP` in `.gw`, and it is multiplied by incoming recharge flow instead of groundwater flow.

### Related literature

* Neitsch et al. (2011), Section 3:2.5, describe the constant soluble P concentration in groundwater flow.
