# Filter Strips

A vegetative filter strip intercepts runoff from an upslope drainage area before it enters a receiving stream. Vegetation slows overland flow to promote sediment settling while infiltration drives dissolved-constituent retention. Because concentrated flow directs disproportionate runoff onto a small portion of a field edge, SWAT+ represents a filter strip as two parallel vegetated segments—a broad section occupying 90 percent of the strip area and a heavily loaded section occupying the remaining 10 percent—plus an optional fully channelized bypass that receives zero treatment.

Each treated segment has its own effective drainage-area-to-strip-area ratio, runoff loading depth, and sediment loading rate. Segment-level removal efficiencies are weighted by each segment's share of the contributing field area so that bypassed runoff contributes zero removal.

* [Empirical model development](empirical-model-development.md) — runoff reduction regression developed from VFSMOD simulations.
* [Sediment reduction model](sediment-reduction-model.md) — sediment trapping efficiency as a function of loading and runoff reduction.
* [Nutrient reduction models](nutrient-reduction-models/README.md) — total nitrogen, nitrate, total phosphorus, and soluble phosphorus retention equations.
* [VFS model structure](vfs-model-structure.md) — two-segment drainage-to-strip ratios, channelized bypass, and area-weighted load reduction.

### Model Implementation

Each hydrologic response unit (HRU) links to a filter-strip record through [vfs](../../../../introduction-1/landuse-and-management/landuse.lum/vfs.md) in landuse.lum. Setup reads the [activation flag](../../../../introduction-1/structural-practices/filterstrip.str/flag.md), [whole-field drainage-area-to-strip ratio](../../../../introduction-1/structural-practices/filterstrip.str/fld_vfs.md) (bounded from 0 to 300), [concentrated-flow fraction](../../../../introduction-1/structural-practices/filterstrip.str/con_vfs.md) (default 0.5 when nonpositive, bounded from 0.1 to 0.95), and [channelized bypass fraction](../../../../introduction-1/structural-practices/filterstrip.str/cha_q.md) (bounded from 0 to 0.95). Decision-table [actions](../../../../introduction-1/decision-tables/lum.dtl/act_typ.md) referencing a [filter-strip name](../../../../introduction-1/decision-tables/lum.dtl/fp.md) can also install a strip during simulation.

During daily simulation, the filter-strip routine runs after surface-runoff lag and reduces sediment, particle-size, nutrient, and pesticide loads in place whenever surface runoff exceeds 0.0001 mm; the surface runoff depth itself remains available for downstream routing.

Four suspected defects recorded in the model-issues log affect the filter-strip routine: setup permits an active strip with a zero whole-field area ratio (causing division by zero on runoff days); sediment size-class deductions multiply the removal fraction by the already-reduced bulk sediment yield; section 2 soluble phosphorus assigns its estimate to an unused variable and reuses particulate phosphorus removal instead; and filtered pesticide mass is subtracted twice while only the first deduction returns to topsoil.

### Changes from SWAT 2009

* SWAT+ retains the two-segment vegetative filter strip with channelized bypass, area-weighted efficiency aggregation, and runoff-based nutrient reduction.
* Filter-strip activation and geometry parameters are supplied through named structural records linked from land use, and strips can be installed dynamically through decision tables.

### Related literature

* Neitsch et al. (2011), Section 6:5.1, pp. 411–421, presents the vegetative filter strip equations and structure. Included in the [theory references](../../../references.md). [SWAT 2009 Theoretical Documentation, pp. 419–421](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=446).
* White and Arnold (2009), *Hydrol. Process.* 23:1602–1616, developed the field-scale two-segment filter strip model (included in the [theory references](../../../references.md)). [DOI](https://doi.org/10.1002/hyp.7291).
