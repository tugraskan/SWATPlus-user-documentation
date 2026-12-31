# Soil Erodibility Factor

Some soils erode more easily than others even when all other factors are the same. This difference is termed soil erodibility and is caused by the properties of the soil itself. Wischmeier and Smith (1978) define the soil erodibility factor as the soil loss rate per erosion index unit for a specified soil as measured on a unit plot. A unit plot is 22.1-m (72.6-ft) long, with a uniform length-wise slope of 9-percent, in continuous fallow, tilled up and down the slope. Continuous fallow is defined as land that has been tilled and kept free of vegetation for more than 2 years. The units for the USLE soil erodibility factor in MUSLE are numerically equivalent to the traditional English units of 0.01 (ton acre hr)/(acre ft-ton inch).

Wischmeier and Smith (1978) noted that a soil type usually becomes less erodible with a decrease in silt fraction, regardless of whether the corresponding increase is in the sand fraction or clay fraction.

Direct measurement of the erodibility factor is time consuming and costly. Wischmeier et al. (1971) developed a general equation to calculate the soil erodibility factor when the silt and very fine sand content makes up less than 70% of the soil particle size distribution:

$$K_{\text{USLE}} = \frac{0.00021\,M^{1.14}\,(12 - OM) + 3.25\,(c_{\text{soilstr}} - 2) + 2.5\,(c_{\text{perm}} - 3)}{100} \qquad \text{4:1.1.2}$$

where:

* $K_{\text{USLE}}$ is the soil erodibility factor ($0.013\text{ metric ton m}^{2}\text{ hr/(m}^{3}\text{ metric ton cm)}$),
* $M$ is the particle-size parameter (dimensionless),
* $OM$ is the percent organic matter (%),
* $c_{\text{soilstr}}$ is the soil structure code used in soil classification (dimensionless), and
* $c_{\text{perm}}$ is the profile permeability class (dimensionless).

The particle-size parameter $M$ is calculated:

$$M = (m_{\text{silt}} + m_{\text{vfs}})\,(100 - m_c) \qquad \text{4:1.1.3}$$

where:

* $M$ is the particle-size parameter (dimensionless),
* $m_{\text{silt}}$ is the percent silt content (0.002–0.05 mm diameter particles, %),
* $m_{\text{vfs}}$ is the percent very fine sand content (0.05–0.10 mm diameter particles, %), and
* $m_c$ is the percent clay content (< 0.002 mm diameter particles, %).

The percent organic matter content $OM$ of a layer can be estimated from organic carbon:

$$OM = 1.72\,orgC \qquad \text{4:1.1.4}$$

where:

* $OM$ is the percent organic matter content of the layer (%), and
* $orgC$ is the percent organic carbon content of the layer (%).

Soil structure refers to the aggregation of primary soil particles into compound particles separated from adjoining aggregates by surfaces of weakness. An individual natural soil aggregate is called a ped. Field description of soil structure notes the shape and arrangement of peds (type), the size of peds (class), and the distinctness and durability of visible peds (grade). There are four primary types of soil structure:

* **Platy:** particles arranged around a plane, generally horizontal.
* **Prismlike:** particles arranged around a vertical line and bounded by relatively flat vertical surfaces (prismatic without rounded upper ends; columnar with rounded caps).
* **Blocklike or polyhedral:** particles arranged around a point and bounded by flat or rounded surfaces cast from surrounding peds (angular blocky with planes intersecting at relatively sharp angles; subangular blocky with mixed rounded and plane faces).
* **Spheroidal or polyhedral:** particles arranged around a point and bounded by curved or very irregular faces not accommodated to adjoining aggregates (granular, relatively non-porous; crumb, very porous).

Table 4:1-1: Size classes of soil structure.

| Size Classes | Platy | Prismatic and Columnar | Blocky | Granular |
| --- | --- | --- | --- | --- |
| Very fine | < 1 mm | < 10 mm | < 5 mm | < 1 mm |
| Fine | 1–2 mm | 10–20 mm | 5–10 mm | 1–2 mm |
| Medium | 2–5 mm | 20–50 mm | 10–20 mm | 2–5 mm |
| Coarse | 5–10 mm | 50–100 mm | 20–50 mm | 5–10 mm |
| Very coarse | > 10 mm | > 100 mm | > 50 mm | > 10 mm |

The codes assigned to $c_{\text{soilstr}}$ are:

1. very fine granular,
2. fine granular,
3. medium or coarse granular,
4. blocky, platy, prismlike, or massive.

Permeability is defined as the capacity of the soil to transmit water and air through the most restricted horizon (layer) when moist. The profile permeability classes are based on the lowest saturated hydraulic conductivity in the profile. The codes assigned to $c_{\text{perm}}$ are:

1. rapid (> 150 mm/hr),
2. moderate to rapid (50–150 mm/hr),
3. moderate (15–50 mm/hr),
4. slow to moderate (5–15 mm/hr),
5. slow (1–5 mm/hr),
6. very slow (< 1 mm/hr).

Williams (1995) proposed an alternative equation based on soil texture and organic carbon:

$$K_{\text{USLE}} = f_{\text{csand}}\,f_{\text{cl-si}}\,f_{\text{orgc}}\,f_{\text{hisand}} \qquad \text{4:1.1.5}$$

where:

* $K_{\text{USLE}}$ is the soil erodibility factor ($0.013\text{ metric ton m}^{2}\text{ hr/(m}^{3}\text{ metric ton cm)}$),
* $f_{\text{csand}}$ is the factor giving low erodibility for soils with high coarse-sand contents and high values for soils with little sand (dimensionless),
* $f_{\text{cl-si}}$ is the factor giving low erodibility for soils with high clay-to-silt ratios (dimensionless),
* $f_{\text{orgc}}$ is the factor reducing erodibility for soils with high organic carbon content (dimensionless), and
* $f_{\text{hisand}}$ is the factor reducing erodibility for soils with extremely high sand contents (dimensionless).

