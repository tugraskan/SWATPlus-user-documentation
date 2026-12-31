# Biological Mixing

Biological mixing is the redistribution of soil constituents by organisms in the soil, such as earthworms. Studies have shown that it can be significant where the soil is only infrequently disturbed. In general, biological mixing increases as management shifts from conventional tillage to conservation tillage to no-till.

Biological mixing redistributes material in the same way as [tillage](README.md), with a mixing efficiency and a mixing depth set by the user. The mixing does not go deeper than the bottom of the soil profile.

When biological mixing is calculated daily, its efficiency also depends on soil temperature and on how recently the soil was tilled. Mixing stops at the first frozen layer. The efficiency used for the day is the average over the layers above that point:

$$
\overline{E} = \frac{1}{D}\sum_i h_i\,E_i\,F(T_i)
$$

where:

* $\overline{E}$ is the biological mixing efficiency for the day (dimensionless),
* $D$ is the mixing depth (mm),
* $h_i$ is the thickness of soil layer $i$ within the mixing depth (mm),
* $E_i$ is the biological mixing efficiency of layer $i$ before the temperature adjustment (dimensionless),
* $F$ is the temperature factor (dimensionless), and
* $T_i$ is the temperature of soil layer $i$ ($^{\circ}\text{C}$).

The temperature factor uses the same curves as organic matter decay; see [Environmental and Tillage Factors](../../../section-3-nutrients-pesticides/carbon/environmental-and-tillage-factors.md).

Tillage disrupts soil organisms. The biological mixing efficiency is zero on the day of a tillage operation and then recovers each day until it is back at the value set by the user:

$$
E_{i,d} = E_{i,d-1} + k\,w_i\,E_{i,0}
$$

where:

* $E_{i,d}$ is the biological mixing efficiency of layer $i$ on day $d$ (dimensionless),
* $E_{i,d-1}$ is the efficiency on the previous day (dimensionless),
* $k$ is the recovery rate (1/day),
* $w_i$ is the soil water content of layer $i$ divided by its field capacity, with a maximum of 1 (dimensionless), and
* $E_{i,0}$ is the undisturbed efficiency of layer $i$ (dimensionless).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Daily mixing efficiency | Unnumbered | Used with the five-pool carbon model, in [`mgt_biomix.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L154-L198); see known implementation issues below |
| Recovery after tillage | Unnumbered | Used with the five-pool carbon model, in [`mgt_biomix.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L133-L144) |

The [carbon](../../../../introduction-1/basin-1/codes.bsn/carbon.md) setting determines how biological mixing is calculated.

**Static soil carbon.** Mixing is calculated [once, at the end of each year](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L339-L342), by the tillage routine. The efficiency is [bio_mix](../../../../introduction-1/hydrology/hydrology.hyd/bio_mix.md). The depth is [fixed at 50 mm](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L100-L104), or the soil depth if that is less. Temperature, frozen layers, and recent tillage are not considered.

