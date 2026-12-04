import geopandas as gpd

import numpy as np

import matplotlib.pyplot as plt

import rasterio as rio

from rasterio.mask import mask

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


    # Plot low-elevation area

    # Mask NoData cells and cells with elevation above 5 m
    dem = np.ma.masked_where(low_elevation_mask == False, clipped)

    fig, ax = plt.subplots(figsize=(8, 10))

    # Plot only valid low-elevation cells
    image = ax.imshow(dem[0], cmap='terrain')

    # Add a colour bar representing elevation in metres
    fig.colorbar(image, ax=ax, label='Eti-Osa Elevation (m)')

    ax.set_title('Low-Elevation Areas (≤ 5 m) — Eti-Osa LGA')

    ax.set_axis_off()

    fig.savefig(
        'month-03/week-12/eti_osa_low_elevation_dem.png',
        dpi=150,
        bbox_inches='tight'
    )

    print('Saved eti_osa_low_elevation_dem.png')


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



