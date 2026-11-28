---
description: Fraction of growing season when leaf area begins to decline
---

# hu\_lai\_decl

**Code reference:** `pldb(ic)%dlai` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/plant_data_module.f90#L49)).

After this fraction of the heat units, annuals start losing leaf area ([`pl_leaf_senes.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_leaf_senes.f90#L34-L39)). Perennials with `temp_gro` start a 15-day leaf-drop period ([`pl_leaf_senes.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_leaf_senes.f90#L44-L53)). On SWAT+ dev the leaf mass dropped each day is the day's fractional LAI decline × leaf mass ([`pl_leaf_senes.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_leaf_senes.f90#L58-L68)). Each day of leaf drop it first moves 60% of the leaf's N and P to the stem, leaving 40% in the leaf, and the dropped leaf carries that remaining N and P in proportion to the dropped mass. SWAT+ main instead gave the dropped leaf 0.68 × its mass × the plant N (P) fraction.

{% hint style="warning" %}
For `temp_gro` perennials the dropped carbon is `leaf_tov × leaf C`, and `leaf_tov` is set only for `moisture_gro` plants, so it stays 0 ([`pl_leaf_senes.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_leaf_senes.f90#L69)). On SWAT+ dev the dropped leaf mass therefore reaches surface residue without carbon, and the leaf keeps its carbon. In SWAT+ main the dropped mass also used `leaf_tov`, so these plants lost LAI but dropped no leaf mass. This comes from source reading.
{% endhint %} Leaf area growth also stops at this point ([`pl_leaf_gro.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_leaf_gro.f90#L114)).

Please see the explanation given for parameter [lai\_pot](untitled-15.md) to obtain additional information about this parameter and methods used to measure it.
