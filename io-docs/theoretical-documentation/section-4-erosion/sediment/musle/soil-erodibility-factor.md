# Soil Erodibility Factor

Some soils erode more easily than others even when all other factors are the same. This difference is termed soil erodibility and is caused by the properties of the soil itself. Wischmeier and Smith (1978) define the soil erodibility factor as the soil loss rate per erosion index unit for a specified soil as measured on a unit plot. A unit plot is 22.1-m (72.6-ft) long, with a uniform length-wise slope of 9-percent, in continuous fallow, tilled up and down the slope. Continuous fallow is defined as land that has been tilled and kept free of vegetation for more than 2 years. The units for the USLE soil erodibility factor in MUSLE are numerically equivalent to the traditional English units of 0.01 (ton acre hr)/(acre ft-ton inch).

Wischmeier and Smith (1978) noted that a soil type usually becomes less erodible with decrease in silt fraction, regardless of whether the corresponding increase is in the sand fraction or clay fraction.

Direct measurement of the erodibility factor is time consuming and costly. Wischmeier et al. (1971) developed a general equation to calculate the soil erodibility factor when the silt and very fine sand content makes up less than 70% of the soil particle size distribution:

$$K_{USLE} = \frac{0.00021\,M^{1.14}\,(12 - OM) + 3.25\,(c_{soilstr} - 2) + 2.5\,(c_{perm} - 3)}{100} \qquad \text{4:1.1.2}$$

where:
* $K_{USLE}$ is the soil erodibility factor ($0.013\text{ metric ton m}^{2}\text{ hr/(m}^{3}\text{ metric ton cm)}$),
* $M$ is the particle-size parameter,
* $OM$ is the percent organic matter (%),
* $c_{soilstr}$ is the soil structure code used in soil classification,
* $c_{perm}$ is the profile permeability class.

The particle-size parameter $M$ is calculated:

$$M = (m_{silt} + m_{vfs})\,(100 - m_c) \qquad \text{4:1.1.3}$$

where $m_{silt}$ is the percent silt content (0.002–0.05 mm diameter particles), $m_{vfs}$ is the percent very fine sand content (0.05–0.10 mm diameter particles), and $m_c$ is the percent clay content (< 0.002 mm diameter particles).

The percent organic matter content $OM$ of a layer can be estimated from organic carbon:

$$OM = 1.72\,orgC \qquad \text{4:1.1.4}$$

where $orgC$ is the percent organic carbon content of the layer (%).

Soil structure refers to the aggregation of primary soil particles into compound particles separated from adjoining aggregates by surfaces of weakness. USDA Soil Survey terminology classifies structure by shape/type and size class:

* **Platy:** particles arranged around a horizontal plane.
* **Prismlike:** particles arranged around a vertical line (prismatic without rounded caps; columnar with rounded caps).
* **Blocklike (polyhedral):** particles arranged around a point (angular blocky with sharp intersections; subangular blocky with mixed rounded/plane faces).
* **Spheroidal (polyhedral):** particles with curved or irregular faces (granular, relatively non-porous; crumb, very porous).

Table 4:1-1: Size classes of soil structure.

| Size Classes | Platy | Prismatic and Columnar | Blocky | Granular |
| --- | --- | --- | --- | --- |
| Very fine | < 1 mm | < 10 mm | < 5 mm | < 1 mm |
| Fine | 1–2 mm | 10–20 mm | 5–10 mm | 1–2 mm |
| Medium | 2–5 mm | 20–50 mm | 10–20 mm | 2–5 mm |
| Coarse | 5–10 mm | 50–100 mm | 20–50 mm | 5–10 mm |
| Very coarse | > 10 mm | > 100 mm | > 50 mm | > 10 mm |

The codes assigned to $c_{soilstr}$ are:

1. very fine granular,
2. fine granular,
3. medium or coarse granular,
4. blocky, platy, prismlike or massive.

Permeability is defined as the capacity of the soil to transmit water and air through the most restricted layer when moist, based on lowest profile saturated hydraulic conductivity. The codes assigned to $c_{perm}$ are:

1. rapid (> 150 mm/hr),
2. moderate to rapid (50–150 mm/hr),
3. moderate (15–50 mm/hr),
4. slow to moderate (5–15 mm/hr),
5. slow (1–5 mm/hr),
6. very slow (< 1 mm/hr).

