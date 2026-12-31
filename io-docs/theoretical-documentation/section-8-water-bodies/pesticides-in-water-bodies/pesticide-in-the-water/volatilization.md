# Volatilization

Pesticide in the dissolved phase is available for volatilization across the air-water interface. SWAT+ requires the volatilization mass-transfer coefficient $v_v$ directly as a compound property (whereas two-film resistance theory estimates it externally from liquid and gas film velocities, Henry's constant, temperature, and wind speed; Whitman, 1923; Lewis and Whitman, 1924; Chapra, 1997) and evaluates the surface-area-to-volume ratio $SA / V$ through the mean water depth $\text{depth} = V / SA$.

The amount of pesticide removed from the water via volatilization is:

$$pst_{\text{vol,wtr}} = v_v \cdot SA \cdot \frac{F_d \cdot pst_{\text{lkwtr}}}{V} \qquad \text{8:4.1.7}$$

where:

- $pst_{\text{vol,wtr}}$ is the amount of pesticide removed from the water via volatilization ($\text{kg}$),
- $v_v$ is the volatilization mass-transfer coefficient ($\text{m/day}$),
- $SA$ is the water body surface area ($\text{m}^2$),
- $F_d$ is the fraction of water-column pesticide in the dissolved phase (dimensionless),
- $pst_{\text{lkwtr}}$ is the amount of pesticide in the water prior to volatilization ($\text{kg}$), and
- $V$ is the water volume ($\text{m}^3$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Volatilization loss | 8:4.1.7 | Applied to the post-degradation mass in `res_pest` (`aq_volat * fd1 * tpest1 / depth`, with `depth = V / SA`); two-film Eqs. 8:4.1.9–8:4.1.12 are omitted; see known implementation issues below |

In [`res_pest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90), mean reservoir depth `depth` is computed from stored volume and surface area (`SA / V = 1 / depth`), after which volatilization evaluates `pestdb(ipest_db)%aq_volat * fd1 * tpest1 / depth`, limits the loss to `tpest1`, and records `respst_d(jres)%pest(ipst)%volat`:

[res_pest.f90#L51-L52](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L51-L52)

```fortran
        !! calculate average depth of reservoir
        depth = res(jres)%flo / (res_wat_d(jres)%area_ha * 10000.)
```

[res_pest.f90#L89-L97](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L89-L97)

```fortran
        !! determine pesticide lost through volatilization
        volatpst = pestdb(ipest_db)%aq_volat * fd1 * tpest1 / depth
        if (volatpst > tpest1) then
          volatpst = tpest1
          tpest1 = 0.
        else
          tpest1 = tpest1 - volatpst
        end if
        respst_d(jres)%pest(ipst)%volat = volatpst
```

Volatilization runs immediately after degradation, using the surface area and volume left after the reservoir water balance, and only when stored water exceeds 1 cubic meter ([`res_pest.f90#L40`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L40)). Calibrating `pst_aq_volat` updates `aq_volat` directly and takes effect ([`cal_parm_select.f90#L658-L660`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L658-L660)).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{vol,wtr}}$ | `respst_d(jres)%pest(ipst)%volat = volatpst` | Volatilization loss recorded in [`res_pest.f90#L90-L97`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L90-L97) (`kg`) |
| $v_v$ | `pestdb(ipest_db)%aq_volat` ($\text{m/day}$) | Input column [aq\_volat](../../../../introduction-1/databases/pesticide.pes/aq_volat.md) in `pesticide.pes` (calibratable via `pst_aq_volat`) |
| $SA$ | `res_wat_d(jres)%area_ha * 10000.` ($\text{m}^2$) | Daily reservoir surface area ([Surface Area](../../impoundment-water-routing/reservoirs/surface-area.md)), entering via `depth = V / SA` at [`res_pest.f90#L52`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L52) |
| $F_d$ | `fd1` | Water-column dissolved fraction from [Solid-Liquid Partitioning](solid-liquid-partitioning.md) |
| $pst_{\text{lkwtr}}$ | `tpest1` | Post-[degradation](degradation.md) water-column pesticide mass (`kg`) |
| $V$ | `res(jres)%flo` ($\text{m}^3$) | Post-water-balance stored volume (`> 1.` $\text{m}^3$, [Impoundment Water Routing](../../impoundment-water-routing/README.md)), entering via `depth = V / SA` at [`res_pest.f90#L52`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L52) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **More than the dissolved amount can volatilize:** only dissolved pesticide should leave, but `volatpst` is limited to the total water-column mass `tpest1`, not `fd1 * tpest1`, so sorbed pesticide can be removed too ([`res_pest.f90#L89-L97`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L89-L97)) (from source reading).
* **Zero surface area is not guarded:** `depth` is found by dividing by `area_ha * 10000.` without checking that the area is positive ([`res_pest.f90#L51-L52`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L51-L52)) (from source reading).

</details>

### Changes from SWAT 2009

- SWAT 2009 (§8:4.1.3, former Equation 8:4.1.8, renumbered here to 8:4.1.7) included two-film resistance theory Equations 8:4.1.9–8:4.1.12 to estimate $v_v$ from liquid and gas film velocities, Henry's constant, temperature, and wind speed, obtained $v_v$ from per-reservoir `.lwq` inputs (`LKPST_VOL`), and evaluated daily volatilization from start-of-day water-column pesticide mass in mg.
- SWAT+ omits the two-film estimation equations, reads `aq_volat` directly from the shared `pesticide.pes` database (calibratable via `pst_aq_volat`), evaluates `aq_volat * fd1 * tpest1 / depth` sequentially on post-degradation `tpest1` in `kg`.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:4.1.3, Eqs. 8:4.1.8–8:4.1.12, pp. 553–554. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=582)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
- Lewis, W. K., and W. G. Whitman. (1924). Principles of gas absorption. *Industrial and Engineering Chemistry*, 16:1215–1220.
- Whitman, W. G. (1923). The two-film theory of gas adsorption. *Chemical and Metallurgical Engineering*, 29:146–148.
