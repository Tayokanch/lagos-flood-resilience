import geopandas as gpd

import rasterio as rio

from rasterio.mask import mask

from eti_osa_dem import eti_osa_dem_map

from eti_osa_raster_reclassification import eti_osa_dem_reclassify

with rio.open('month-01-and-02/data/raw/etis_osa_DEM.tif') as src:
    print(src.crs)
    eti_osa_boundary = gpd.read_file('month-01-and-02/data/raw/eti_osa_boundary.gpkg', layer=0).to_crs(src.crs)
    
    clipped, clipped_transform = mask(src, eti_osa_boundary.geometry, crop=True)    
    
    profile = src.profile

    # Determine cells containing valid elevation values
    valid = clipped != src.nodata

    # Identify Valid cells wih elevation <= 5metres
    low_elevation_mask = valid & (clipped <= 5)

    print('low_elevation_mask', low_elevation_mask)

    # Select actual elevation values from the clipped DEM
    low_elevation_values = clipped[low_elevation_mask]

    # Calculate elevation Statistcis
    if low_elevation_values.size > 0:
        mean_elevation = low_elevation_values.mean()
        min_elevation = low_elevation_values.min()
        max_elevation = low_elevation_values.max()

        print('Mean low elevation:', round(float(mean_elevation), 3), 'm')
        print('Minimum low elevation:', min_elevation, 'm')
        print('Maximum low elevation:', max_elevation, 'm')
    else:
        print('No valid low-elevation cells found.')

    eti_osa_dem_map(low_elevation_mask, clipped)
    eti_osa_dem_reclassify(clipped, clipped_transform, valid, low_elevation_mask, profile)