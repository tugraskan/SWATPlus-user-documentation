# Actual Growth

Actual daily plant growth departs from potential growth whenever temperature, soil water deficit, excess soil water (aeration), nutrient deficiency, or salinity stress limits assimilation, and harvest removals can further reflect crop-specific water stress and harvest efficiency. This chapter documents:

- [Growth Constraints](growth-constraints/README.md) — daily stress factor evaluation and basin stress bypass options.
- [Actual Growth](actual-growth/README.md) — combining individual stresses into the daily growth regulation factor and scaling potential biomass and leaf area.
- [Actual Yield](actual-yield/README.md) — water-deficit adjustments to harvest index, harvest efficiency, and harvest index overrides.

### Changes from SWAT 2009

SWAT+ stores each stress as a satisfaction factor, where 1 means no stress, rather than as a stress value. It adds soil aeration and optional salinity to the four stresses of SWAT 2009.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Chapter 5:3. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
