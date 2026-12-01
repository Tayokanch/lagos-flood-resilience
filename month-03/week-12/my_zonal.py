import geopandas as gpd

import numpy as np

import rasterio as rio

from rasterio.mask import mask

with rio.open('month-01-and-02/data/raw/etis_osa_DEM.tif') as src:

    eti_osa_boundary = gpd.read_file('month-01-and-02/data/raw/eti_osa_boundary.gpkg', layer=0).to_crs(src.crs)
    
    clipped, clipped_transform = mask(src, eti_osa_boundary.geometry, crop=True)    
    
    profile = src.profile

    # Determine cells containing valid elevation values
    
    valid = clipped != src.nodata

    # classify cells based on the elevation threshold
    # 1 = elevation <= 5 m
    # 0 = elevation > 5 m
    # 255 = Nodata

    low_elevation = np.where(
        valid,
        np.where(clipped <= 5, 1, 0), ## np.where(condition, value_if_true, value_if_false) and assign 255 as NoData.
        255
    ).astype('uint8')

    print("Before clipping:", src.width , 'x', src.height, 'pixels')

    profile.update(
        height = clipped.shape[1],
        width = clipped.shape[2],
        transform = clipped_transform,
        dtype='uint8',
        nodata=255
    )

    with rio.open('month-01-and-02/data/processed/eti_osa_low_elevation.tif', 'w', **profile) as dst:
        dst.write(low_elevation)


