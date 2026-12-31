# Diffusion

Pesticide in the dissolved phase is available for diffusion, which transfers pesticide between the water and sediment layers. The direction of movement is controlled by the dissolved pesticide concentration, with pesticide moving from areas of higher dissolved concentration to areas of lower dissolved concentration. The amount of pesticide transferred between the water and sediment by diffusion is:

$$pst_{\text{dif}} = \left| v_d \cdot SA \cdot \left( \frac{F_{d,\text{sed}} \cdot pst_{\text{lksed}}}{V_{\text{tot}}} - \frac{F_d \cdot pst_{\text{lkwtr}}}{V} \right) \right| \qquad \text{8:4.2.12}$$

where:

- $pst_{\text{dif}}$ is the amount of pesticide transferred between the water and sediment by diffusion ($\text{kg}$),
- $v_d$ is the rate of diffusion or mixing velocity ($\text{m/day}$),
- $SA$ is the surface area of the water body ($\text{m}^2$),
- $F_{d,\text{sed}}$ is the fraction of total sediment pesticide in the dissolved phase (dimensionless),
- $pst_{\text{lksed}}$ is the amount of pesticide in the sediment ($\text{kg}$),
- $V_{\text{tot}}$ is the volume of the sediment layer ($\text{m}^3$),
- $F_d$ is the fraction of total water-layer pesticide in the dissolved phase (dimensionless),
- $pst_{\text{lkwtr}}$ is the amount of pesticide in the water ($\text{kg}$), and
- $V$ is the volume of water in the water body ($\text{m}^3$).

If $\frac{F_{d,\text{sed}} \cdot pst_{\text{lksed}}}{V_{\text{tot}}} > \frac{F_d \cdot pst_{\text{lkwtr}}}{V}$, $pst_{\text{dif}}$ is transferred from the sediment to the water layer. If $\frac{F_{d,\text{sed}} \cdot pst_{\text{lksed}}}{V_{\text{tot}}} < \frac{F_d \cdot pst_{\text{lkwtr}}}{V}$, $pst_{\text{dif}}$ is transferred from the water to the sediment layer. The dissolved factors $F_{d,\text{sed}}$ and $F_d$ are defined in [solid-liquid partitioning](solid-liquid-partitioning.md) for the sediment layer and [water-column solid-liquid partitioning](../pesticide-in-the-water/solid-liquid-partitioning.md) for the water layer.

The diffusive mixing velocity $v_d$ can be estimated from an empirical formula based on sediment porosity and molecular weight (Chapra, 1997):

$$v_d = \frac{69.35}{365} \cdot \phi \cdot MW^{-2/3} \qquad \text{8:4.2.13}$$

where:

