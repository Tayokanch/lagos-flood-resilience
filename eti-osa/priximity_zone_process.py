import logging
import time
from pathlib import Path
import pandas as pd
import geopandas as gpd

INPUT_FOLDER = Path('eti-osa-data/process')
OUTPUT_FOLDER = Path('eti-osa-data/output')
LOG_FILE = Path('eti-osa-data/output/batch_buffer.log')

WORKING_CRS = 'EPSG:32631'
OVERWRITE = False


def process_file(file_path):
    file = gpd.read_file(file_path)
    return file.to_crs(WORKING_CRS)


def buffer_features():
    buffered_files = []

    excluded_files = [
        'eti_osa_boundary',
        'eti_osa_settlement',
    ]

    for file_path in sorted(INPUT_FOLDER.glob('*.gpkg')):

        if file_path.stem not in excluded_files:

            gdf = process_file(file_path)

            columns = ['natural', 'name', 'geometry']

            gdf = gdf[
                [col for col in columns if col in gdf.columns]
            ].copy()

            gdf['geometry'] = gdf.geometry.buffer(500)

            buffered_files.append(gdf)

            print(f'Buffered: {file_path.stem}')

    return buffered_files


def merge_and_dissolve():
    output_buffer_file = OUTPUT_FOLDER / '500m_buffer_zone.gpkg'

    buffered_files = buffer_features()

    merged_gdf = gpd.GeoDataFrame(
        pd.concat(buffered_files, ignore_index=True),
        crs=WORKING_CRS
    )

    dissolved_gdf = merged_gdf[['geometry']].dissolve()

    dissolved_gdf.to_file(
        output_buffer_file,
        layer='buffer_zone',
        driver='GPKG'
    )

    return dissolved_gdf


def proximity_zone(dissolved_gdf, study_area):
    output_proximity_file = OUTPUT_FOLDER / 'proximity_zone.gpkg'

    # Retain only buffers inside the study area
    proximity_gdf = gpd.clip(dissolved_gdf, study_area)

    proximity_gdf.to_file(
        output_proximity_file,
        layer='proximity_zone',
        driver='GPKG'
    )

    return proximity_gdf


def main():
    study_area = process_file(
        INPUT_FOLDER / 'eti_osa_boundary.gpkg'
    )

    dissolved_gdf = merge_and_dissolve()

    proximity_zone(dissolved_gdf, study_area)

    print('Proximity zone completed')


if __name__ == '__main__':
    main()