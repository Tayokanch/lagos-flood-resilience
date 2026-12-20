import logging
import time
from pathlib import Path

import geopandas as gpd

INPUT_FOLDER = Path('eti-osa/data/raw')
OUT_FOLDER = Path('eti-osa/data/process')
LOG_FILE = Path('eti-osa/data/process/batch_clipping.log')
LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
WORKING_CRS = 'EPSG:32631'
OVERWRITE = False

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s %(levelname)s %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)

logging.getLogger('pyogrio').setLevel(logging.WARNING)


def clip_layer_to_study_area(file):
    study_area_path = INPUT_FOLDER / 'eti_osa_boundary.gpkg'

    if not study_area_path.exists():
        raise FileNotFoundError(
            f'The file named {study_area_path} is missing'
        )

    study_area = gpd.read_file(study_area_path)

    layer = gpd.read_file(file)

    clipped_layer = gpd.clip(layer, study_area).to_crs(WORKING_CRS)

    return clipped_layer


def process_each_file(file):
    out_path = OUT_FOLDER / f'{file.stem}.gpkg'
    if out_path.exists() and not OVERWRITE:
        logging.info(
            'Skipping %s: clipping already done and output exists',
            file.name
        )
        return {'file' : file.name , 'status':'skipped'}
    clipped_layer = clip_layer_to_study_area(file)
    clipped_layer.to_file(out_path, layer=file.stem)
    logging.info('Clipped %s to Eti-Osa boundary', file.stem)
    return {'file' : file.name , 'status':'done'}

def main():
    start = time.perf_counter()

    OUT_FOLDER.mkdir(parents=True, exist_ok=True)

    for file_path in sorted(INPUT_FOLDER.iterdir()):
        if (
            file_path.suffix in ('.gpkg', '.geojson')
            and file_path.stem in ('natural_coastline', 'eti_osa_settlement', 'eti_osa_boundary' )
        ):
            try:
                process_each_file(file_path)

            except Exception as error:
                logging.error('Failed on %s: %s', file_path.name, error)

    elapsed = time.perf_counter() - start

    logging.info('Finished, batch ran for %.2f seconds', elapsed)


if __name__ == "__main__":
    main()
                