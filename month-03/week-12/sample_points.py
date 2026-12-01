import rasterio as rio
import geopandas as gpd

with rio.open('data/raw/dem.tif') as src:
    facilities = gpd.read_file('data/processed/facilities.gpkg', layer='facilities').to_crs(src.crs)
    coords = [(p.x, p.y) for p in facilities.geometry]
    facilities['elevation'] = [values[0] for values in src.sample(coords)]
    print(facilities[['name', 'elevation']].head())