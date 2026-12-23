# Pesticide in the Sediment

Pesticide mass in the active benthic sediment layer underlying a reach segment increases through particulate settling from the water column, dissolved downward diffusion when water concentration exceeds pore-water concentration, transfer during low-flow periods, precipitation of dissolved water-column pesticide above solubility limits, and benthic daughter-metabolite production. Bed sediment pesticide mass decreases through benthic degradation, sediment resuspension, upward dissolved diffusion into overlying water, and permanent burial into deeper inactive sediment.

### Source Code Implementation

**Classification: Extended with suspected unit bug (`ch_rtpest` precipitates dissolved excess above `solub * wtrin` and settles water-column mass during low flow `wtrin / 86400 <= 1.e-9`).**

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

By source reading, note a suspected unit mismatch on line 202 (already tracked in `MODEL_ISSUES.md`): `pestdb(jpst)%solub` ($\text{mg/L} = \text{g/m}^3$) multiplied by `wtrin` ($\text{m}^3$) yields grams, which is compared directly against `chpstmass * frsol` ($\text{mg}$), inflating the solubility ceiling by $1000\times$.

Table: SWAT+ benthic sediment transfer controls in `ch_rtpest`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Water solubility ($\text{mg/L}$) | `pestdb(jpst)%solub` | Solubility limit in [solub](../../../../introduction-1/databases/pesticide.pes/solub.md) (`pesticide.pes`) |
| Solubility threshold ($\text{g}$ vs. $\text{mg}$) | `solmax = solub * wtrin` | Compared directly to `chpstmass * frsol` in `ch_rtpest` |
| Insignificant-flow cutoff | `wtrin / 86400. <= 1.e-9` $\text{m}^3/\text{s}$ | Transfers water-column `chpstmass` to `sedpstmass` |

### Related literature

- Chapra, S.C. (1997), *Surface Water-Quality Modeling*.
- Neitsch et al. (2011), *SWAT Theoretical Documentation, Version 2009*, Section 7:4.2.

### Changes from SWAT 2009

SWAT+ computes the benthic solubility precipitation threshold (`solub * wtrin`) inside `ch_rtpest` (missing a $10^3$ conversion to $\text{mg}$) and adds daughter-metabolite accumulation into `ch_benthic`.
