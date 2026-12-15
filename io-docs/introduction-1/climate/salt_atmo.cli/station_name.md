---
description: "The identifier of the weather station associated with the annual atmospheric salt deposition record"
---

# station_name

**Code reference:** `station_name` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/cli_read_atmodep_salt.f90#L15)).

Station label read as text up to 15 characters at the start of every station block. SWAT+ assigns records by station order in [atmo.cli](../atmo.cli/README.md).

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).* See [cli_read_atmodep_salt.f90](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/cli_read_atmodep_salt.f90#L46-L93).
