# Nutrient Reduction Models

In addition to settling sediment and infiltrating runoff, vegetative filter strips retain nutrients by adsorbing them onto vegetation, surface residues, and the soil surface (Barfield et al., 1998). Because VFSMOD does not simulate nutrients directly, SWAT estimates nutrient retention using empirical regressions developed from measured filter-strip experiments as functions of sediment reduction or runoff reduction.

Each nutrient regression is evaluated separately for the broad (90 percent) and heavily loaded (10 percent) strip segments. Contributing-area weighting across the two treated segments (excluding channelized bypass flow) follows the same formula described in [Empirical Model Development](../empirical-model-development.md).

* [Total nitrogen](total-nitrogen.md) — particulate nitrogen retention predicted from sediment reduction.
* [Nitrate nitrogen](nitrate-nitrogen.md) — surface-runoff nitrate retention predicted from runoff reduction.
* [Total phosphorus](total-phosphorus.md) — particulate phosphorus retention predicted from sediment reduction.
* [Soluble phosphorus](soluble-phosphorus.md) — dissolved phosphorus retention predicted from runoff reduction.

### Model Implementation

Each hydrologic response unit (HRU) attaches a filter-strip record via [vfs](../../../../../introduction-1/landuse-and-management/landuse.lum/vfs.md) in landuse.lum, specifying the [activation flag](../../../../../introduction-1/structural-practices/filterstrip.str/flag.md), [field-to-strip ratio](../../../../../introduction-1/structural-practices/filterstrip.str/fld_vfs.md), [concentrated-flow fraction](../../../../../introduction-1/structural-practices/filterstrip.str/con_vfs.md), and [channelized bypass fraction](../../../../../introduction-1/structural-practices/filterstrip.str/cha_q.md). When active and daily surface runoff exceeds 0.0001 mm, the routine evaluates segment runoff reductions using top-layer [saturated hydraulic conductivity](../../../../../introduction-1/soils/soils.sol/soil_k.md), computes segment sediment reductions, and then applies separate clipped (0–100 percent) regressions to organic nitrogen, nitrate, particulate phosphorus (organic plus active and stable mineral pools), and soluble phosphorus. Surface runoff volume itself is left unchanged for downstream routing.

Suspected defects affecting nutrient reduction calculations are recorded in the model-issues log: setup allows an active strip with a zero field-to-strip area ratio (causing division by zero before runoff and nutrient evaluation), and segment 2 soluble phosphorus writes its estimate to an unused variable so the weighted soluble-phosphorus calculation reuses segment 2 particulate-phosphorus removal instead.

### Changes from SWAT 2009

* SWAT+ retains the four nutrient regressions developed from measured filter-strip data, applying the total-nitrogen fit to organic nitrogen and the total-phosphorus fit to particulate phosphorus forms.
* The particulate phosphorus multiplier in SWAT+ is 0.903 rather than the 0.90 printed in SWAT 2009.

### Related literature

* Neitsch et al. (2011), Section 6:5.1.3, pp. 416–419, introduces the four empirical nutrient-reduction regressions. Included in the [theory references](../../../../references.md). [SWAT 2009 Theoretical Documentation, pp. 416–419](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=443).
* White and Arnold (2009) and Barfield et al. (1998) provide the regression development and nutrient-retention background (included in the [theory references](../../../../references.md)).
