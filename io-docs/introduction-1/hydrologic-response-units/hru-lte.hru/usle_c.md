---
description: USLE cover factor C
---

# usle\_c

**Code reference:** `hlt_db(i)%uslec` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_lte_module.f90#L48)).

USLE cover and management factor C, held constant through the simulation. It is one term of the MUSLE factor used for sediment yield ([`hru_lte_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_lte_read.f90#L244-L245), [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_lte_control.f90#L359)):

$$F = 11.8 \times K \times C \times P \times LS$$

where:
* $F$ is the combined MUSLE factor,
* $K$ is the USLE soil erodibility factor ([`usle_k`](usle_k.md)),
* $C$ is `usle_c`,
* $P$ is the USLE support practice factor ([`usle_p`](usle_p.md)), and
* $LS$ is the USLE slope length and slope factor ([`usle_ls`](usle_ls.md)).
