# Bacteria Decay

Bacteria in a water body die off over time. The die-off is described as first-order decay (Bowie et al., 1985): each day, a fraction of the bacteria present the day before is removed, so the concentration declines exponentially.

The rate of die-off depends on water temperature. A rate constant is defined at 20 degrees Celsius and adjusted for the actual water temperature with a temperature adjustment factor. SWAT 2009 applied this to two groups, persistent and less-persistent bacteria, each with its own die-off rate.

### Model Implementation

SWAT+ lets each pathogen in [pathogens.pth](../../../introduction-1/databases/pathogens.pth/README.md) carry a reservoir die-off factor, growth factor and temperature factor, and reads initial reservoir counts through [initial.res](../../../introduction-1/reservoirs/initial.res/README.md). It does not currently apply die-off, growth or routing in water bodies, so reservoir counts stay at their initial values.

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Reservoirs that start later have no initial counts:** a reservoir that begins operating partway through a run never loads its initial pathogen counts, and the counts in its water are left unset (from source reading).
* **Wetland initial settings are not used:** a wetland accepts an initial pathogen setting, but the counts are not loaded into any wetland storage (from source reading).

</details>

### Changes from SWAT 2009

- SWAT 2009's three basin-wide settings (two die-off rates and one temperature factor) are replaced by values for each pathogen, with an added reservoir growth factor.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:5.1, Eqs. 8:5.1.1–8:5.1.4, p. 564. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=593)
- Bowie, G. L., W. B. Mills, D. B. Porcella, C. L. Campbell, J. R. Pagenkopf, G. L. Rupp, K. M. Johnson, P. W. H. Chan, and S. A. Gherini. (1985). *Rates, Constants, and Kinetic Formulations in Surface Water Quality Modeling* (2nd ed.). EPA/600/3-85/040, U.S. Environmental Protection Agency, Athens, GA.
