# Harvest Index Override

In harvest operations, the user can supply an explicit target harvest index to specify the fraction of standing biomass or residue targeted by the harvest operation instead of relying solely on the phenological harvest index:

$$
HI_{\text{act}} = HI_{\text{trg}} \qquad \text{5:3.3.3}
$$

where:

- $HI_{\text{act}}$ is actual harvest index.
- $HI_{\text{trg}}$ is the user-specified harvest index override.

In SWAT+, this override is stored in the harvest operation database and used specifically by whole-biomass harvests and surface-residue harvests, rather than grain or tuber harvests (which directly harvest accumulated seed or root organ pools).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 5:3.3.3 Harvest index override | $HI_{\text{act}} = HI_{\text{trg}}$ | **Limited in scope**: applied in `mgt_harvbiomass` and `mgt_harvresidue`, not in `mgt_harvgrain` or `mgt_harvtuber` |

The override is the `hi_ovr` field of the harvest operation record, declared in [`mgt_operations_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operations_module.f90#L110-L117) and read from `harv.ops`. For a biomass harvest, [`mgt_harvbiomass.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvbiomass.f90#L35-L48) multiplies it by the harvest efficiency and applies the product to seed, leaf, and stem alike:

```fortran
      ipl = iplant

      idp = pcom(j)%plcur(ipl)%idplt
      hi_ovr = harvop_db(iharvop)%hi_ovr
      harveff = harvop_db(iharvop)%eff

      !! remove yield from seed, leaf, and stem - using hi_ovr for all parts
      hi_tot = hi_ovr * harveff
      harv_seed = hi_tot * pl_mass(j)%seed(ipl)
      harv_leaf = hi_tot * pl_mass(j)%leaf(ipl)
      harv_stem = hi_tot * pl_mass(j)%stem(ipl)
      pl_yield = harv_seed + harv_leaf + harv_stem

      !! check if above ground > minimum biomass to cut
```

For surface residue removal, [`mgt_harvresidue.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvresidue.f90#L45-L53) reads `harvop_db(iharvop)%hi_ovr` and multiplies it with equipment harvest efficiency `eff` to obtain `net_eff = eff * harv_idx`:

```fortran
      !! prevent the harvest efficiency from being too small
      if (harveff < .00001) then
            eff = harvop_db(iharvop)%eff
      else
            eff = harveff
      endif
      harv_idx = harvop_db(iharvop)%hi_ovr
      bm_min = harvop_db(iharvop)%bm_min
      net_eff = eff * harv_idx
```

Other inputs and state used here: harvest operation type, held in `harvop_db(iharvop)%typ` ([harv\_typ](../../../../introduction-1/management-practices/harv.ops/harv_typ.md) in `harv.ops`); minimum residual biomass ($\text{kg/ha}$), held in `harvop_db(iharvop)%bm_min` ([harv\_bm\_min](../../../../introduction-1/management-practices/harv.ops/harv_bm_min.md) in `harv.ops`).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $HI_{\text{trg}}$ | `harvop_db(iharvop)%hi_ovr` | [harv\_idx](../../../../introduction-1/management-practices/harv.ops/harv_idx.md) in `harv.ops` (applied in `mgt_harvbiomass`, `mgt_harvresidue`) |
| $HI_{\text{act}}$ | `hi_ovr`, `harv_idx` | Local copies in `mgt_harvbiomass` and `mgt_harvresidue` |

### Changes from SWAT 2009

SWAT+ consolidates `HI_TARG` and `HI_OVR` into `harv.ops` (`harvop_db%hi_ovr`) and restricts its use to `biomass` (`mgt_harvbiomass`) and `residue` (`mgt_harvresidue`) harvests, whereas `grain` and `tuber` harvests remove partitioned `seed` and `root` organ pools directly.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §5:3.3.1, Eq. 5:3.3.3 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
