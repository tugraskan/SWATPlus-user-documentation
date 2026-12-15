# Harvest Index Override

In harvest operations, the user can supply an explicit target harvest index to specify the fraction of standing biomass or residue targeted by the harvest operation instead of relying solely on the phenological harvest index:

$$HI_{\text{act}} = HI_{\text{trg}} \qquad \text{5:3.3.3}$$

where $HI_{\text{act}}$ is actual harvest index and $HI_{\text{trg}}$ is the user-specified harvest index override.

In SWAT+, this override is stored in the harvest operation database and used specifically by whole-biomass harvests and surface-residue harvests, rather than grain or tuber harvests (which directly harvest accumulated seed or root organ pools).

### Source Code Implementation

**Classification: Structural scoping (`hi_ovr` defined in `mgt_operations_module` applies to `mgt_harvbiomass` and `mgt_harvresidue`, not `mgt_harvgrain`/`mgt_harvtuber`).**

The unified `harvest_operation` database record storing `typ`, `hi_ovr` (replacing both legacy `HI_TARG` and `HI_OVR`), `eff`, and `bm_min` is declared in [`mgt_operations_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operations_module.f90#L110-L117):

```fortran
      type harvest_operation
        character (len=40) :: name = ""
        character (len=40) :: typ = ""!none              |grain;biomass;residue;tree;tuber
        real :: hi_ovr = 0.         !(kg/ha)/(kg/ha)   |harvest index target specified at harvest
        real :: eff = 0.            !none              |harvest efficiency: fraction of harvested yield that is removed
                                                       !the remainder becomes residue on the soil surface
        real :: bm_min = 0          !kg/ha             |minimum biomass to allow harvest
      end type harvest_operation
```

For surface residue removal, [`mgt_harvresidue.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_harvresidue.f90#L45-L53) reads `harvop_db(iharvop)%hi_ovr` and multiplies it with equipment harvest efficiency `eff` to obtain `net_eff = eff * harv_idx` (while `mgt_harvbiomass`, owned in [Harvest Operation](../../../section-6-management-practices/general-management/harvest-operation.md), uses `hi_ovr` uniformly across seed, leaf, and stem):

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

Table: SWAT+ harvest index override variables in `harv.ops`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Harvest operation type | `harvop_db(iharvop)%typ` | [harv\_typ](../../../../introduction-1/management-practices/harv.ops/harv_typ.md) in `harv.ops` |
| $HI_{\text{trg}}$ | `harvop_db(iharvop)%hi_ovr` | [harv\_idx](../../../../introduction-1/management-practices/harv.ops/harv_idx.md) in `harv.ops` (applied in `mgt_harvbiomass`, `mgt_harvresidue`) |
| Minimum residual biomass ($\text{kg/ha}$) | `harvop_db(iharvop)%bm_min` | [harv\_bm\_min](../../../../introduction-1/management-practices/harv.ops/harv_bm_min.md) in `harv.ops` |

### Related literature

Harvest index override semantics (Equation 5:3.3.3) follow Neitsch et al. (2011).

### Changes from SWAT 2009

SWAT+ consolidates `HI_TARG` and `HI_OVR` into `harv.ops` (`harvop_db%hi_ovr`) and restricts its use to `biomass` (`mgt_harvbiomass`) and `residue` (`mgt_harvresidue`) harvests, whereas `grain` and `tuber` harvests remove partitioned `seed` and `root` organ pools directly.
