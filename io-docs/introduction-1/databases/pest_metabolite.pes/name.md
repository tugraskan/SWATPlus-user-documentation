---
description: "Record name"
---

# name

**Code reference:** `pestcp(ip)%daughter(imeta)%name` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pesticide_data_module.f90#L28)).

Daughter pesticide name. It must be in `pesticide.pes` and also listed as a simulated pesticide in [constituents.cs](../../constituents/constituents.cs/); otherwise it gets no position in the simulation ([`pest_metabolite_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pest_metabolite_read.f90#L66-L71)).
