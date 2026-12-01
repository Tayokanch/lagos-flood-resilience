# Month 3: Geospatial Python and Automation

- ## Week 10 : Geopandas, layers as tables
  
    ### Task Completed
    - **explore_pandas.py**: This is a script to look or explore the ward_population.csv file using pandas
  
    - **explore_layer.py**: Using geopandas to read a geopackage file (wards.gpkg)[wards.gpkg]: Explore a Geodataframe Data stucture and the difference btw an ordinary Dataframe, determined the `first 5 rows`, `geometry type`, it `crs` 
  
    - **join_population.py**: How to use script for performing attribute join using a 2 different file (wards.gpkg)[wards.gpkg] and (ward_population.csv)[ward_population.csv] with their common attribute
  
    - **save_outputs.py**: How to use **geopandas** to read a geopackage file , dropped the geometry column and saved the output as a csv file
  
    - **make_map.py**: How to use geopandas and matplotlib to plot health facilities corresponding each eards in Ibadan North

    ## What I Learnt
    
    - I could geopaandas or pandas to perform a task on a column without having to iterate on each cell
    - I could perform almost all the spatial analysis concept on Qgis usig Python libraries like pandas, geopandas e.t.c

- ## Week11 : CRS and Spatial Operations
  
    ### What I learnt
    1. The difference between a geographic and projected CRS, and why measurements need projected CRS
    2. How to choose and ideal projected CRS
    3. The difference btw `to_crs` and `set_crs` method and when to use each of them
    4. How to perform Spatial Operations like **Buffer**, **spatial join**, **overlay**, **clip**, and **dissolve** layers using programming
    5. How to counnt points in polygons and measure the distance to the nearest feature
    6. Checking and repairing invalid geometric

- ## Week12 : Rasters with Rasterio
  
  ### What I learnt
  1. Determining raster's structure which are: grid, cells, bands, data types, nodata, resolution, CRS, and Transform
  2. How to use Rasterio to read raster `Metadata` and its `values`
  3. Converting pixel positions to a map coordinate and vise versa
  4. Band Arithmetic with *Numpy*, *Compute NDVI* from Landsat, and write the result as a new **GeoTIFF**
  5. How Perform a clip on a raster file to a boundary, calculate zonal statistics, reproject a raster and plot it

### Task Completed

Performed a potential flood-exposure analysis for Eti-Osa LGA using
**Rasterio, GeoPandas and NumPy** in **EPSG:32631 — WGS 84 / UTM Zone 31N**.

1. **Raster Arithmetic** — identified areas with elevation ≤ 5 m.
2. **Buffer** — created 500 m proximity zones around selected water bodies and waterways.
3. **Merge & Dissolve** — combined water-proximity zones into a unified layer.
4. **Intersection** — combined low-elevation areas and water-proximity zones to identify potential flood-exposure areas.
5. **Clip** — extracted settlement extents falling within the potential flood-exposure zone.

6. Low-Elevation Analysis — Eti-Osa LGA

I performed raster clipping and reclassification using
**Rasterio, GeoPandas and NumPy** to identify areas with
an elevation of 5 metres or below within Eti-Osa LGA.

### Workflow

1. Loaded the DEM raster and Eti-Osa LGA boundary.
2. Reprojected the boundary to match the DEM's CRS.
3. Clipped the DEM to the Eti-Osa boundary.
4. Identified valid elevation cells by excluding NoData values.
5. Reclassified the elevation values using NumPy's `np.where()`.

   | Cell value | Description |
   |------------|-------------|
   | 1 | Elevation ≤ 5 m |
   | 0 | Elevation > 5 m |
   | 255 | NoData |

6. Converted the output data type from `int16` to `uint8`
   to reduce storage requirements.
7. Updated the raster metadata, including width, height,
   transform, data type and NoData value.
8. Exported the reclassified raster as `eti_osa_low_elevation.tif`.

### Outcome

I successfully generated a classified raster identifying
low-elevation areas within Eti-Osa LGA.

This serves as an input for my potential flood-exposure
analysis, where low-elevation areas will be combined
with water-proximity zones.

