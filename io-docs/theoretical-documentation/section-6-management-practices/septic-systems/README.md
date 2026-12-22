# Septic Systems

Onsite wastewater systems release septic tank effluent to a soil absorption field. The biologically active soil immediately below the infiltrative surface is called the biozone. Microorganisms use organic material in the effluent, represented by biochemical oxygen demand (BOD). As suspended solids and microbial residues accumulate, they occupy pore space and can restrict drainage.

The [biozone algorithm](biozone-algorithm/README.md) treats this layer as a control volume that receives effluent and water draining from above. Water can percolate into the subsoil. If clogging limits drainage enough, water can back up into overlying layers and eventually pond at the surface. Microbial reactions and phosphorus sorption affect the quality of water leaving the biozone. The [integration chapter](integration-of-biozone-algorithm/README.md) describes the active and failing system concepts.

### Changes from SWAT 2009

SWAT 2009 section 6:4.2 describes a per-capita effluent flow input and daily routing of effluent into the biozone. SWAT+ resolves the structure through an HRU's land-use record and retains the hydraulic entry point and biological routine. The missing nonzero effluent assignment leaves the published loading step incomplete in the current SWAT+ source.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, chapter 6:4. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Siegrist, R.L. et al., 2005. Quantifying Site-Scale Processes and Watershed-Scale Cumulative Effects of Decentralized Wastewater Systems. Project No. WU-HT-00-27. Prepared for the National Decentralized Water Resources Capacity Development Project, Washington University, St. Louis, MO, by the Colorado School of Mines.
- McCray, J.E., Kirkland, S.L., Siegrist, R.L., Thyne, G.D., 2005. Model Parameters for Simulating Fate and Transport of On-Site Wastewater Nutrients. Ground Water, 43(4): 628-639.
