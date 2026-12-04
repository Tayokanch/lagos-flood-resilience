
import numpy as np

import rasterio as rio



def eti_osa_dem_reclassify(clipped, clipped_transform, valid, low_elevation_mask, profile): 
    # Raclassify the Raster Cells
    low_elevation = np.where(
        valid, 
        np.where( low_elevation_mask, 1, 0),
        255
    ).astype('uint8')

# Update raster metadata
    profile.update(
        height = clipped.shape[1],
        width = clipped.shape[2],
        transform = clipped_transform,
        dtype='uint8',
        nodata=255
    )

    with rio.open('data/processed/eti_osa_low_elevation.tif', 'w', **profile) as dst:
        dst.write(low_elevation)

print('Low-elevation raster saved successfully.')