- $v_d$ is the diffusive mixing velocity ($\text{m/day}$),
- $\phi$ is the sediment porosity (dimensionless), and
- $MW$ is the molecular weight of the pesticide compound ($\text{g/mol}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Diffusive exchange | 8:4.2.12 | Calculated in `res_pest` as a signed flux, limited to the pesticide in the source layer |
| Diffusive mixing velocity | 8:4.2.13 | Calculated in `res_initial` with a different formula; see known implementation issues below |

In `res_pest`, surface area cancels out of Equation 8:4.2.12. A positive `difus` moves pesticide from the sediment to the water, and a negative value moves it from the water to the sediment. The benthic dissolved fraction `fd2` is described under [solid-liquid partitioning](solid-liquid-partitioning.md).

[res_pest.f90#L123-L143](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L123-L143)

```fortran
        !! determine pesticide diffusing from sediment to water
        difus = res_ob(jres)%aq_mix(ipst) *                                 &
              (fd2 * tpest2 / pestdb(ipest_db)%ben_act_dep - fd1 * tpest1 / depth)
        if (difus > 0.) then
          if (difus > tpest2) then
            difus = tpest2
            tpest2 = 0.
          else
            tpest2 = tpest2 - Abs(difus)
          end if
          tpest1 = tpest1 + Abs(difus)
        else
          if (Abs(difus) > tpest1) then
            difus = -tpest1
            tpest1 = 0.
          else
            tpest1 = tpest1 - Abs(difus)
          end if
          tpest2 = tpest2 + Abs(difus)
        end if
        respst_d(jres)%pest(ipst)%difus = difus
```

The mixing velocity `aq_mix` is set once, during reservoir initialization:

[res_initial.f90#L106-L114](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L106-L114)

```fortran
          !! initialize pesticides in reservoir water and benthic from input data
          init = res_init(i)%pest
          do ipest = 1, cs_db%num_pests
            ipest_db = cs_db%pest_num(ipest)
            res_water(ires)%pest(ipest) = pest_water_ini(init)%water(ipest)
            res_benthic(ires)%pest(ipest) = pest_water_ini(init)%benthic(ipest)
            !! calculate mixing velocity using molecular weight and porosity
            res_ob(ires)%aq_mix(ipest) = pestdb(ipest_db)%mol_wt * (1. - res_sed(ires)%bd / 2.65)
          end do
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{dif}}$ | `difus` | Calculated in `res_pest` (`kg`) |
| $v_d$ | `res_ob(jres)%aq_mix(ipst)` | Calculated in `res_initial` |
| $SA$ | Cancels | Not used |
| $F_{d,\text{sed}}$ | `fd2` | Calculated in `res_pest` |
| $pst_{\text{lksed}}$ | `tpest2` | Stored benthic mass after settling and resuspension |
| $V_{\text{tot}}$ | Surface area times `ben_act_dep` | Input column [ben\_act\_dep](../../../../introduction-1/databases/pesticide.pes/ben_act_dep.md) in `pesticide.pes` |
| $F_d$ | `fd1` | Calculated in `res_pest` |
| $pst_{\text{lkwtr}}$ | `tpest1` | Stored water-column mass at this step |
| $V$ | Surface area times `depth` | `depth` is stored volume divided by surface area |
| $\phi$ | `1. - res_sed(ires)%bd / 2.65` | Input column [bd](../../../../introduction-1/reservoirs/sediment.res/bd.md) in `sediment.res` |
| $MW$ | `pestdb(ipest_db)%mol_wt` | Input column [mol\_wt](../../../../introduction-1/databases/pesticide.pes/mol_wt.md) in `pesticide.pes` |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (4)</summary>

* **The mixing velocity formula is wrong:** `aq_mix = mol_wt * (1. - bd / 2.65)` leaves out the factor `69.35 / 365` and the exponent `-2/3` on molecular weight ([`res_initial.f90#L113`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L113)). For a molecular weight of 200, the value is tens of thousands of times larger than Equation 8:4.2.13 gives, so the daily transfer is usually limited only by the pesticide in the source layer (from source reading).
* **Another sediment record is used:** bulk density is taken from `res_sed(ires)`, the reservoir's position, instead of its own `sediment.res` record ([`res_initial.f90#L113`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L113)). A table shorter than the number of reservoirs is read past its end (confirmed by run).
* **No diffusion in reservoirs that start later:** initialization skips a reservoir that is not yet operating, and `aq_mix` stays `0.` after it starts ([`res_initial.f90#L92-L93`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L92-L93), [`res_control.f90#L43-L44`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L43-L44)) (from source reading).
* **Active layer depth is not checked:** the sediment concentration divides by `ben_act_dep` with no positive check ([`res_pest.f90#L125`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L125)). A zero depth gives an infinite or invalid result, and a negative depth corrupts the direction of transfer (from source reading).

</details>

### Changes from SWAT 2009

- The diffusive mixing velocity can no longer be entered directly; SWAT+ calculates it from the molecular weight in `pesticide.pes` and the bulk density in `sediment.res`.
- Pesticide mass is carried in kilograms, and the daily transfer is limited to the pesticide in the source layer.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:4.2.4, Eqs. 8:4.2.12–8:4.2.13, pp. 558–559. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=587)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
