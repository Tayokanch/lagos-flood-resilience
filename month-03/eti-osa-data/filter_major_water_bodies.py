import geopandas as gpd
from pathlib import Path

# Configuration
INPUT_FOLDER = Path('eti-osa-data/raw')
OUT_FOLDER = Path('eti-osa-data/process')

WORKING_CRS = 'EPSG:32631'


def get_major_water_bodies():

    # Read the original water dataset
    file_path = INPUT_FOLDER / 'natural_water.gpkg'
    natural_water = gpd.read_file(file_path)

    # IDs of water bodies to exclude
    excluded_ids = [
        'w787296087',
        'w604051576',
        'w787296072',
        'w787296081',
        'w796421396',
        'w790306537',
        'w785344516',
        'w785343403',
        'w785343408',
        'w785343407',
        'w785343402',
        'w960862445',
        'w785691915'
    ]

    excluded_names = [
        'Lake Nora',
        'Lake Moses'
    ]

    # Filter out unwanted water bodies
    major_water = natural_water[
        (natural_water['water'] != 'pond')
        & (natural_water['wetland'] != 'mangrove')
        & (~natural_water['name'].isin(excluded_names))
        & (~natural_water['full_id'].isin(excluded_ids))
    ].copy()

    # Reproject to the working CRS
    major_water = major_water.to_crs(WORKING_CRS)

    # Create output directory if it does not exist
    OUT_FOLDER.mkdir(parents=True, exist_ok=True)

    # Export filtered water bodies
    out_path = OUT_FOLDER / 'eti_osa_major_water.gpkg'

    major_water.to_file(
        out_path,
        layer='water_bodies',
        driver='GPKG'
    )

    # Processing summary
    print(f'Original features: {len(natural_water)}')
    print(f'Retained features: {len(major_water)}')
    print(f'Excluded features: {len(natural_water) - len(major_water)}')
    print(f'Output CRS: {major_water.crs}')
    print(f'Output saved to: {out_path}')

    return major_water


if __name__ == '__main__':
    get_major_water_bodies()