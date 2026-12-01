---
description: "Aquifer pesticide storage at the start of the reporting period (kg)."
---

# stor_init_kg

**Code reference:** `aqupst_d(j)%pest(ipest)%stor_init` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_module.f90#L13); [opening snapshot](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L311-L376)).

Pesticide mass stored in the aquifer at the start of each pesticide's turn before adding daily `tot_in` (though any parent processed earlier in the same daily loop may already have added daughter mass into `cs_aqu`). For individual aquifers (`aquifer_pest_*`), month-end and year-end resets carry the preceding period's `stor_final` forward as the next period's `stor_init`, while the first reporting period uses the value initialized in [`aqu_pest_output_init.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pest_output_init.f90#L12-L21) ([aquifer resets](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_output.f90#L59-L85)).

For `basin_aqu_pest_*`, daily rows sum `stor_init` across all aquifers via `.sum.`. However, `aqu_pest_output_init` zeroes `baqupst_{d,m,y,a}%pest(ipest)%stor_init` **inside** the `iaq = 1, sp_ob%aqu` loop, so the initial monthly, initial yearly, and average-annual basin rows retain only the **last** aquifer's opening storage rather than the basin sum ([basin resets](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_aqu_pest_output.f90#L28-L94)).

**Unit:** `kg` (note `aqu_read_init_cs` computes initial `cs_aqu` on an annotated `kg/ha` basis without area conversion; [initialization](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_read_init_cs.f90#L82-L89)).

[Back to schema](aquifer-pesticide-balance.md).
