import geopandas as gpd
from pathlib import Path

PROXIMITY_ZONE = Path('month-03/eti-osa/data/output/proximity_zone.gpkg')
LOW_ELEVATION = Path('month-03/eti-osa/data/process/low_elevation_zone.gpkg')
OUTPUT_PATH = Path('month-03/eti-osa/data/output/flood_exposure_zone.gpkg')

def flood_exposure_zone():
    proximity_zone = gpd.read_file(PROXIMITY_ZONE, layer=0)
    low_elevation = gpd.read_file(LOW_ELEVATION, layer=0).to_crs(proximity_zone.crs)
    
    flood_exposure = gpd.overlay(
        low_elevation,
        proximity_zone,
        how="intersection"
    )

    flood_exposure.to_file(
        OUTPUT_PATH,
        layer=OUTPUT_PATH.stem,
        driver='GPKG',
        index=False
    )

if __name__ == '__main__':
    flood_exposure_zone()