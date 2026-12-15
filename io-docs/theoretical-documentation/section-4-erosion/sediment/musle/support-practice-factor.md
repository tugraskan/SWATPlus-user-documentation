# Support Practice Factor

The support practice factor, $P_{USLE}$, is defined as the ratio of soil loss with a specific support practice to the corresponding loss with up-and-down slope culture (Wischmeier and Smith, 1978). Support practices include contour tillage, stripcropping on the contour, and terrace systems, each requiring stabilized waterways for disposal of excess runoff.

Contour tillage and planting provide nearly complete protection against erosion from storms of low to moderate intensity, but little protection against occasional severe storms that overtop contoured rows. Contouring is most effective on slopes of 3 to 8 percent. Recommended values for $P_{USLE}$ and slope-length limits are summarized below.

Table 4:1-2: $P$ factor values and slope-length limits for contouring (Wischmeier and Smith, 1978).

| Land slope (%) | $P_{USLE}$ | Maximum length (m) |
| --- | --- | --- |
| 1 to 2 | 0.60 | 122 |
| 3 to 5 | 0.50 | 91 |
| 6 to 8 | 0.50 | 61 |
| 9 to 12 | 0.60 | 37 |
| 13 to 16 | 0.70 | 24 |
| 17 to 20 | 0.80 | 18 |
| 21 to 25 | 0.90 | 15 |

Stripcropping alternates contoured strips of sod with equal-width strips of row crop or small grain.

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

Rotation notes: A = 4-year rotation of row crop, small grain with meadow seeding, and 2 years of meadow (a second row crop may replace small grain if meadow is established); B = 4-year rotation of 2 years row crop, winter grain with meadow seeding, and 1 year meadow; C = alternate strips of row crop and winter grain.

Terraces divide hillside slope length into horizontal terrace intervals. When terracing is simulated, the slope length in the topographic factor should equal the terrace interval rather than the full hillslope length.

Table 4:1-4: $P$ factor values for contour-farmed terraced fields (from Wischmeier and Smith, 1978).

| Land slope (%) | Contour $P$ factor (farm planning) | Stripcrop $P$ factor (farm planning) | Graded channels, sod outlets (sediment yield) | Steep backslope, underground outlets (sediment yield) |
| --- | --- | --- | --- | --- |
| 1 to 2 | 0.60 | 0.30 | 0.12 | 0.05 |
| 3 to 8 | 0.50 | 0.25 | 0.10 | 0.05 |
| 9 to 12 | 0.60 | 0.30 | 0.12 | 0.05 |
| 13 to 16 | 0.70 | 0.35 | 0.14 | 0.05 |
| 17 to 20 | 0.80 | 0.40 | 0.16 | 0.06 |
| 21 to 25 | 0.90 | 0.45 | 0.18 | 0.06 |

In SWAT+, $P_{USLE}$ is assigned from conservation practice inputs and may also be dynamically updated by management or land-use decision-table actions as linear functions of HRU slope ($slp$, m/m):

$$P_{USLE} = \begin{cases} 2.7\,slp + 0.26 & \text{(contouring)} \\ 2.32\,slp + 0.36 & \text{(stripcropping; halved for pasture)} \\ 1.4\,slp + 0.13 & \text{(terracing; doubled for sod outlet)} \end{cases}$$

where $P_{USLE}$ is the USLE support practice factor (dimensionless) and $slp$ is HRU land slope ($\text{m/m}$).

### Source Code Implementation

**Classification: Direct input with optional dynamic updates.** SWAT+ initializes `hru(iihru)%lumv%usle_p` from `cons_practice.lum` (`pfac`, defaulting to `1.0`) and updates it dynamically when decision-table land-use actions (`p_factor`, `contour`, `stripcrop`, `terrace`) execute, immediately recomputing `hru(j)%lumv%usle_mult`.

Initial support practice assignment occurs in [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L379):

```fortran
        hru(iihru)%lumv%usle_p = cons_prac(icp)%pfac
```

Dynamic practice updates during simulation execute in [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1074-L1132):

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

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $P_{USLE}$ | `hru(j)%lumv%usle_p` | Initialized from [usle\_p](../../../../introduction-1/landuse-and-management/cons_practice.lum/usle_p.md) in `cons_practice.lum` |
| $slp$ (m/m) | `hru(j)%topo%slope` | [slp](../../../../introduction-1/hydrology/topography.hyd/slp.md) in `topography.hyd` |
| Composite multiplier | `hru(j)%lumv%usle_mult` | Recomputed upon `p_factor`, `contour`, `stripcrop`, or `terrace` actions |

### Related literature

Wischmeier and Smith (1978) established the contouring, stripcropping, and terracing $P_{USLE}$ values and maximum slope-length limits summarized in Tables 4:1-2 to 4:1-4.

### Changes from SWAT 2009

SWAT+ moves support practice specification from `.mgt` into `cons_practice.lum` (`pfac`) and adds runtime decision-table actions (`contour`, `stripcrop`, `terrace`, `p_factor`) that compute $P_{USLE}$ from HRU slope and update `usle_mult` dynamically. Tables 4:1-2 to 4:1-4 are converted from legacy images to native Markdown tables.
