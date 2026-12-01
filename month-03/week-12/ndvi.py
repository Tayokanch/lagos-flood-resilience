## Compute NDVI from Landsat 

import numpy as np

import rasterio as rio

folder = 'data/raw/landsat'
scene = 'LC09_L2SP_191055_20260115_20260117_02_T1'

with rio.open(f'{folder}/{scene}_SR_B4.TIF') as src:
    red_raw = src.read(1).astype('float32')
    profile = src.profile

with rio.open(f'{folder}/{scene}_SR_B5.TIF') as src:
    nir_raw = src.read(1).astype('float32')
    profile = src.profile   

valid = (red_raw > 0) & (nir_raw > 0)
print('valid', valid)

print('_________________________')

red = red_raw * 0.0000275 - 0.2
nir = nir_raw * 0.0000275 - 0.

print('red', red)

print('_________________________')

print('nir', nir)

print('_________________________')

ndvi = np.full(red.shape, -9999, dtype='float32')
## ndvi: creates an empty output array with the same shape as the Red raster and fills every pixel with -9999.
'''
ndvi = [
    [-9999, -9999, -9999],
    [-9999, -9999, -9999],
    [-9999, -9999, -9999]
]

'''

total = nir + red

ok = valid & (total != 0)

## ok : It allows us to select only the cell where ok is True and ignore those where it is False.

print('okay', ok)


ndvi[ok] = (nir[ok] - red[ok]) / total[ok]

ndvi[ok] = (nir[ok] - red[ok]) / total[ok]

# ndvi: A NumPy array representing a grid of cells.
#
# ndvi, nir, red, total, ok and valid are all NumPy arrays
# with the same number of rows and columns.
#
# nir[ok]: Selects NIR cell values where ok is True.
# red[ok]: Selects Red cell values where ok is True.
# total[ok]: Selects Total cell values where ok is True.
# ndvi[ok]: Selects the cells where NDVI results will be stored.
#
# NumPy uses the Boolean array 'ok' to determine which
# cells should be included in the calculation.
#
# If the corresponding cell in 'ok' is True:
# 1. Select the corresponding cell values from nir, red and total.
# 2. Calculate NDVI using (NIR - Red) / (NIR + Red).
# 3. Store the result in the corresponding cell of the NDVI array.
#
# If the corresponding cell in 'ok' is False:
# 1. Skip the calculation for that cell.
# 2. Retain the existing NoData value (-9999).
#
# The calculation is performed cell by cell using NumPy
# vectorisation, without writing an explicit for loop.
#
# This preserves the original raster shape, cell positions
# and NoData values.

low = round(float(ndvi[ok].min()), 3)
high = round(float(ndvi[ok].max()), 3)

print('NDVI range:', low, 'to', high)

print('Mean NDVI:', round(float(ndvi[ok].mean()), 3))

profile.update(dtype='float32', nodata=-9999, count=1, )
with rio.open('data/processed/ndvi.tif', 'w', **profile) as dst:
    dst.write(ndvi, 1)

print('Saved data/processeed/ndvi.tif')