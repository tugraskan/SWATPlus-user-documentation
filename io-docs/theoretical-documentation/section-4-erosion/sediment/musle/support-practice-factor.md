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

In SWAT+, $P_{\text{USLE}}$ is assigned from conservation practice inputs and may also be dynamically updated by management or land-use decision-table actions as linear functions of HRU slope:

$$P_{\text{USLE}} = \begin{cases} 2.7\,slp + 0.26 & \text{(contouring)} \\ 2.32\,slp + 0.36 & \text{(stripcropping; halved for pasture)} \\ 1.4\,slp + 0.13 & \text{(terracing; doubled for sod outlet)} \end{cases} \qquad \text{4:1.1.13}$$

where:

* $P_{\text{USLE}}$ is the USLE support practice factor (dimensionless), and
* $slp$ is the HRU land slope (m/m).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Support practice factor | 4:1.1.13 | Direct input with optional dynamic updates. Initializes `usle_p` from `cons_practice.lum` and evaluates slope-based updates on `contour`, `stripcrop`, and `terrace` decision-table actions. |

SWAT+ initializes `hru(iihru)%lumv%usle_p` from `cons_practice.lum` (`pfac`, struct default `1.0` in [`landuse_data_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_data_module.f90#L52)) in [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L379):

[`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L379)

```fortran
        hru(iihru)%lumv%usle_p = cons_prac(icp)%pfac
```

Dynamic practice updates during simulation execute in [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1074-L1132) (`p_factor`, `contour`, `stripcrop`, and `terrace` actions), each immediately recomputing `hru(j)%lumv%usle_mult`:

[`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1074-L1132)

```fortran
            p_factor = hru(j)%lumv%usle_p
            !! set new p factor
            hru(j)%lumv%usle_p = d_tbl%act(iac)%const
            !! reset composite usle value - in hydro_init
            rock = Exp(-.053 * soil(j)%phys(1)%rock)
            hru(j)%lumv%usle_mult = rock * soil(j)%ly(1)%usle_k *       &
                                 hru(j)%lumv%usle_p * hru(j)%lumv%usle_ls * 11.8
            !! write to new landuse change file
            write (3612,*) j, time%yrc, time%mo, time%day_mo,  "     P_FACTOR",        &
                    "  null           null",  p_factor, hru(j)%lumv%usle_p

          !land use change - contouring
          case ("contour")
            j = d_tbl%act(iac)%ob_num
            if (j == 0) j = ob_cur

            p_factor = hru(j)%lumv%usle_p
            !! set new p factor as function of slope - from cons_practice.lum relationship
            hru(j)%lumv%usle_p = 2.7 * hru(j)%topo%slope + .26
            !! reset composite usle value - in hydro_init
            rock = Exp(-.053 * soil(j)%phys(1)%rock)
            hru(j)%lumv%usle_mult = rock * soil(j)%ly(1)%usle_k *       &
                                 hru(j)%lumv%usle_p * hru(j)%lumv%usle_ls * 11.8
            write (3612,*) j, time%yrc, time%mo, time%day_mo,  "      CONTOUR ",        &
                    "  null           null",  p_factor, hru(j)%lumv%usle_p

          !land use change - strip cropping
          case ("stripcrop")
            j = d_tbl%act(iac)%ob_num
            if (j == 0) j = ob_cur

            p_factor = hru(j)%lumv%usle_p
            !! set new p factor as function of slope - from cons_practice.lum relationship
            hru(j)%lumv%usle_p = 2.32 * hru(j)%topo%slope + .36
            !! adjust for pasture - above equation is for row crops
            if (d_tbl%act(iac)%file_pointer == "pasture") hru(j)%lumv%usle_p = .5 * hru(j)%lumv%usle_p
            !! reset composite usle value - in hydro_init
            rock = Exp(-.053 * soil(j)%phys(1)%rock)
            hru(j)%lumv%usle_mult = rock * soil(j)%ly(1)%usle_k *       &
                                 hru(j)%lumv%usle_p * hru(j)%lumv%usle_ls * 11.8
            write (3612,*) j, time%yrc, time%mo, time%day_mo,  "    STRIPCROP ",        &
                    "  null           null",  p_factor, hru(j)%lumv%usle_p

          !land use change
          case ("terrace")
            j = d_tbl%act(iac)%ob_num
            if (j == 0) j = ob_cur

            p_factor = hru(j)%lumv%usle_p
            !! set new p factor as function of slope - from cons_practice.lum relationship
            hru(j)%lumv%usle_p = 1.4 * hru(j)%topo%slope + .13
            !! adjust for sod outlet - above equation is for underflow outlet
            if (d_tbl%act(iac)%file_pointer == "sod_outlet") hru(j)%lumv%usle_p = 2. * hru(j)%lumv%usle_p
            !! reset composite usle value - in hydro_init
            rock = Exp(-.053 * soil(j)%phys(1)%rock)
            hru(j)%lumv%usle_mult = rock * soil(j)%ly(1)%usle_k *       &
                                 hru(j)%lumv%usle_p * hru(j)%lumv%usle_ls * 11.8
            write (3612,*) j, time%yrc, time%mo, time%day_mo,  "      TERRACE ",        &
                    "  null           null",  p_factor, hru(j)%lumv%usle_p
```

From source reading, [`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L88-L90) updates `hru(ielem)%lumv%usle_p` during hard calibration without recomputing `hru(ielem)%lumv%usle_mult`, so calibrating `usle_p` alone leaves daily MUSLE and USLE predictions in [`ero_ysed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L51-L55) unchanged.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $P_{\text{USLE}}$ | `hru(j)%lumv%usle_p` | Initialized from [usle\_p](../../../../introduction-1/landuse-and-management/cons_practice.lum/usle_p.md) in `cons_practice.lum` (struct default `1.0`) |
| $slp$ (m/m) | `hru(j)%topo%slope` | [slp](../../../../introduction-1/hydrology/topography.hyd/slp.md) in `topography.hyd` |

### Changes from SWAT 2009

* Moves support practice factor specification from the management file into the conservation practice lookup file.
* Adds runtime decision-table actions for direct factor replacement, contouring, stripcropping, and terracing that compute $P_{\text{USLE}}$ as linear functions of HRU slope (Eq. 4:1.1.13) and dynamically rebuild the composite MUSLE multiplier.
* Converts Tables 4:1-2 through 4:1-4 from static images to native Markdown tables.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:1.1, Tables 4:1-2 to 4:1-4, pp. 257–259. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=282)
* Wischmeier, W. H., and D. D. Smith. (1978). *Predicting Rainfall Erosion Losses: A Guide to Conservation Planning*. Agriculture Handbook No. 537, USDA Science and Education Administration.
