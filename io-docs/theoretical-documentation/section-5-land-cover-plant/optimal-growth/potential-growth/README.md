# Potential Growth

Potential plant growth in SWAT+ is modeled by simulating canopy light interception, radiation-use-efficiency conversion of intercepted photosynthetically active radiation into daily potential biomass, canopy height and leaf area development (and senescence after peak leaf area), root depth and root-fraction partitioning, and physiological maturity.

Processes within this subchapter include [Biomass Production](biomass-production/README.md), [Canopy Cover and Height](canopy-cover-and-height.md), [Root Development](root-development.md), and [Maturity](maturity.md).

### Source Code Implementation

**Classification: Direct community dispatch (`pl_community` canopy height and active-plant water-uptake loop).**

In [`pl_community.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_community.f90#L91-L95), SWAT+ determines the maximum community canopy height `cht_mx` (used in Penman-Monteith potential evapotranspiration):

```fortran
      !! calc max height for penman pet equation
      pcom(j)%cht_mx = 0.
      do ipl = 1, pcom(j)%npl
        pcom(j)%cht_mx = max (pcom(j)%cht_mx, pcom(j)%plg(ipl)%cht)
      end do
```

Next, [`pl_community.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_community.f90#L103-L110) loops over all growing species (`gro == "y"`), invokes `pl_waterup` (documented in [Actual Water Uptake](../water-uptake-by-plants/actual-water-uptake.md)), and counts active plants `npl_gro`:

```fortran
      npl_gro = 0
      do ipl = 1, pcom(j)%npl
        if (pcom(j)%plcur(ipl)%gro == "y") then
          call pl_waterup
          npl_gro = npl_gro + 1
          ip = ipl  !used for only one plant growing
        end if
      end do
```

Table: SWAT+ community canopy and growth-loop variables in `pl_community`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Maximum community canopy height (m) | `pcom(j)%cht_mx` | Computed daily across `pcom(j)%npl` in `pl_community` |
| Active growing plant count | `npl_gro` | Number of plants with `pcom(j)%plcur(ipl)%gro == "y"` |
| Actual water uptake dispatch | `pl_waterup` | See [Water Uptake by Plants](../water-uptake-by-plants/README.md) |

### Related literature

Canopy light interception and radiation-use efficiency follow Monsi and Saeki (1953), Monteith (1977), and Neitsch et al. (2011).

### Changes from SWAT 2009

SWAT+ evaluates canopy height and plant water uptake across all growing species in a multi-plant HRU community inside `pl_community`.
