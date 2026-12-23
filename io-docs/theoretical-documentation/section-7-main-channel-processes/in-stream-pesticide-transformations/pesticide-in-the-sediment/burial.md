# Burial

Pesticide in the active benthic sediment layer can be permanently lost from the modeled stream system via deep burial beneath accreting sediment. Daily burial removal depends on burial velocity $v_b$ ($\text{m/day}$), active sediment layer thickness $D_{\text{sed}}$ ($\text{m}$), and current benthic pesticide mass $pst_{\text{rchsed}}$ ($\text{mg pst}$):

$$pst_{\text{bur}} = \frac{v_b}{D_{\text{sed}}}\,pst_{\text{rchsed}} \qquad \text{7:4.2.13}$$

where $pst_{\text{bur}}$ is pesticide mass permanently buried per day ($\text{mg pst}$), capped at available active benthic pesticide mass.

### Source Code Implementation

**Classification: Direct implementation (`ch_rtpest` computes daily burial using compound `ben_bury` and `ben_act_dep` from `pesticide.pes`).**

Daily active-bed burial removal (`bury`), bounded by available `sedpstmass`, executes in [`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpest.f90#L192-L199):

```fortran
          !! calculate removal of pesticide from active sediment layer by burial
          chpst%pest(ipest)%bury = pestdb(jpst)%ben_bury * sedpstmass / pestdb(jpst)%ben_act_dep
          if (chpst%pest(ipest)%bury > sedpstmass) then
            chpst%pest(ipest)%bury = sedpstmass
            sedpstmass = 0.
          else
            sedpstmass = sedpstmass - chpst%pest(ipest)%bury
          end if
```

Notice that because `ben_act_dep` is read from `pesticide.pes` without a `> 0.` guard here, entering zero active sediment thickness would divide by zero.

Table 7:4-2: SWAT+ input variables that pertain to pesticide in the sediment layer.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $K_{oc}$ (soil organic-carbon partitioning) | `pestdb(jpst)%koc` | [soil\_ads](../../../../introduction-1/databases/pesticide.pes/soil_ads.md) in `pesticide.pes` |
| $t_{1/2,\text{sed}}$ (benthic half-life, $\text{d}$) | `pestdb(jpst)%ben_hlife` | [ben\_hlife](../../../../introduction-1/databases/pesticide.pes/ben_hlife.md) in `pesticide.pes` |
| $v_r$ (resuspension velocity, $\text{m/d}$) | `pestdb(jpst)%aq_resus` | [aq\_resus](../../../../introduction-1/databases/pesticide.pes/aq_resus.md) in `pesticide.pes` |
| $D_{\text{sed}}$ (active bed thickness, $\text{m}$) | `pestdb(jpst)%ben_act_dep` | [ben\_act\_dep](../../../../introduction-1/databases/pesticide.pes/ben_act_dep.md) in `pesticide.pes` |
| $v_d$ (diffusion mixing velocity, $\text{m/d}$) | `sd_ch%aq_mix` (from `mol_wt`, `ch_bd`) | [mol\_wt](../../../../introduction-1/databases/pesticide.pes/mol_wt.md) in `pesticide.pes` |
| $v_b$ (burial velocity, $\text{m/d}$) | `pestdb(jpst)%ben_bury` | [ben\_bury](../../../../introduction-1/databases/pesticide.pes/ben_bury.md) in `pesticide.pes` |

### Related literature

- Chapra, S.C. (1997), *Surface Water-Quality Modeling*.
- Neitsch et al. (2011), *SWAT Theoretical Documentation, Version 2009*, Section 7:4.2.5 (Equation 7:4.2.13).

### Changes from SWAT 2009

SWAT+ moves burial velocity (`sedpst_bry`) and active sediment depth (`sedpst_act`) from per-reach `.swq` inputs into per-compound `pesticide.pes` parameters (`ben_bury`, `ben_act_dep`), retaining Equation 7:4.2.13 without a travel-time multiplier.
