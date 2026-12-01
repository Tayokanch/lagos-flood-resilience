## Difference btw to_crs and set_crs method

- `to_crs` : This recalculate every coordinate s o the same places on Earth are descibed in a new CRS. The number changes but the location doesnt. This is `*reprojecting*`, the same as *Export Save Features* As with a new CRS in QGIS.

- `set_crs` : changes only the label. The number stays the same; it declare what they already mean. This in a situation when ayer has **no CRS** at all


## Spatial Predicates

- **A predicate** is a `yes or no` question about how two shaoes relate. It is useful when performning spatial join


| Predicate | True when | Typical use |
| --- | --- | --- |
| `within` | A is entirely inside B | Which ward is this clinic in? |
| `contains` | B is entirely inside A (the reverse of `within`) | Which clinics does this ward contain? |
| `intersects` | A and B touch or overlap at all | Which roads pass through this ward? |
| `touches` | They share a boundary but do not overlap | Which wards border Agodi? |


## Spatial Operations with Geopandas

- Buffer
- Spatial Join
- Overlay
- clip
- Dissolve
- Nearest