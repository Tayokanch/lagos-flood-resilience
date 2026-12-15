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

### Task Completed: Low-Elevation Analysis — Eti-Osa LGA

I used **Rasterio, GeoPandas, NumPy and Matplotlib** to identify,
analyse and visualise areas with elevation ≤ 5 m within Eti-Osa LGA.

#### Methodology

1. Loaded the DEM and aligned the Eti-Osa boundary with its CRS.
2. Clipped the DEM to the Eti-Osa boundary.
3. Excluded NoData cells and selected elevations ≤ 5 m.
4. Calculated the mean, minimum and maximum elevation.
5. Masked unwanted cells and plotted a DEM showing only
   valid elevations ≤ 5 m using Matplotlib.
6. Reclassified the raster using NumPy's `np.where()`.

   | Cell value | Classification |
   |------------|----------------|
   | 1 | Elevation ≤ 5 m |
   | 0 | Elevation > 5 m |
   | 255 | NoData |

7. Converted the data type from `int16` to `uint8`.
8. Updated the raster metadata and exported the classified GeoTIFF.

#### Results

| Statistic | Value |
|-----------|-------|
| CRS | EPSG:4326 — WGS 84 |
| Elevation threshold | ≤ 5 m |
| Mean elevation | 2.506 m |
| Minimum elevation | -13 m |
| Maximum elevation | 5 m |

#### Outcome

I produced two outputs:

- A DEM visualisation showing actual elevation values ≤ 5 m.
  ![Eti-Osa Low-Elevation DEM](/month-03//week-12/eti_osa_low_elevation_dem.png)
- A reclassified raster identifying low-elevation zones for
  further spatial analysis.[eti_osa_low_elevation](data/processed/eti_osa_low_elevation.tif)

These outputs support my potential flood-exposure analysis,
where low-elevation zones will be combined with 500 m
water-proximity zones.


- ## Week13 : Batch processing and Automation


  ### What I learnt

  - Understood what `docstring`, functions **parameters** and **arguments**
  - used `pathlib` to build paths, list files with patterns, determined the files stem and suffix.
  - Iterating on all files in a folder and performing same process.
  - used `try` and `except` to catch errors so bad files does not stop a whole batch and `raise` to stop a batch process on purpose with a clear message
  - used `logging` to **Log** what a script did to the *screen* and to a *file*

### Task Completed:

- **batch clipping** : Automated batch clipping of selected GeoPackage and GeoJSON vector datasets to the Eti-Osa study area boundary, reprojecting outputs to EPSG:32631, exporting as GeoPackage files, and implementing input validation, overwrite protection, error handling, progress logging, and execution time tracking.
  
- **Major Water Bodies Extraction and Preprocessing**: Filtered and refined the natural water dataset to isolate major water bodies by excluding ponds, mangrove wetlands, and specific features based on names and unique IDs, reprojecting to EPSG:32631, exporting as a GeoPackage, and generating a processing summary of retained and excluded features.

- **500m Buffer and Proximity Zone Analysis** : - Automated the generation of 500m buffers around selected water features, standardised their CRS to EPSG:32631, merged and dissolved overlapping buffers into a unified zone, clipped the resulting geometry to the Eti-Osa study area boundary, and exported both the buffer and proximity zones as GeoPackage datasets.

