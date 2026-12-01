import rasterio as rio

with rio.open('data/raw/dem.tif') as src:
    print('Width x Height:', src.width, 'x', src.height)
    print('Bands:', src.count)
    print('Data type:', src.dtypes)
    print('CRS:', src.crs)
    print('Pixel size:', src.res)
    print('Bounds:', src.bounds)
    print('NoData:', src.nodata)
    print('Transform:')
    print('Transform:', src.transform)
