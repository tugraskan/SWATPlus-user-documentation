# Support Practice Factor

The support practice factor, $P_{\text{USLE}}$, is defined as the ratio of soil loss with a specific support practice to the corresponding loss with up-and-down slope culture (Wischmeier and Smith, 1978). Support practices include contour tillage, stripcropping on the contour, and terrace systems, each requiring stabilized waterways for the disposal of excess runoff.

Contour tillage and planting provide nearly complete protection against erosion from storms of low to moderate intensity, but little or no protection against occasional severe storms that cause extensive breakovers of contoured rows. Contouring is most effective on slopes of 3 to 8 percent. Recommended values for $P_{\text{USLE}}$ and slope-length limits are given in Table 4:1-2.

Table 4:1-2: $P$ factor values and slope-length limits for contouring (Wischmeier and Smith, 1978).

| Land slope (%) | $P_{\text{USLE}}$ | Maximum length (m) |
| --- | --- | --- |
| 1 to 2 | 0.60 | 122 |
| 3 to 5 | 0.50 | 91 |
| 6 to 8 | 0.50 | 61 |
| 9 to 12 | 0.60 | 37 |
| 13 to 16 | 0.70 | 24 |
| 17 to 20 | 0.80 | 18 |
| 21 to 25 | 0.90 | 15 |

Stripcropping is a practice in which contoured strips of sod are alternated with equal-width strips of row crop or small grain. Recommended values for contour stripcropping are given in Table 4:1-3.

Table 4:1-3: $P$ factor values, maximum strip width, and slope-length limits for contour stripcropping (Wischmeier and Smith, 1978).

| Land slope (%) | Rotation A | Rotation B | Rotation C | Strip width (m) | Maximum length (m) |
| --- | --- | --- | --- | --- | --- |
| 1 to 2 | 0.30 | 0.45 | 0.60 | 40 | 244 |
| 3 to 5 | 0.25 | 0.38 | 0.50 | 30 | 183 |
| 6 to 8 | 0.25 | 0.38 | 0.50 | 30 | 122 |
| 9 to 12 | 0.30 | 0.45 | 0.60 | 24 | 73 |
| 13 to 16 | 0.35 | 0.52 | 0.70 | 24 | 49 |
| 17 to 20 | 0.40 | 0.60 | 0.80 | 18 | 37 |
| 21 to 25 | 0.45 | 0.68 | 0.90 | 15 | 30 |

Rotation notes: A = 4-year rotation of row crop, small grain with meadow seeding, and 2 years of meadow (a second row crop may replace small grain if meadow is established in it); B = 4-year rotation of 2 years row crop, winter grain with meadow seeding, and 1 year meadow; C = alternate strips of row crop and winter grain.

Terraces are a series of horizontal ridges made in a hillside. Broadbase terraces are constructed on gently sloping land and the channel and ridge are cropped the same as the interterrace area. Steep backslope terraces, where the backslope is in sod, are most common on steeper land. Impoundment terraces have underground outlets. Terraces divide the hillslope into segments equal to the horizontal terrace interval (from ridge center to channel center below for broadbase terraces, or from the base of the ridge cultivation line to the base of the frontslope below for steep backslope terraces), which becomes the effective slope length in the topographic factor. Table 4:1-4 applies to broadbase, steep backslope, and level terraces; note that the shorter slope length produces an additional reduction beyond the $P_{\text{USLE}}$ factor itself.

Table 4:1-4: $P$ factor values for contour-farmed terraced fields (from Wischmeier and Smith, 1978).

| Land slope (%) | Contour $P$ factor (farm planning) | Stripcrop $P$ factor (farm planning) | Graded channels, sod outlets (sediment yield) | Steep backslope, underground outlets (sediment yield) |
| --- | --- | --- | --- | --- |
| 1 to 2 | 0.60 | 0.30 | 0.12 | 0.05 |
| 3 to 8 | 0.50 | 0.25 | 0.10 | 0.05 |
| 9 to 12 | 0.60 | 0.30 | 0.12 | 0.05 |
| 13 to 16 | 0.70 | 0.35 | 0.14 | 0.05 |
| 17 to 20 | 0.80 | 0.40 | 0.16 | 0.06 |
| 21 to 25 | 0.90 | 0.45 | 0.18 | 0.06 |

Notes: Slope length is the horizontal terrace interval; listed values are for contour farming with no additional contouring factor applied. Farm-planning columns apply to control of interterrace erosion within soil loss tolerances, whereas sediment-yield columns include entrapment efficiency for estimating offsite sediment delivery.

The user can enter $P_{\text{USLE}}$ directly. SWAT+ can also calculate it from the land slope when contouring, stripcropping, or terracing is adopted during a simulation:

