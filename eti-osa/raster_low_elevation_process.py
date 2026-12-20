import numpy as np
import geopandas as gpd
import rasterio as rio

from pathlib import Path
from rasterio.mask import mask
from rasterio.features import shapes
from shapely.geometry import shape


# --------------------------------------------------
# PATHS
# --------------------------------------------------

DEM_PATH = Path("month-03/eti-osa-data/raw/etis_osa_DEM.tif")

BOUNDARY_PATH = Path(
    "month-03/eti-osa-data/raw/eti_osa_boundary.gpkg"
)

OUTPUT_PATH = Path(
    "month-03/eti-osa-data/process/low_elevation_zone.gpkg"
)

OUTPUT_PATH.parent.mkdir(
    parents=True,
    exist_ok=True
)


# --------------------------------------------------
# 1. CLIP DEM TO STUDY AREA
# --------------------------------------------------

def clip_dem():

    with rio.open(DEM_PATH) as src:

        boundary = gpd.read_file(
            BOUNDARY_PATH,
            layer=0
        ).to_crs(src.crs)

        clipped_dem, clipped_transform = mask(
            src,
            boundary.geometry,
            crop=True
        )

        nodata = src.nodata
        crs = src.crs

    return (
        clipped_dem,
        clipped_transform,
        nodata,
        crs
    )


# --------------------------------------------------
# 2. RECLASSIFY DEM
# --------------------------------------------------

def reclassify_dem( clipped_dem, nodata, elevation_threshold=5):

    # Identify valid raster cells
    valid_mask = clipped_dem != nodata

    # Identify cells <= 5 metres
    low_elevation_mask = (
        valid_mask
        & (clipped_dem <= elevation_threshold)
    )

    # Reclassify:
    # 1   = <= 5 m
    # 0   = > 5 m
    # 255 = NoData
    reclassified_dem = np.where(
        valid_mask,
        np.where(
            low_elevation_mask,
            1,
            0
        ),
        255
    ).astype("uint8")

    return reclassified_dem


# --------------------------------------------------
# 3. POLYGONIZE LOW-ELEVATION RASTER
# --------------------------------------------------

def polygonize_low_elevation( reclassified_dem, transform, crs ):

    # Extract first raster band
    raster_band = reclassified_dem[0]

    # Only process cells classified as 1
    low_elevation_mask = raster_band == 1

    raster_shapes = shapes(
        raster_band,
        mask=low_elevation_mask,
        transform=transform
    )

    polygons = [
        {
            "geometry": shape(geometry),
            "elevation_class": int(value)
        }
        for geometry, value in raster_shapes
        if value == 1
    ]

    low_elevation_gdf = gpd.GeoDataFrame(
        polygons,
        crs=crs
    )

    return low_elevation_gdf


# --------------------------------------------------
# 4. DISSOLVE LOW-ELEVATION POLYGONS
# --------------------------------------------------

def dissolve_low_elevation(
    low_elevation_gdf
):

    dissolved = (
        low_elevation_gdf
        .dissolve()
        .reset_index(drop=True)
    )

    return dissolved


# --------------------------------------------------
# 5. SAVE OUTPUT
# --------------------------------------------------

def save_low_elevation_zone(
    low_elevation_zone
):

    low_elevation_zone.to_file(
        OUTPUT_PATH,
        layer="low_elevation_zone",
        driver="GPKG"
    )

    print(
        f"Saved low-elevation zone to: "
        f"{OUTPUT_PATH}"
    )


# --------------------------------------------------
# MAIN
# --------------------------------------------------

def main():

    # Clip DEM
    (clipped_dem,clipped_transform, nodata, crs ) = clip_dem()

    # Reclassify DEM
    reclassified_dem = reclassify_dem( clipped_dem,nodata, elevation_threshold=5)

    # Polygonize low-elevation raster
    low_elevation_gdf = polygonize_low_elevation( reclassified_dem, clipped_transform, crs)

    print(
        f"Low-elevation polygons: "
        f"{len(low_elevation_gdf)}"
    )

    # Dissolve into one layer
    low_elevation_zone = dissolve_low_elevation(
        low_elevation_gdf
    )

    # Save result
    save_low_elevation_zone(
        low_elevation_zone
    )

    return low_elevation_zone


if __name__ == "__main__":
    low_elevation_zone = main()