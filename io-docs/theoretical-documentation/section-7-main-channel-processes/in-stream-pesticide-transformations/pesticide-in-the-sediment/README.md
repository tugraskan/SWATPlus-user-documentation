# Pesticide in the Sediment

Pesticide mass in the active benthic sediment layer underlying a reach segment increases through particulate settling from the water column, dissolved downward diffusion when water concentration exceeds pore-water concentration, transfer during low-flow periods, precipitation of dissolved water-column pesticide above solubility limits, and benthic daughter-metabolite production. Bed sediment pesticide mass decreases through benthic degradation, sediment resuspension, upward dissolved diffusion into overlying water, and permanent burial into deeper inactive sediment.

Dissolved pesticide above the solubility of the compound transfers from the water to the bed. When a reach has almost no water, all pesticide in the water layer transfers to the bed.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Transfer above the solubility limit | Not an equation | **SWAT+ addition**. The limit is in grams and the pesticide mass is in kilograms (suspected bug). [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L201-L206) |
| Transfer at negligible flow | Not an equation | **SWAT+ addition**. Applies when the reach water volume is below $8.64\times10^{-5}\ \text{m}^3$. [ch_rtpest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L208-L212) |

Following burial in [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L201-L212), any dissolved water-column pesticide exceeding `solmax = pestdb(jpst)%solub * wtrin` precipitates into `sedpstmass`, and when reach flow (`wtrin / 86400.`) falls at or below `1.e-9` $\text{m}^3/\text{s}$, all remaining water-column pesticide moves into `sedpstmass`:

```fortran
          !! verify that water concentration is at or below solubility
          solmax = pestdb(jpst)%solub * wtrin
          if (solmax < chpstmass * frsol) then
            sedpstmass = sedpstmass + (chpstmass * frsol - solmax)
            chpstmass = chpstmass - (chpstmass * frsol - solmax)
          end if

        else
          !!insignificant flow
          sedpstmass = sedpstmass + chpstmass
          chpstmass = 0.
        end if
```

The solubility in mg/L times a volume in cubic meters gives grams, but the code compares the product with a mass in kilograms. This suspected bug makes the limit 1,000 times too high, so the transfer to the bed rarely occurs.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Solubility (mg/L) | `pestdb(jpst)%solub` | [solub](../../../../introduction-1/databases/pesticide.pes/solub.md) in `pesticide.pes` |
| Solubility limit | `solmax` | Solubility times the reach water volume |
| Reach water volume ($\text{m}^3$) | `wtrin` | Inflow plus main-channel storage |

### Changes from SWAT 2009

SWAT+ keeps the single active sediment layer. Daughter compounds formed in the bed are added to it.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:4.2. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Chapra, S.C. 1997. Surface water-quality modeling. McGraw-Hill, Boston.
