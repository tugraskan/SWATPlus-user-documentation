# Carbon

Land use changes and the intensification of agricultural production have dramatically altered nutrient flows, driving large inter-watershed and intra-watershed transfers of nitrogen (N), phosphorus (P), and carbon (C) with fertilizer, harvest products, and sediment runoff (Galloway et al., 2008). Soil organic matter (SOM) cycling couples C, N, and P dynamics through microbial decomposition, immobilization, and humification, directly controlling mineral N and P availability as well as soil organic C:N and C:P stoichiometry in SWAT+ (Arnold et al., 1998).

Conceptual and quantitative SOM models commonly divide soil organic C and N into pools with distinct turnover rates and C:N ratios (McGill et al., 1981; Parton et al., 1988; Verberne et al., 1990; Paul et al., 2006). Incubation studies also distinguish pools with differing turnover dynamics (Collins et al., 2000), although matching analytically separable soil fractions to theoretical model pools remains uncertain (Six et al., 2002; Bruun and Luxhoi, 2006).

In SWAT+, two soil carbon simulation modes are supported, and a third setting is reserved:

* **Static soil carbon:** Fixed active and stable humic N and P pools with no explicit soil C pool dynamics, documented in [Nitrogen Mineralization and Decomposition](../chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/README.md) and [Phosphorus Mineralization](../phosphorus/mineralization-and-decomposition-immobilization/README.md).
* **Dynamic CENTURY / SWAT-C model:** Active five-pool daily soil C, N, and P cycling (structural, metabolic, microbial biomass, slow humus, and passive humus) based on the SWAT-C implementation of Zhang et al. (2013), initialized per soil layer as described in [Initialization of Soil Nitrogen Levels](../chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md) and detailed in [Sub-model Description](sub-model-description.md).
* **One-pool C-FARM design:** Reserved in the carbon option switch (Kemanian and Stöckle, 2010), not implemented in the active land-phase simulation routines (see [Analytical Solutions](analytical-solutions.md)).

### Model Implementation

The [carbon](../../../introduction-1/basin-1/codes.bsn/carbon.md) setting in [codes.bsn](../../../introduction-1/basin-1/codes.bsn/README.md) chooses between the static method and the dynamic five-pool model, which each hydrologic response unit (HRU) then runs daily. The dynamic model reads its coefficients from [carbon.bsn](../../../introduction-1/carbon/carbon.bsn/README.md). The one-pool option is reserved: choosing it runs no residue decomposition or organic matter mineralization.

### Changes from SWAT 2009

* The five-pool model based on CENTURY is used for dynamic soil carbon, in place of the one-pool model described for SWAT 2009.
* The one-pool option is not implemented.

### Related literature

* Arnold, J. G., R. Srinivasan, R. S. Muttiah, and J. R. Williams. (1998). Large area hydrologic modeling and assessment: Part I. Model development. *Journal of the American Water Resources Association*, 34, 73–89. [DOI](https://doi.org/10.1111/j.1752-1688.1998.tb05961.x)
* Bruun, S., and J. Luxhoi. (2006). Letter to the Editor on "Can incubations be used to measure meaningful pools of soil organic matter?". *Soil Science Society of America Journal*, 70, 2164.
* Collins, H. P., E. T. Elliott, K. Paustian, L. G. Bundy, W. A. Dick, D. R. Huggins, A. J. M. Smucker, and E. M. Paul. (2000). Soil carbon pools and fluxes in long-term corn belt agroecosystems. *Soil Biology and Biochemistry*, 32, 157–163.
* Galloway, J. N., A. R. Townsend, J. W. Erisman, M. Bekunda, Z. Cai, J. R. Freney, L. A. Martinelli, S. P. Seitzinger, and M. A. Sutton. (2008). Transformation of the nitrogen cycle: Recent trends, questions, and potential solutions. *Science*, 320, 889–892.
* Kemanian, A. R., and C. O. Stöckle. (2010). C-Farm: A simple model to estimate the carbon balance of soil profiles. *European Journal of Agronomy*, 32, 22–29.
* McGill, W. B., H. W. Hunt, R. G. Woodmansee, and J. O. Reuss. (1981). PHOENIX: A model of the dynamics of carbon and nitrogen in grassland soils. In F. E. Clark and T. Rosswall (eds.), *Terrestrial Nitrogen Cycles: Processes, Ecosystem, Strategy and Management Impacts*, *Ecological Bulletins* (Stockholm), 33, 49–115.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:5, pp. 238–247. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=262)
* Parton, W. J., J. W. B. Stewart, and C. V. Cole. (1988). Dynamics of C, N, P and S in grassland soils: A model. *Biogeochemistry*, 5, 109–131.
* Paul, E. A., S. J. Morris, R. T. Conant, and A. F. Plante. (2006). Does the acid hydrolysis–incubation method measure meaningful soil organic carbon pools? *Soil Science Society of America Journal*, 70, 1023–1035.
* Six, J., R. T. Conant, E. A. Paul, and K. Paustian. (2002). Stabilization mechanisms of soil organic matter: Implications for C-saturation of soils. *Plant and Soil*, 241, 155–176.
* Verberne, E. L. J., J. Hassink, P. de Willigen, J. J. R. Groot, and J. A. Van Veen. (1990). Modelling organic matter dynamics in different soils. *Netherlands Journal of Agricultural Science*, 38, 221–238.
* Zhang, X., R. C. Izaurralde, J. G. Arnold, J. R. Williams, and R. Srinivasan. (2013). Modifying the Soil and Water Assessment Tool to simulate cropland carbon flux: Model development and initial evaluation. *Science of the Total Environment*, 463–464, 810–822. [DOI](https://doi.org/10.1016/j.scitotenv.2013.06.056)
