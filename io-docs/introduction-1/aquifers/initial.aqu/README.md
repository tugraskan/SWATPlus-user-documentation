---
description: This legacy file is read by SWAT+ dev (5d5a7a53), but its fields are not used after reading. Active aquifer pesticide, pathogen, and salt initialization pointers are read from initial.aqu_cs instead.
---

# initial.aqu

[`aqu_read_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/aqu_read_init.f90#L32-L58) reads this file during aquifer setup, but no simulation routine reads any of its fields afterward. The [init](../aquifer.aqu/aqu_ini.md) pointer in **aquifer.aqu** is matched against [initial.aqu\_cs](../../initialization/initial.aqu_cs/), not this file.

| **Field** | **Description** | **Type** | **Unit** | **Default** | **Range** |
| --------- | --------------- | -------- | -------- | ----------- | --------- |
| [name](name.md) | Name of the legacy aquifer initialization record (read but not used in dev 5d5a7a53) | string |  |  |  |
| [org_min](org_min.md) | Intended organic-mineral water initialization pointer (read but not used in dev 5d5a7a53) | string |  |  |  |
| [pest](pest.md) | Intended pesticide-water initialization pointer (read but not used in dev 5d5a7a53) | string |  |  |  |
| [path](path.md) | Intended pathogen initialization pointer (read but not used in dev 5d5a7a53) | string |  |  |  |
| [hmet](hmet.md) | Intended heavy metal initialization pointer (read but not used in dev 5d5a7a53) | string |  |  |  |
| [salt](salt.md) | Intended salt initialization pointer (read but not used in dev 5d5a7a53) | string |  |  |  |