**Five-pool carbon model.** Mixing is calculated [daily](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L396-L397). The efficiency and depth come from the `biomix` record in [tillage.til](../../../../introduction-1/databases/tillage.til/README.md). If the file has no such record, the values are [0.2 and 50 mm](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/till_parm_read.f90#L57-L60). That efficiency then applies every day; the example data sets use 0.01.

**Recovery after tillage.** [`mgt_biomix.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L133-L144):

```fortran
            if (tillage_days(jj) > 0.) then
              if (soil(jj)%phys(l)%st >= soil(jj)%phys(l)%fc) then
                consf = bio_consf
              else
                consf = bio_consf * soil(jj)%phys(l)%st / soil(jj)%phys(l)%fc
              endif
              soil(jj)%ly(l)%bmix  =  soil(jj)%ly(l)%bmix + consf * soil(jj)%ly(l)%init_bmix

              if (soil(jj)%ly(l)%bmix > soil(jj)%ly(l)%init_bmix) then
                soil(jj)%ly(l)%bmix = soil(jj)%ly(l)%init_bmix
              endif
              bmix = soil(jj)%ly(l)%bmix
```

The efficiency also returns to its full value when the [effect of the tillage ends](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L146-L158).

**Temperature adjustment.** [`mgt_biomix.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L154-L166):

```fortran
            if (soil(jj)%phys(l)%tmp > 1.e-6) then
              if (soil(jj)%phys(l)%d <= dtil) then
                emix = bmix
                ! Adjust the amount of mixing based on the fcgd temperature function.
                stemp = soil(jj)%phys(l)%tmp
                if (org_con%tmpf == 2) then
                  emix = emix * fcgd(stemp)
                elseif (org_con%tmpf == 3) then
                  emix = emix * (0.9 * (stemp/(stemp + exp(9.93 - 0.312 * stemp))) + 0.1)
                else
                  emix = emix * fcgd(stemp)
                endif
                emix_sum = emix_sum + emix * soil(jj)%phys(l)%thick
```

**Average efficiency.** The sum is divided by the mixing depth. [`mgt_biomix.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L194-L198):

```fortran
          if (dtil > 1.e-6) then
            ! Calculate the weighted average emix. This will apply to both how
            ! much surface residue is mixed into the soil and to how much
            ! mixing occurs within the soil.
            avg_emix = emix_sum/dtil
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\overline{E}$ | `avg_emix` | Calculated |
| $D$ | `dtil` | [mix_dp](../../../../introduction-1/databases/tillage.til/mix_dp.md) of the `biomix` record, limited by the soil depth and by frozen layers |
| $h_i$ | `soil(jj)%phys(l)%thick`, or `dtil - soil(jj)%phys(l-1)%d` for a partly mixed layer | Soil layer depths and mixing depth |
| $E_i$, $E_{i,d}$, $E_{i,d-1}$ | `soil(jj)%ly(l)%bmix` | Calculated |
| $E_{i,0}$ | `soil(jj)%ly(l)%init_bmix` | [mix_eff](../../../../introduction-1/databases/tillage.til/mix_eff.md) of the `biomix` record |
| $F$ | `fcgd(stemp)`, or the option 3 curve | Selected by [tmpf](../../../../introduction-1/carbon/carbon.bsn/tmpf.md) |
| $T_i$ | `soil(jj)%phys(l)%tmp` | Current soil temperature |
| $k$ | `bio_consf` | [bio_consf](../../../../introduction-1/carbon/carbon.bsn/bio_consf.md) |
| $w_i$ | `soil(jj)%phys(l)%st / soil(jj)%phys(l)%fc` | Current soil water and field capacity |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (6)</summary>

* **Residue created each year, static soil carbon:** The yearly mixing uses the tillage routine that [adds surface residue to the soil twice](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L164-L167); see [Tillage](README.md). With an efficiency of 0.2 and layers ending at 10 and 100 mm, 4000 kg/ha of surface residue becomes about 5160 kg/ha (from source reading and a calculation).
* **Residue balance, five-pool carbon model:** Residue is [pooled](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L252-L259) and [removed](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L272-L280) with different fractions, so a small amount is gained or lost each day (from source reading).
* **Partly mixed layer counted twice:** The undisturbed efficiency of a layer that is only partly within the mixing depth is [already reduced](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_nutcarb_init.f90#L251-L259) for that part, and the average [reduces it again](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L176). With a mixing depth of 50 mm and layers ending at 10 and 150 mm, the average is 43 percent of the efficiency entered (from source reading and a calculation).
* **Temperature of a partly mixed layer:** The adjustment uses the temperature of the [layer above](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L167-L176) (from source reading).
* **Frozen layer below the mixing depth:** The check for frozen soil comes [before the check of depth](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L181-L190). If the next layer below the mixing depth is frozen, mixing is spread down to the top of that layer, deeper than the depth entered (from source reading).
* **Pesticides, bacteria, and salts:** They are not mixed. The pesticide step is [switched off](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_biomix.f90#L303-L305) (from source reading).

</details>

### Changes from SWAT 2009

* With static soil carbon, the mixing depth is 50 mm. SWAT 2009 mixed to 300 mm.
* With the five-pool carbon model, mixing is calculated daily. It depends on soil temperature and stops at frozen soil, and it recovers gradually after tillage.
* The biological mixing efficiency of SWAT 2009 (BIOMIX) corresponds to [bio_mix](../../../../introduction-1/hydrology/hydrology.hyd/bio_mix.md) with static soil carbon, and to the `biomix` record in [tillage.til](../../../../introduction-1/databases/tillage.til/README.md) with the five-pool carbon model. The other inputs of Table 6:1-6 are listed under [Tillage](README.md).

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 6:1.6.1, Table 6:1-6, pp. 361–362. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=388)
