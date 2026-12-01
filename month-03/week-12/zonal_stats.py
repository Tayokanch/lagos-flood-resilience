import geopandas as gpd

import numpy as np

import rasterio as rio

from rasterio.mask import mask

with rio.open('data/raw/dem.tif') as src:
    wards =gpd.read_file('data/processed/wards.gpkg', layer='wards').to_crs(src.crs)
    means = []
    for geom in wards.geometry:
        cells, _ = mask(src, [geom], crop=True, filled=False) 
        # for each ward: clip the DEM to its geometry(polygon)
        means.append(float(cells.mean()))

print('Mean Elevation:', means)

wards['mean_elevation'] = np.round(means, 1)

# GeoPandas assigns each mean value to its corresponding row
# in the 'mean_elevation' column based on its position in the array.

wards['mean_elevation'] = np.round(means, 1)
print(wards[['ward_name', 'mean_elevation']])