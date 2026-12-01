import rasterio as rio

with rio.open('data/raw/dem.tif') as src:
    elevation = src.read(1) 
    print('Array shape:', elevation.shape)
    print('Smallest Value:', elevation.min())

    elevation = src.read(1, masked=True)
    print('Smallest real value:', round(float(elevation.min()), 1))
    print('Largest real value:', round(float(elevation.max()), 1))
    print('Mean Value:', round(float(elevation.mean()), 1))
    print('Nodata Cells:', int(elevation.mask.sum()))