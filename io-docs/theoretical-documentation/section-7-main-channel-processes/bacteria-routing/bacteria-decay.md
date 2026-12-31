# Bacteria Decay

Bacteria die off as water carries them downstream. SWAT 2009 represents this with first-order decay, in which a constant fraction of the remaining bacteria dies in each unit of time (Bowie et al., 1985). It follows a persistent group and a less persistent group separately, each with its own die-off rate.

The die-off rate depends on water temperature. Each rate is entered at 20 °C and multiplied by a temperature factor raised to the difference between the water temperature and 20 °C, so that die-off changes as the water warms or cools. The equations are given in the theory report cited below.

### Model Implementation

The inputs intended for channel die-off are the stream die-off rate [do_stream](../../../introduction-1/databases/pathogens.pth/do_stream.md) and the temperature factor [t_adj](../../../introduction-1/databases/pathogens.pth/t_adj.md) in pathogens.pth.

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Die-off never runs:** A die-off calculation over the travel time through the channel is written, but its condition is never met, so the stream die-off rate and temperature factor have no effect (from source reading).
* **Bacteria are not carried through channels:** Loads leaving land areas are set to zero before they reach the stream, and channel outflow carries no bacteria (from source reading).

</details>

### Changes from SWAT 2009

* The inputs are set for each pathogen in pathogens.pth instead of for one persistent and one less persistent group.

### Related literature

* Bowie, G. L., W. B. Mills, D. B. Porcella, C. L. Campbell, J. R. Pagenkopt, G. L. Rupp, K. M. Johnson, P. W. H. Chan, and S. A. Gherini. (1985). *Rates, Constants, and Kinetic Formulations in Surface Water Quality Modeling* (2nd ed.). EPA/600/3-85/040, U.S. Environmental Protection Agency, Athens, GA.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:5.1, equations 7:5.1.1–7:5.1.4, p. 506. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=534)
