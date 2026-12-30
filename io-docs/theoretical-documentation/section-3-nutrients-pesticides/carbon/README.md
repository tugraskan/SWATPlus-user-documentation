# Carbon

Land use changes and the intensification of agricultural production have dramatically altered the flow of nutrients resulting in unprecedented transcontinental inter-watershed and intra-watershed transfers of nitrogen (N), phosphorus (P), and other nutrients with fertilizer, harvest product, and pollutant flow (Galloway et al., 2008). Nutrient cycling in soils plays a major role in the control of these flows. Carbon (C), N, and P cycling are intimately linked through soil, plant and microbial processes. These processes affect the level of inorganic N and P and the C:N and C:P ratios of soil organic matter (SOM). To realistically represent these C, N, and P transfers in river-basin scale models such as the Soil and Water Assessment Tool (SWAT+; Arnold et al., 1998), a comprehensive integration of the cycling of these nutrients through SOM is required.

Most conceptual and quantitative SOM cycling models compartmentalize soil C and N in pools with different, yet stable, turnover rates and C:N ratios (Paul et al., 2006; McGill et al., 1981; Parton et al., 1988; Verberne et al., 1990). Incubation experiments also suggest the existence of pools with varying turnover rates (e.g., Collins et al., 2000); however, Six et al. (2002) indicated after an extensive literature review that the success at matching measurable and modelable SOM pools has been minimal. Furthermore, the division of SOM in pools has been criticized on mathematical grounds, as continuous turnover rate distributions can be artificially represented by discrete pools (Bruun and Luxhoi, 2006). These criticisms do not deny the existence of pools but rather emphasize the difficulty in establishing generalized methods to measure or predict their size and turnover rate. This unpredictability can limit the applicability of multi-pool SOM sub-models if the parameterization for different agricultural soils, pasturelands, forestlands and organic soils is uncertain or requires intensive calibration.

SWAT+ offers static soil carbon and a dynamic five-pool sub-model based on CENTURY, as implemented in SWAT-C (Zhang et al., 2013). A one-pool design (Kemanian and Stöckle, 2010) is reserved but not implemented. This chapter covers:

* [Sub-model Description](sub-model-description.md), with [Residue Decomposition and Partitioning](residue-decomposition-and-partitioning.md) and [Environmental and Tillage Factors](environmental-and-tillage-factors.md)
* [Changes from previous version](changes-from-previous-version.md)

### Model Implementation

The [carbon](../../../introduction-1/basin-1/codes.bsn/carbon.md) setting in [codes.bsn](../../../introduction-1/basin-1/codes.bsn/README.md) chooses between the static method and the dynamic five-pool model, which each hydrologic response unit (HRU) then runs daily. The dynamic model reads its coefficients from [carbon.bsn](../../../introduction-1/carbon/carbon.bsn/README.md). The one-pool option is reserved: choosing it runs no residue decomposition or organic matter mineralization, and no organic nitrogen leaves in runoff.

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