Williams (1995) proposed an alternative equation based solely on soil texture and organic carbon:

$$K_{USLE} = f_{csand}\,f_{cl-si}\,f_{orgc}\,f_{hisand} \qquad \text{4:1.1.5}$$

where $f_{csand}$ lowers erodibility for high coarse-sand soils, $f_{cl-si}$ lowers erodibility for high clay-to-silt ratios, $f_{orgc}$ reduces erodibility for high organic carbon soils, and $f_{hisand}$ reduces erodibility for extremely high sand soils:

$$f_{csand} = 0.2 + 0.3\exp\!\left[-0.256\,m_s\left(1 - \frac{m_{silt}}{100}\right)\right] \qquad \text{4:1.1.6}$$

$$f_{cl-si} = \left(\frac{m_{silt}}{m_c + m_{silt}}\right)^{0.3} \qquad \text{4:1.1.7}$$

$$f_{orgc} = 1 - \frac{0.25\,orgC}{orgC + \exp(3.72 - 2.95\,orgC)} \qquad \text{4:1.1.8}$$

$$f_{hisand} = 1 - \frac{0.7\left(1 - \dfrac{m_s}{100}\right)}{\left(1 - \dfrac{m_s}{100}\right) + \exp\!\left[-5.51 + 22.9\left(1 - \dfrac{m_s}{100}\right)\right]} \qquad \text{4:1.1.9}$$

where $m_s$ is the percent sand content (0.05–2.00 mm particles), $m_{silt}$ is the percent silt content (0.002–0.05 mm particles), $m_c$ is the percent clay content (< 0.002 mm particles), and $orgC$ is the percent organic carbon content of the layer (%).

### Source Code Implementation

**Classification: Input-supplied parameter.** SWAT+ does not compute Equations 4:1.1.2 to 4:1.1.9 internally during simulation; instead, users supply $K_{USLE}$ directly per soil layer in the soils input file (equations above are background guidance for estimating input values).

Soil layer $K_{USLE}$ values (`soildb(isol)%ly(j)%usle_k`, defaulting to `0.2` in the soil data type) are read directly in [`soil_db_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_db_read.f90#L70-L77), initialized into the HRU soil profile in `soils_init`, and multiplied into `hru(j)%lumv%usle_mult` via layer 1 (`soil(j)%ly(1)%usle_k`):

```fortran
          do j = 1, mlyr
            read (107,*,iostat=eof) soildb(isol)%ly(j)%z, soildb(isol)%ly(j)%bd,             &
                soildb(isol)%ly(j)%awc, soildb(isol)%ly(j)%k, soildb(isol)%ly(j)%cbn,        &
                soildb(isol)%ly(j)%clay, soildb(isol)%ly(j)%silt, soildb(isol)%ly(j)%sand,   &
                soildb(isol)%ly(j)%rock, soildb(isol)%ly(j)%alb, soildb(isol)%ly(j)%usle_k,  &
                soildb(isol)%ly(j)%ec, soildb(isol)%ly(j)%cal, soildb(isol)%ly(j)%ph
            if (eof < 0) exit
          end do
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $K_{USLE}$ | `soil(j)%ly(1)%usle_k` (from `soildb(isol)%ly(j)%usle_k`) | [usle\_k](../../../../introduction-1/soils/soils.sol/usle_k.md) in `soils.sol` (struct default `0.2`) |
| Equations 4:1.1.2–4:1.1.9 | Not computed in SWAT+ | Offline estimation guidance only (Wischmeier et al., 1971; Williams, 1995) |

### Related literature

Wischmeier and Smith (1978) and Wischmeier et al. (1971) defined the standard USLE nomograph and equation for $K_{USLE}$, while Williams (1995) formulated the texture-and-carbon estimation equations used in EPIC.

### Changes from SWAT 2009

As in SWAT 2009, SWAT+ reads `usle_k` directly from the soil layer input rather than computing Equations 4:1.1.2 to 4:1.1.9 during simulation. Note that `usle_mult` multiplies `soil(j)%ly(1)%usle_k` directly without computing sub-equations on the fly; Table 4:1-1 is presented as a native Markdown table.
