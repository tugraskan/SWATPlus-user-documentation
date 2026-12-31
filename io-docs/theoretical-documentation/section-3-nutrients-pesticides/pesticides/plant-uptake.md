# Plant Uptake

Plant roots can take up dissolved pesticide with the water they draw from the soil. SWAT+ calculates this uptake each day for every growing plant and every soil layer from which the plant took water.

The amount taken up depends on how much water the plant extracts, on the share of the pesticide that is dissolved, and on how readily the compound passes into the plant. The share that is dissolved depends on the water in the layer and on how strongly the pesticide is held by soil organic carbon.

The sorption capacity of a soil layer expresses the sorbed pesticide as an equivalent depth of water:

$$S_{ly} = K_{oc}\,\frac{orgC_{ly}}{100}\,\rho_{b,ly}\,\Delta z_{ly} \qquad \text{3:3.4.1}$$

where:

* $S_{ly}$ is the sorption capacity of the layer (millimeters of water)
* $K_{oc}$ is the soil adsorption coefficient of the pesticide, normalized for organic carbon ($\text{m}^{3}\,\text{Mg}^{-1}$)
* $orgC_{ly}$ is the organic carbon content of the layer (%)
* $\rho_{b,ly}$ is the bulk density of the layer ($\text{Mg}\,\text{m}^{-3}$)
* $\Delta z_{ly}$ is the thickness of the layer (millimeters)

The water content used for the dissolved concentration lies between the water left in the layer after plant uptake and the field capacity:

$$SW_{eff,ly} = SW_{ly} + n\,\max\left(0,\;FC_{ly} - SW_{ly}\right) \qquad \text{3:3.4.2}$$

where:

* $SW_{eff,ly}$ is the effective soil water (millimeters)
* $SW_{ly}$ is the soil water above the wilting point after the plant has taken up water (millimeters)
* $FC_{ly}$ is the water content at field capacity above the wilting point (millimeters)
* $n$ is the blending factor set for the pesticide, from 0 (actual water content) to 1 (field capacity) (dimensionless)

The pesticide taken up from the layer is:

$$pst_{up,ly} = f_{up}\,\frac{W_{up,ly}}{SW_{eff,ly} + W_{up,ly} + S_{ly}}\,pst_{s,ly} \qquad \text{3:3.4.3}$$

where:

* $pst_{up,ly}$ is the pesticide taken up by one plant from the layer (kg pst/ha)
* $f_{up}$ is the plant uptake factor of the pesticide (dimensionless)
* $W_{up,ly}$ is the water the plant took from the layer on the day (millimeters)
* $SW_{eff,ly}$ is the effective soil water (millimeters)
* $S_{ly}$ is the sorption capacity of the layer (millimeters of water)
* $pst_{s,ly}$ is the pesticide in the soil layer before uptake by this plant (kg pst/ha)

The amount taken up cannot exceed the amount in the layer, and it is removed from the layer. When several plants grow in an HRU, each one draws from what the plants before it have left.

What happens next is set for each pesticide. It can be treated as permanently lost from the system when the plant takes it up. Otherwise it is stored in the plant, where it does not degrade. Harvest operations remove part of this stored pesticide with the yield, a biomass harvest also returns the share in the clippings to the top soil layer, and killing the plant returns what is left there.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Sorption capacity | 3:3.4.1 | New in SWAT+. Computed per layer in `pest_pl_up`. |
| Effective soil water | 3:3.4.2 | New in SWAT+. Blends post-uptake soil water toward field capacity with `resistance_n`. |
| Uptake | 3:3.4.3 | New in SWAT+. Linear transpiration-stream form, limited to the layer mass. |

The adsorption coefficient, uptake factor, blending factor, and fate of the pesticide are set in the pesticide database, [pesticide.pes](../../../introduction-1/databases/pesticide.pes/README.md). No uptake occurs for a pesticide whose uptake factor is zero.