The four texture and carbon factors are defined as:

$$f_{\text{csand}} = 0.2 + 0.3\exp\!\left[-0.0256\,m_s\left(1 - \frac{m_{\text{silt}}}{100}\right)\right] \qquad \text{4:1.1.6}$$

where:

* $f_{\text{csand}}$ is the coarse-sand erodibility factor (dimensionless),
* $m_s$ is the percent sand content (0.05–2.00 mm diameter particles, %), and
* $m_{\text{silt}}$ is the percent silt content (0.002–0.05 mm diameter particles, %).

$$f_{\text{cl-si}} = \left(\frac{m_{\text{silt}}}{m_c + m_{\text{silt}}}\right)^{0.3} \qquad \text{4:1.1.7}$$

where:

* $f_{\text{cl-si}}$ is the clay-to-silt erodibility factor (dimensionless),
* $m_{\text{silt}}$ is the percent silt content (0.002–0.05 mm diameter particles, %), and
* $m_c$ is the percent clay content (< 0.002 mm diameter particles, %).

$$f_{\text{orgc}} = 1 - \frac{0.25\,orgC}{orgC + \exp(3.72 - 2.95\,orgC)} \qquad \text{4:1.1.8}$$

where:

* $f_{\text{orgc}}$ is the organic carbon erodibility factor (dimensionless), and
* $orgC$ is the percent organic carbon content of the layer (%).

$$f_{\text{hisand}} = 1 - \frac{0.7\left(1 - \dfrac{m_s}{100}\right)}{\left(1 - \dfrac{m_s}{100}\right) + \exp\!\left[-5.51 + 22.9\left(1 - \dfrac{m_s}{100}\right)\right]} \qquad \text{4:1.1.9}$$

where:

* $f_{\text{hisand}}$ is the high-sand erodibility factor (dimensionless), and
* $m_s$ is the percent sand content (0.05–2.00 mm diameter particles, %).

Equation 4:1.1.5 gives values of $K_{\text{USLE}}$ from about 0.1 to 0.5 (Sharpley and Williams, 1990).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Soil erodibility factor in MUSLE and USLE | None | Input. Uses the value entered for the top soil layer; see known implementation issues below. |
| Estimates of the soil erodibility factor | 4:1.1.2–4:1.1.9 | Not computed. These equations can be used to prepare the input value. |

The factor is entered for each soil layer as [usle\_k](../../../../introduction-1/soils/soils.sol/usle_k.md) in `soils.sol` and [copied to the soil profile](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L91) at startup. Only the top layer affects erosion. It is stored in the multiplier used by [MUSLE](README.md) and [USLE](../usle/README.md):

[`hydro_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L78-L80)

```fortran
      rock = Exp(-.053 * soil(j)%phys(1)%rock)
      hru(j)%lumv%usle_mult = rock * soil(j)%ly(1)%usle_k *       &
                                 hru(j)%lumv%usle_p * hru(j)%lumv%usle_ls * 11.8
```

Calibrating `usle_k` [rebuilds the multiplier](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L330-L335) with the new top-layer value. With the Green & Ampt option, the [overland flow erosion](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ovrsed.f90#L197) calculation reads the top-layer value directly.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $K_{\text{USLE}}$ | `soil(j)%ly(1)%usle_k` | Input: [usle\_k](../../../../introduction-1/soils/soils.sol/usle_k.md) in `soils.sol` |
| All other symbols | Not computed | Used only to estimate $K_{\text{USLE}}$ before a run |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Soft calibration of sediment sets the stored multiplier to zero:** when [sed](../../../../introduction-1/calibration/codes.sft/sed.md) is switched on in `codes.sft`, the slope adjustment in [`calsoft_sed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/calsoft_sed.f90#L197-L199) rebuilds the multiplier with the profile value `soil(iihru)%usle_k` instead of the top-layer value. The profile value [starts at zero](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_module.f90#L84) and is never assigned, so an adjusted HRU has no MUSLE or USLE erosion (from source reading).

</details>

### Changes from SWAT 2009

* The factor is still an input, as in SWAT 2009.
* The coefficient in Equation 4:1.1.6 is given as 0.0256, following the EPIC documentation (Sharpley and Williams, 1990, Eq. 2.96). The SWAT 2009 report prints 0.256, which gives lower values of $K_{\text{USLE}}$.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:1.1.1, Eqs. 4:1.1.2–4:1.1.9, Table 4:1-1, pp. 253–256. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=278)
* Sharpley, A. N., and J. R. Williams (Eds.). (1990). *EPIC—Erosion/Productivity Impact Calculator: 1. Model Documentation*. USDA Agricultural Research Service, Technical Bulletin No. 1768, p. 26. [Report](https://agrilife.org/epicapex/files/2015/05/EpicModelDocumentation.pdf#page=32)
* Williams, J. R. (1995). The EPIC model. In V. P. Singh (Ed.), *Computer Models of Watershed Hydrology* (pp. 909–1000). Water Resources Publications.
* Wischmeier, W. H., C. B. Johnson, and B. V. Cross. (1971). A soil erodibility nomograph for farmland and construction sites. *Journal of Soil and Water Conservation*, 26(5), 189–193.
* Wischmeier, W. H., and D. D. Smith. (1978). *Predicting Rainfall Erosion Losses: A Guide to Conservation Planning*. Agriculture Handbook No. 537, USDA Science and Education Administration.
