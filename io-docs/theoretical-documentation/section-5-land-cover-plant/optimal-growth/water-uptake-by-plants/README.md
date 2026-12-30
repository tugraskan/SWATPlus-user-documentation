# Water Uptake by Plants

The potential water uptake from the soil surface to any depth in the root zone is estimated with the function:

$$w_{\text{up},z} = \frac{E_t}{1 - \exp(-\beta_w)}\,\left[1 - \exp\!\left(-\beta_w\,\frac{z}{z_{\text{root}}}\right)\right] \qquad \text{5:2.2.1}$$

where:

- $w_{\text{up},z}$ is the potential water uptake from the soil surface to a specified depth, $z$, on a given day (mm H₂O)
- $E_t$ is the maximum plant transpiration on a given day (mm H₂O)
- $\beta_w$ is the water-use distribution parameter
- $z$ is the depth from the soil surface (mm)
- $z_{\text{root}}$ is the depth of root development in the soil (mm)

The potential water uptake from any soil layer can be calculated by solving equation 5:2.2.1 for the depth at the top and bottom of the soil layer and taking the difference:

$$w_{\text{up},ly} = w_{\text{up},zl} - w_{\text{up},zu} \qquad \text{5:2.2.2}$$

where:

- $w_{\text{up},ly}$ is the potential water uptake for layer $ly$ (mm H₂O)
- $w_{\text{up},zl}$ is the potential water uptake for the profile to the lower boundary of the soil layer (mm H₂O)
- $w_{\text{up},zu}$ is the potential water uptake for the profile to the upper boundary of the soil layer (mm H₂O)

Since root density is greatest near the soil surface and decreases with depth, the water uptake from the upper layers is assumed to be much greater than that in the lower layers. The water-use distribution parameter, $\beta_w$, is set to 10 in SWAT+. With this value, 50% of the water uptake will occur in the upper 7% of the root zone. Figure 5:2-3 graphically displays the uptake of water at different depths in the root zone.

![Figure 5:2-3: Depth distribution of water uptake](../../../../.gitbook/assets/og3.jpg)

The amount of water uptake that occurs on a given day is a function of the amount of water required by the plant for transpiration, $E_t$, and the amount of water available in the soil, $SW$. Equations 5:2.2.1 and 5:2.2.2 calculate potential water uptake solely as a function of water demand for transpiration and the depth distribution defined in equation 5:2.2.1. SWAT+ modifies the initial potential water uptake from a given soil layer to reflect [soil water availability](impact-of-low-soil-water-content.md) and compensation between layers, which gives the [actual water uptake](actual-water-uptake.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Uptake to a depth | 5:2.2.1 | Implemented |
| Uptake from a layer | 5:2.2.2 | Implemented together with the compensation between layers |

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $w_{\text{up},z}$, $w_{\text{up},zl}$ | `sum` | Calculated for each root-zone layer in `pl_waterup` |
| $w_{\text{up},zu}$ | `sump` | The value for the layer above |
| $w_{\text{up},ly}$ | `wuse` | Before soil water limits |
| $E_t$ | `epmax(ipl)` | The plant's share of potential [transpiration](../../../section-2-hydrology/chapter-2-2-evapotranspiration/2-2.3-actual-evapotranspiration/2-2.3.2-transpiration.md) |
| $\beta_w$ | `uptake%water_dis` | Built-in value of 10 |
| $z$ | `gx` | Bottom of the layer, or the root depth in the deepest rooted layer |
| $z_{\text{root}}$ | `pcom(j)%plg(ipl)%root_dep` | See [Root Development](../potential-growth/root-development.md) |

The value of $\beta_w$ [cannot be changed by the user](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_prm_default.f90#L54-L55). The calculation is repeated for each growing plant in the community, and is skipped when a plant's transpiration demand is near zero.

**Uptake to a depth.** [pl_waterup.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L111-L126):

```fortran
        do k = 1, soil(j)%nly

          if (ir > 0) exit

          if (pcom(j)%plg(ipl)%root_dep <= soil(j)%phys(k)%d) then
            gx = pcom(j)%plg(ipl)%root_dep
            ir = k
          else
            gx = soil(j)%phys(k)%d
          end if

          if (pcom(j)%plg(ipl)%root_dep <= 0.01) then
            sum = epmax(ipl) / uptake%water_norm
          else
            sum = epmax(ipl) * (1. - Exp(-uptake%water_dis * gx / pcom(j)%plg(ipl)%root_dep)) / uptake%water_norm
          end if
```

**Uptake from a layer.** The difference of equation 5:2.2.2 is obtained when the plant's compensation factor is zero; a larger factor moves unmet demand to deeper layers, and the second layer always receives full compensation (see [Actual Water Uptake](actual-water-uptake.md)). [pl_waterup.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L128-L133):

```fortran
          !! let second layer compensate - 10 mm layer causes problems when root depth is shallow
          if (k == 2) then
            wuse = sum      !epco is always 1.0 for second layer
          else
            wuse = sum - sump * (1. - pcom(j)%plcur(ipl)%epco)
          end if
```

### Changes from SWAT 2009

- Potential uptake is calculated separately for each plant in the community, from its share of transpiration and its own root depth.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 5:2.2, Equations 5:2.2.1–5:2.2.2, pp. 326–327. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=352)