[`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L515) calls `pest_pl_up` after `pl_community` and plant growth, so `pl_waterup` (called by `pl_community`) has already removed the day's water uptake from each layer. The routine skips plants that are not growing, and layers with less than `1.e-9` kg/ha of pesticide, `1.e-6` mm of soil water, or `1.e-6` mm of plant water uptake. It computes sorption capacity and effective water as follows.

[`pest_pl_up.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pl_up.f90#L66-L73)

```fortran
                kd = pestdb(ipest_db)%koc * soil1(ihru)%cbn(ly) / 100.
                sorb_cap = kd * soil(j)%phys(ly)%bd * soil(j)%phys(ly)%thick

                !! resistance blending: st_eff = st + n * max(0, fc - st)
                !! n=0 -> actual st (default); n=1 -> field capacity
                st_eff = soil(j)%phys(ly)%st                                   &
                         + pestdb(ipest_db)%resistance_n                        &
                         * max(0., soil(j)%phys(ly)%fc - soil(j)%phys(ly)%st)
```

Uptake uses the linear form below. A second, log-ratio form is selected by `pest_uptake_lamshoeft`, a constant set to `.false.` in [`pesticide_data_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pesticide_data_module.f90#L56), so it does not run. The companion constant `pest_uptake_skip_ly1` is also `.false.`, so the surface layer is included.

[`pest_pl_up.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pl_up.f90#L94-L97)

```fortran
                  w_before = st_eff + pcom(j)%plcur(ipl)%uptake(ly) + sorb_cap
                  pest_up = tscf * pcom(j)%plcur(ipl)%uptake(ly)                      &
                            / w_before                                                 &
                            * cs_soil(j)%ly(ly)%pest(k)
```

The mass is limited to what the layer holds, removed from the soil, and either added to the plant pool or not, depending on `harvest_sink`.

[`pest_pl_up.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pl_up.f90#L101-L114)

```fortran
                if (pest_up > cs_soil(j)%ly(ly)%pest(k)) pest_up = cs_soil(j)%ly(ly)%pest(k)
                if (pest_up < 0.) pest_up = 0.

                !! remove from soil, add to plant internal pool and daily accumulator
                cs_soil(j)%ly(ly)%pest(k) = cs_soil(j)%ly(ly)%pest(k) - pest_up
                if (pestdb(ipest_db)%harvest_sink < 0.5) then
                  !! pest enters the plant pool and will be returned to soil on harvest/kill
                  cs_pl(j)%pl_in(ipl)%pest(k) = cs_pl(j)%pl_in(ipl)%pest(k) + pest_up
                else
                  !! sink behavior by design: do not store in pl_in; treat uptake as
                  !! terminal at uptake step and track it through pl_uptake output.
                end if
                !! always track the daily uptake for output purposes
                hpestb_d(j)%pest(k)%pl_uptake = hpestb_d(j)%pest(k)%pl_uptake + pest_up
```

Daily uptake is summed over layers and plants in `hpestb_d(j)%pest(k)%pl_uptake`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $K_{oc}$ | `pestdb(ipest_db)%koc` | [`soil\_ads`](../../../introduction-1/databases/pesticide.pes/soil_ads.md) in `pesticide.pes` |
| $orgC_{ly}$ | `soil1(ihru)%cbn(ly)` | [`carbon`](../../../introduction-1/soils/soils.sol/carbon.md) in `soils.sol` |
| $\rho_{b,ly}$, $\Delta z_{ly}$ | `soil(j)%phys(ly)%bd`, `%thick` | [`bd`](../../../introduction-1/soils/soils.sol/bd.md) and layer depths in `soils.sol` |
| $S_{ly}$ | `sorb_cap` | Calculated |
| $SW_{eff,ly}$, $SW_{ly}$, $FC_{ly}$ | `st_eff`, `soil(j)%phys(ly)%st`, `%fc` | Soil water states |
| $n$ | `pestdb(ipest_db)%resistance_n` | [`resistance\_n`](../../../introduction-1/databases/pesticide.pes/resistance_n.md) in `pesticide.pes` |
| $f_{up}$ | `tscf = pestdb(ipest_db)%pl_uptake` | [`pl\_uptake`](../../../introduction-1/databases/pesticide.pes/pl_uptake.md) in `pesticide.pes` |
| $W_{up,ly}$ | `pcom(j)%plcur(ipl)%uptake(ly)` | Set in [`pl_waterup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L210) |
| $pst_{s,ly}$ | `cs_soil(j)%ly(ly)%pest(k)` | Soil layer pesticide pool |
| $pst_{up,ly}$ | `pest_up` | Calculated |

### Changes from SWAT 2009

* Root uptake of pesticide is a new process. The pesticide chapter of the SWAT 2009 report does not include it.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:3, pp. 221–225. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=245)
