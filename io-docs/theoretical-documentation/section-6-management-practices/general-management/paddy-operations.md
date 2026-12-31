# Paddy Irrigation, Puddling and Weirs

Rice is often grown in a paddy: a flat field with low banks that hold water over the soil. Three operations control the water in the field. Puddling works the wet soil so that it holds water better, a weir sets how deep the water can get, and irrigation refills the field when the water becomes too shallow.

A paddy is simulated as standing water on a hydrologic response unit (HRU). Its daily water balance is described under [Ponds and Wetlands](../../section-8-water-bodies/impoundment-water-routing/ponds-wetlands/README.md).

#### Puddling

Puddling has three effects:

* It can change the conductivity of the upper soil. A lower conductivity slows the [seepage](../../section-8-water-bodies/impoundment-water-routing/ponds-wetlands/seepage.md) of water out of the field.
* It stirs soil into the standing water.
* It mixes the soil and the nutrients in the water and soil.

The sediment in the water after puddling is:

$$
M_{\text{sed}} = 10^{-6}\,C_{\text{sed}}\,V
$$

where:

* $M_{\text{sed}}$ is the mass of sediment in the standing water (metric tons),
* $C_{\text{sed}}$ is the sediment concentration after puddling (mg/L), and
* $V$ is the volume of standing water ($\text{m}^{3}$).

The soil is mixed as described under [Tillage](tillage/README.md). Nitrate, ammonium, phosphorus, and organic nitrogen in the mixed soil are shared between the standing water and the soil, in proportion to the depth of each:

$$
M_{\text{pond}} = A\,Q_{\text{mix}}\,\frac{h}{h + D}
$$

where:

* $M_{\text{pond}}$ is the mass of a nutrient in the standing water after puddling (kg),
* $A$ is the area of the HRU (ha),
* $Q_{\text{mix}}$ is the total mass of the nutrient that is mixed (kg/ha),
* $h$ is the depth of the standing water (mm), and
* $D$ is the mixing depth of the implement (mm).

#### Weir Height

The weir height sets how much water the field holds before it starts to drain:

$$
V_{w} = 10\,A\,H_{w}
$$

where:

* $V_{w}$ is the volume of water held at the height of the weir ($\text{m}^{3}$),
* $A$ is the area of the HRU (ha), and
* $H_{w}$ is the height of the weir above the soil (mm).

Water above the weir drains as described under [Paddy Weir and Emergency Spill](../../section-8-water-bodies/impoundment-water-routing/ponds-wetlands/outflow/paddy-weir-and-emergency-spill.md). Lowering the weir to the soil surface drains the field, for example before harvest.

#### Refilling the Field

When a target depth is set, the field is refilled each time the water falls below 90% of it:

$$
h_{\text{min}} = 0.9\,h_{\text{target}}
$$

where:

* $h_{\text{min}}$ is the depth below which the field is refilled (mm), and
* $h_{\text{target}}$ is the target depth (mm).