$$P_{\text{USLE}} = \begin{cases} 2.7\,slp + 0.26 & \text{(contouring)} \\ 2.32\,slp + 0.36 & \text{(stripcropping; halved for pasture)} \\ 1.4\,slp + 0.13 & \text{(terracing; doubled for sod outlet)} \end{cases} \qquad \text{4:1.1.13}$$

where:

* $P_{\text{USLE}}$ is the USLE support practice factor (dimensionless), and
* $slp$ is the HRU land slope (m/m).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Support practice factor at startup | None | Input. |
| Support practice factor for a practice adopted during a run | 4:1.1.13 | New in SWAT+. Calculated from HRU slope by decision-table actions; see known implementation issues below. |

At startup, the factor comes from the conservation practice assigned to the HRU's land use:

[`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L379)

```fortran
        hru(iihru)%lumv%usle_p = cons_prac(icp)%pfac
```

A land use with no conservation practice has a factor of [1.0](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_data_module.f90#L52). Tables 4:1-2 to 4:1-4 are guidance for choosing the input value. SWAT+ does not read them.

During a run, four [decision-table actions](../../../../introduction-1/decision-tables/lum.dtl/act_typ.md) can change the factor. The `p_factor` action [sets the value entered by the user](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1076). The other three calculate it from slope. All four then update the multiplier used by [MUSLE](README.md).

Contouring:

[`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1092-L1096)

```fortran
            hru(j)%lumv%usle_p = 2.7 * hru(j)%topo%slope + .26
            !! reset composite usle value - in hydro_init
            rock = Exp(-.053 * soil(j)%phys(1)%rock)
            hru(j)%lumv%usle_mult = rock * soil(j)%ly(1)%usle_k *       &
                                 hru(j)%lumv%usle_p * hru(j)%lumv%usle_ls * 11.8
```

Stripcropping, with the result halved for the `pasture` option:

[`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1107-L1113)

```fortran
            hru(j)%lumv%usle_p = 2.32 * hru(j)%topo%slope + .36
            !! adjust for pasture - above equation is for row crops
            if (d_tbl%act(iac)%file_pointer == "pasture") hru(j)%lumv%usle_p = .5 * hru(j)%lumv%usle_p
            !! reset composite usle value - in hydro_init
            rock = Exp(-.053 * soil(j)%phys(1)%rock)
            hru(j)%lumv%usle_mult = rock * soil(j)%ly(1)%usle_k *       &
                                 hru(j)%lumv%usle_p * hru(j)%lumv%usle_ls * 11.8
```

Terracing, with the result doubled for the `sod_outlet` option:

[`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1124-L1130)

```fortran
            hru(j)%lumv%usle_p = 1.4 * hru(j)%topo%slope + .13
            !! adjust for sod outlet - above equation is for underflow outlet
            if (d_tbl%act(iac)%file_pointer == "sod_outlet") hru(j)%lumv%usle_p = 2. * hru(j)%lumv%usle_p
            !! reset composite usle value - in hydro_init
            rock = Exp(-.053 * soil(j)%phys(1)%rock)
            hru(j)%lumv%usle_mult = rock * soil(j)%ly(1)%usle_k *       &
                                 hru(j)%lumv%usle_p * hru(j)%lumv%usle_ls * 11.8
```

These actions do not change slope length. The effect of a shorter slope between terraces has to be entered separately; see [Topographic Factor](topographic-factor.md). A later land-use change resets the factor to its input value. Calibration of the factor is covered on the [MUSLE](README.md) page.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $P_{\text{USLE}}$ | `hru(j)%lumv%usle_p` | Input: [usle\_p](../../../../introduction-1/landuse-and-management/cons_practice.lum/usle_p.md) in `cons_practice.lum`, or calculated from the equation above |
| $slp$ (m/m) | `hru(j)%topo%slope` | Input: [slp](../../../../introduction-1/hydrology/topography.hyd/slp.md) in `topography.hyd` |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **The calculated factor can exceed 1:** the [equations](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1092-L1126) have no upper limit. The factor passes 1 on slopes steeper than about 27% for contouring, 28% for stripcropping, and 26% for terraces with sod outlets, so the practice increases erosion instead of reducing it (from source reading).
* **Terraces get less protection than the published values:** on a 10% slope, the [terrace equation](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1123-L1126) gives 0.27 for underground outlets and 0.54 for sod outlets. The sediment yield columns of Table 4:1-4 give 0.05 and 0.12 (from source reading).

</details>

### Changes from SWAT 2009

* The factor is entered in the conservation practice file instead of the management file.
* Decision-table actions can change the factor during a run, either to a value the user enters or to one calculated from slope.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:1.1.3, Tables 4:1-2 to 4:1-4, pp. 257–259. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=282)
* Wischmeier, W. H., and D. D. Smith. (1978). *Predicting Rainfall Erosion Losses: A Guide to Conservation Planning*. Agriculture Handbook No. 537, USDA Science and Education Administration.
