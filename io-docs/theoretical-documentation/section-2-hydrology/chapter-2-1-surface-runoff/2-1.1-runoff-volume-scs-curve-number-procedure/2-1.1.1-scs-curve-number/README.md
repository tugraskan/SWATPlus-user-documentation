# 2:1.1.1 SCS Curve Number

The SCS curve number is a function of the soil’s permeability, land use and antecedent soil water conditions. Typical curve numbers for moisture condition II are listed in tables 2:1-1, 2:1-2 and 2:1-3 for various land covers and soil types (Soil Conservation Service [SCS] Engineering Division, 1986). These values are appropriate for a 5% slope.

Table 2:1-1: Runoff curve numbers for cultivated agricultural lands (from SCS Engineering Division, 1986)

![\* Crop residue cover applies only if residue is on at least 5% of the surface throughout the year.](../../../../../.gitbook/assets/TABLE1.jpg)

![](../../../../../.gitbook/assets/TABLE2.jpg)

Table 2:1-2: Runoff curve numbers for other agricultural lands (from SCS Engineering Division, 1986)

![\[2\] Poor: < 50% ground cover or heavily grazed with no mulch;  Fair:  50 to 75% ground cover and not heavily grazed;  Good:  > 75% ground cover and lightly or only occasionally grazed.
\[3\] Poor:  < 50% ground cover;  Fair:  50 to 75% ground cover;  Good:  > 75% ground cover.
\[4\] Poor: Forest litter, small trees, and brush are destroyed by heavy grazing or regular burning;  Fair:  Woods are grazed but not burned, and some forest litter covers the soil;  Good:  Woods are protected from grazing, and litter and brush adequately cover the soil.](../../../../../.gitbook/assets/TABLE3.jpg)

Table 2:1-3: Runoff curve numbers for urban areas (from SCS Engineering Division, 1986)

![\[5\] In SWAT+, urban impervious areas are linked through land-use definitions rather than legacy HRU flags; see Source Code Implementation below.
\[6\] Poor:  < 50% grass cover;  Fair:  50 to 75% grass cover;  Good:  > 75% grass cover](../../../../../.gitbook/assets/TABLE4.jpg)

See **Source Code Implementation** below for how SWAT+ looks up curve numbers and links urban impervious cover.

## Source Code Implementation

In SWAT+, moisture condition II curve numbers ($CN_2$) for hydrologic groups A–D are read from [`cntable.lum`](../../../../../introduction-1/landuse-and-management/cntable.lum/README.md) by [`cntbl_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cntbl_read.f90#L20-L53). Each HRU selects its starting `cn2(j)` in [`cn2_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cn2_init.f90#L18-L32) using the [cn2](../../../../../introduction-1/landuse-and-management/landuse.lum/cn2.md) pointer in `landuse.lum` and the soil hydrologic group ([hyd\_grp](../../../../../introduction-1/soils/soils.sol/hyd_grp.md) in `soils.sol`).

Legacy SWAT `.hru` flags (`IURBAN`, `URBLU`) are no longer used. Instead, [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L381-L388) matches the [urban](../../../../../introduction-1/landuse-and-management/landuse.lum/urb_ro.md) name in `landuse.lum` against `urban.urb`. When an urban land use is active (`urb_lu > 0`), [`sq_daycn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L43-L55) computes runoff separately for the pervious curve number and a fixed impervious curve number (`cnimp = 98.`) and weights the two using [frac\_dc\_imp](../../../../../introduction-1/databases/urban.urb/frac_dc_imp.md) (`fcimp`).

| Role | Source-code value | Origin |
| --- | --- | --- |
| Curve number table ($CN_2$ by group) | `cn(icn)%cn(1:4)` | [cntable.lum](../../../../../introduction-1/landuse-and-management/cntable.lum/README.md) |
| Land-use curve number pointer | `lum_str(ilum)%cn_lu` | [cn2](../../../../../introduction-1/landuse-and-management/landuse.lum/cn2.md) in `landuse.lum` |
| Soil hydrologic group | `sol(isol)%s%hydgrp` | [hyd\_grp](../../../../../introduction-1/soils/soils.sol/hyd_grp.md) in `soils.sol` |
| Urban land-use pointer | `hru(j)%luse%urb_lu` | [urban](../../../../../introduction-1/landuse-and-management/landuse.lum/urb_ro.md) in `landuse.lum` |
| Directly connected impervious fraction | `urbdb(ulu)%fcimp` | [frac\_dc\_imp](../../../../../introduction-1/databases/urban.urb/frac_dc_imp.md) in `urban.urb` |

## Related literature

- **Inherited from SWAT 2009:** Soil Conservation Service (SCS) Engineering Division (1986) and the [SWAT 2009 Theoretical Documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf) provide reference $CN_2$ tables 2:1-1 through 2:1-3.