The amount requested brings the water back to the target depth, after allowing for the rain of the day. The equation is given under [Inflow](../../section-8-water-bodies/impoundment-water-routing/ponds-wetlands/inflow.md). Part of the water can be lost, as described under [Manual Application of Irrigation](../water-management/irrigation/manual-application-of-irrigation.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Sediment in the water | Unnumbered | Direct for [scheduled](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L600) and [decision-table](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L974) puddling |
| Nutrients in the water | Unnumbered | [Direct](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L169-L174); see known implementation issues below |
| Water held by the weir | Unnumbered | Direct for [scheduled](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L511-L512) and [decision-table](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L944-L946) changes |
| Depth that starts a refill | Unnumbered | [Direct](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L546-L548) for scheduled irrigation |

**Setting up a paddy.** The HRU needs standing water, set up in [wetland.wet](../../../introduction-1/wetlands/wetland.wet/README.md). The operations are listed in [management.sch](../../../introduction-1/landuse-and-management/management.sch/README.md) or [lum.dtl](../../../introduction-1/decision-tables/lum.dtl/README.md):

| Task | [management.sch](../../../introduction-1/landuse-and-management/management.sch/op_typ.md) | [lum.dtl](../../../introduction-1/decision-tables/lum.dtl/act_typ.md) |
| --- | --- | --- |
| Puddling | `pudl` | `puddle` |
| Weir height | `weir` | `weir_height` |
| Irrigation to a target depth | `irrp` | `irrigate` with the name `ponding` |

**Puddling.** The conductivity and the sediment concentration come from [puddle.ops](../../../introduction-1/landuse-and-management/puddle.ops/README.md). A conductivity of zero leaves the current value unchanged. The nutrient concentrations in that file are read but not used. [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L597-L600):

```fortran
            !decrease hydraulic conductivity of upper layer
            if (pudl_db(ipud)%wet_hc>0) hru(j)%wet_hc = pudl_db(ipud)%wet_hc
            !increase sediment concentration in water
            wet(j)%sed = pudl_db(ipud)%sed * wet(j)%flo / 1000000.      ! t = ppm (1 t/1000000 m3) * m3
```

With more than 1 mm of standing water, the soil and water are mixed together. Otherwise, the soil is [tilled as usual](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L609-L617). [`mgt_newtillmix_wet.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L169-L174):

```fortran
        ! update nutreint amount in the ponding water
        wet(jj)%no3  = smix(1) * wet_ob(jj)%depth * 1000. / tdep * hru(jj)%area_ha !kg
        wet(jj)%nh3  = smix(3) * wet_ob(jj)%depth * 1000. / tdep * hru(jj)%area_ha
        wet(jj)%solp = smix(7) * wet_ob(jj)%depth * 1000. / tdep * hru(jj)%area_ha
        wet(jj)%orgn = smix(8) * wet_ob(jj)%depth * 1000. / tdep * hru(jj)%area_ha
        wet(jj)%sedp = smix(9) * wet_ob(jj)%depth * 1000. / tdep * hru(jj)%area_ha
```

**Weir height.** The volume at which emergency spill starts is raised, if needed, to 1.1 times the volume held by the weir. For a [decision table](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L944-L949), the factor is 1.2. [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L510-L515):

```fortran
            !! set weir height and adjust principal spillway storage and depth
            wet_ob(j)%weir_hgt = mgt%op3 / 1000. !weir height, m
            wet_ob(j)%pvol = hru(j)%area_ha * wet_ob(j)%weir_hgt * 10000. !m3
            if (wet_ob(j)%evol < wet_ob(j)%pvol*1.1) then
              wet_ob(j)%evol = wet_ob(j)%pvol * 1.1
            endif
```

**Refilling the field.** A scheduled `irrp` keeps refilling the field until another `irrp` sets the target depth to zero. A negative target takes the depth from [irr.ops](../../../introduction-1/management-practices/irr.ops/README.md). In a decision table, the user sets the depth that starts the irrigation as a condition; see [Auto-Application of Irrigation](../water-management/irrigation/auto-application-of-irrigation.md). [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L546-L548):

```fortran
            else
              hru(j)%irr_hmax = mgt%op3       !target ponding depth, mm
              hru(j)%irr_hmin = hru(j)%irr_hmax * 0.9        !threshold ponding depth, mm
```

Unlike other irrigation, the water that runs off is also [multiplied by the efficiency](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L109-L110).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $M_{\text{sed}}$ | `wet(j)%sed` | Calculated |
| $C_{\text{sed}}$ | `pudl_db(ipud)%sed` | [sed](../../../introduction-1/landuse-and-management/puddle.ops/sed.md) |
| $V$ | `wet(j)%flo` | Volume of standing water |
| $M_{\text{pond}}$ | `wet(jj)%no3`, `%nh3`, `%solp`, `%orgn`, `%sedp` | Calculated |
| $A$ | `hru(j)%area_ha` | Area of the HRU |
| $Q_{\text{mix}}$ | `smix` | Calculated from the soil layers and the implement's [mix_eff](../../../introduction-1/databases/tillage.til/mix_eff.md) |
| $h$ | `wet_ob(jj)%depth * 1000.` | Depth of standing water |
| $D$ | `dtil` | [mix_dp](../../../introduction-1/databases/tillage.til/mix_dp.md) |
| $V_{w}$ | `wet_ob(j)%pvol` | Calculated |
| $H_{w}$ | `mgt%op3` or `d_tbl%act(iac)%const` | [op_data3](../../../introduction-1/landuse-and-management/management.sch/op_data3.md) or [const](../../../introduction-1/decision-tables/lum.dtl/const.md) |
| $h_{\text{target}}$ | `hru(j)%irr_hmax` | [op_data3](../../../introduction-1/landuse-and-management/management.sch/op_data3.md) |
| $h_{\text{min}}$ | `hru(j)%irr_hmin` | Calculated |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (7)</summary>

Puddling with standing water:

* **Soil texture:** The sand, silt, and clay of the mixed soil are [lost instead of put back](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L198-L200). In a test with a mixing efficiency of 0.98, the clay in the top 10 mm fell from 26.2% to 0.5% after one puddling (confirmed by run).
* **Nutrients created:** When the mixing depth ends inside a soil layer, that layer also receives the [share that belongs to the water](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L102-L106). In the same test, this created 11 kg/ha of mineral nitrogen and 5.8 kg/ha of phosphorus (confirmed by run).
* **Nutrients already in the water:** They are added to the mixture and then [set to zero](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L76-L88), so they are lost (from source reading).
* **Phosphorus in the water:** It is taken from the [active mineral phosphorus](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L172) of the soil instead of the dissolved phosphorus (from source reading).

Scheduled irrigation to a target depth:

* **Refills after the first day:** The irrigation efficiency is [set to zero every day](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L235-L239) and not set again. After the first day, water is taken from the source but none reaches the field (confirmed by run).
* **Source of the water:** The target depth is also used as the [number of the source object](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L531). In a test with a channel as the source and a target of 60 mm, the model looked for channel 60 and stopped with an error (confirmed by run).
* **Aquifer as the source:** The volume requested is compared with the [aquifer storage in mm](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L89-L97). In a test with a target of 90 mm, the aquifer lost 99% of its storage and the field received only 2 mm (confirmed by run).

</details>

### Changes from SWAT 2009

* SWAT 2009 simulated rice fields as impounded areas (potholes) that could be closed and released. SWAT+ uses standing water on an HRU with a weir whose height can change.
* Puddling is a new operation. It can change the seepage rate and stirs soil and nutrients into the water.
* A field can be refilled automatically to a target depth.

### Related literature

* Choi, S. K., J. Jeong, and M. K. Kim. (2017). Simulating the effects of agricultural management on water quality dynamics in rice paddies for sustainable rice production: Model development and validation. *Water*, 9(11), 869. [DOI](https://doi.org/10.3390/w9110869)
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 6:2.3, p. 377, [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=404), and Section 8:1.3.6, p. 529, [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=558)
