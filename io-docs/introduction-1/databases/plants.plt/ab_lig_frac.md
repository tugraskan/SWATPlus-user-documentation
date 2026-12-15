---
description: Lignin fraction of above-ground residue
---

# ab\_lig\_frac

**Code reference:** `pldb(ic)%lig%lig_frac_abg` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_data_module.f90#L11), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_parm_read.f90#L73)).

Column 55. Fraction of above-ground residue that is lignin (source default 0.12). With [carbon](../../basin-1/codes.bsn/carbon.md) `= 2` in codes.bsn it is copied into the residue partition fractions ([`plant_parm_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_parm_read.f90#L114-L121)). Each day, when the soil layer is above 0 °C, [`cbn_rsd_transfer.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/cbn_rsd_transfer.f90#L73-L124) moves the plant's above-ground residue that has been mixed into that layer into the CENTURY pools ([`hru_control.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_control.f90#L396-L404)):

$$
R_{LN} = \frac{L\,M}{N + 10^{-5}}, \qquad f_{\text{met}} = \min\left(0.7,\; \max\left(0.01,\; 0.85 - 0.018\,R_{LN}\right)\right), \qquad f_{\text{lig}} = \min\left(0.8,\; L,\; 1 - f_{\text{met}}\right)
$$

where $L$ is this column (fraction), $M$ and $N$ are the residue mass and its nitrogen (kg/ha), $R_{LN}$ is the lignin-to-nitrogen ratio, $f_{\text{met}}$ is the fraction sent to the metabolic pool, and $f_{\text{lig}}$ is the fraction sent to the lignin pool. The structural pool receives $1 - f_{\text{met}}$, of which $f_{\text{lig}}$ is lignin. The reader also computes structural (`ab_lig_frac / 0.8`) and metabolic fractions, but nothing reads them.

All three lignin columns are on every line, whatever `carbon` is. With carbon off they are read but not used. With [event](../../basin-1/codes.bsn/event.md) not 0, a 55-column NAM line without lignin columns gets 0.12 ([`plant_parm_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_parm_read.f90#L77-L94)).
