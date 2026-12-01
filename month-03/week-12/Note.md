1. # Raster with Rasterio

| Term | Meaning | Example (DEM)
| --- | --- | ---
| **Cell or Pixel** | One square of the grid, holding one value per band | 30 m by 30m
| **Weight and Height** | Number of columns and rows | 241 columns, 315 rows
| **Band** | One layer of values. *A DEM* has one. *A satelite screne* has several, obe per part of the specturm | 1
| **Data type (dtype)** | What kind of number each cell holds. *unit16* is whole numbers 0 - 65,535. *float32* holds decimals | floats32
| **Nodata** | A Special value meaning `no measurement here`, outside the scene or under cloud | -9999
| **Resolution** | Cell size in the CRS units | 30 m
| **CRS** | How to read the coordinates | EPSG:32631
| **Transform** | The recipe linking row and column to x and y coordinate | EPSG:32631

2. ## Raster Transform

- **scr.xy(row, col)**: turns raster row and column to coordinate
- **scr.index(row, col)**: turns raster coordinate toraster row and column 

3. ## Numpy arrays

**Rasterio** returns  **Numpy array** data structure when it reads a raster band.

- Things to note:

  - array.shape returns (rows, columns), equivalent to (height, width), e.g. DEM (315, 241)
  - Arithmetic on an Array happens to **every cell at once**. elevation + 10 adds 10 to all 75,915 cells. No loop needed
  - Comparisons also work *cell* by *cell*, giving an array of True or False e.g : elevation > 250, checks cells above 250m. You can use that to pick cells: `elevation[elevation > 250]`
  
4. ## NoData and Masked Arrays

A `NoData` value is a placeholder used to represent cells
where no valid data exists, e.g. `-9999` in a DEM.

If these values are included when calculating the minimum,
maximum or mean, they can produce incorrect results.

A `masked array` solves this problem by using a Boolean
mask to identify which cells to ignore:

- `True` — invalid cell (ignore).
- `False` — valid cell (include).

Rasterio allows us to read a raster as a masked array:

    dem = src.read(1, masked=True)

Calculations such as `dem.min()`, `dem.max()` and
`dem.mean()` now automatically ignore the masked cells.


5. ## Satellite Reflectance and Landsat Scale Factors

Reflectance describes how much sunlight a surface reflects
at a particular wavelength.

- `0.0` means no light is reflected.
- `0.5` means 50% of light is reflected.
- `1.0` means 100% of light is reflected.

### Scale Factor and Offset

Landsat stores reflectance values as whole numbers (integers)
to save storage space.

These stored values are encoded measurements, not actual
reflectance values. To convert them into surface reflectance,
we apply a scale factor and an offset provided by USGS.

- Scale factor: `0.0000275`
- Offset: `-0.2`

The formula for Landsat Collection 2 Level-2 surface
reflectance is:

```python
reflectance = (stored_value * 0.0000275) - 0.2
```

### Example 1: Converting a Single Pixel

Suppose a pixel has a stored value of `20000`.

```python
stored_value = 20000

reflectance = (stored_value * 0.0000275) - 0.2

# Result: 0.35
```

This means the surface reflects approximately 35% of
the incoming light at the wavelength being measured.

### Example 2: Converting an Entire Band

A raster band contains an array of stored pixel values.

```python
with rasterio.open("LC09_SR_B4.TIF") as src:
    band4 = src.read(1, masked=True)

reflectance = (band4 * 0.0000275) - 0.2
```

The formula remains the same. However, instead of converting
a single pixel, NumPy automatically applies the calculation
to every pixel in the array.

For example:

| Stored pixel value | Reflectance | Percentage |
|--------------------|-------------|------------|
| 10000              | 0.075       | 7.5%       |
| 20000              | 0.350       | 35%        |
| 30000              | 0.625       | 62.5%      |

### Handling NoData Values

A stored value of `0` represents NoData (fill).

These values should be masked before calculating reflectance
to prevent invalid pixels from affecting the results.

Using `src.read(1, masked=True)` automatically masks NoData
cells when the raster's NoData metadata is correctly defined.

### Landsat Band Differences

Different Landsat sensors use different band numbers
to measure the same wavelengths of light.

| Satellite | Red    | Near Infrared (NIR) |
|-----------|--------|---------------------|
| Landsat 5 | Band 3 | Band 4              |
| Landsat 7 | Band 3 | Band 4              |
| Landsat 8 | Band 4 | Band 5              |
| Landsat 9 | Band 4 | Band 5              |

Always identify which satellite your data comes from
before selecting the bands.

- `LC08` represents Landsat 8.
- `LC09` represents Landsat 9.

The scale factor and offset remain the same across Landsat
Collection 2 Level-2 surface reflectance bands.

### Why Is This Important?

Converting stored pixel values into surface reflectance
allows us to perform meaningful and accurate calculations,
such as NDVI for vegetation analysis.



For example, using Landsat 9:

```python
red = (band4 * 0.0000275) - 0.2
nir = (band5 * 0.0000275) - 0.2

ndvi = (nir - red) / (nir + red)
```

6. ## NDVI (Normalised Difference Vegetation Index)

NDVI is used to measure the presence, density and health
of vegetation using satellite imagery.

It compares two bands:

- Red: Healthy vegetation absorbs red light for photosynthesis.
- Near Infrared (NIR): Healthy vegetation reflects a large
  amount of near-infrared light.

The greater the difference between NIR and Red reflectance,
the higher the NDVI value is likely to be.

### NDVI Formula

```python
ndvi = (nir - red) / (nir + red)
```

### Example 1: Calculating NDVI for a Single Pixel

Suppose a pixel has the following reflectance values:

- Red = 0.075
- NIR = 0.35

```python
red = 0.075
nir = 0.35

ndvi = (nir - red) / (nir + red)

# Result: approximately 0.647
```

An NDVI value of 0.647 suggests dense, healthy vegetation.

### Example 2: Calculating NDVI for an Entire Raster

Using Landsat 8 or 9, Band 4 represents Red and Band 5
represents Near Infrared (NIR).

First, convert the stored pixel values into reflectance:

```python
red = (band4 * 0.0000275) - 0.2
nir = (band5 * 0.0000275) - 0.2
```

Then calculate NDVI:

```python
ndvi = (nir - red) / (nir + red)
```

NumPy automatically performs the calculation for every
corresponding pixel in both raster arrays.

### Understanding NDVI Values

NDVI values normally range between -1 and +1.

| NDVI value | Typical surface |
|------------|-----------------|
| -1 to 0    | Water, snow or other non-vegetated surfaces |
| 0 to 0.2   | Bare soil, roads and buildings |
| 0.2 to 0.5 | Sparse or moderate vegetation |
| 0.5 to 0.6 | Relatively dense vegetation |
| 0.6 to 1.0 | Dense, healthy vegetation |

These ranges are approximate and may vary depending
on environmental conditions and vegetation types.

### Important Considerations

- Select the correct Red and NIR bands.
- Mask NoData values.
- Apply the correct scale factor and offset.
- Avoid division by zero when NIR + Red equals zero.
- Mask clouds and cloud shadows where possible.
- Investigate values outside the -1 to +1 range, as these
  may result from negative reflectance or invalid data.

### Why Is NDVI Important?

NDVI is commonly used for:

- Monitoring vegetation health.
- Agricultural and crop monitoring.
- Detecting drought and vegetation stress.
- Monitoring deforestation.
- Analysing vegetation changes over time.


### Key Points

- A band determines which wavelength of light is measured.
- A stored value is the encoded measurement of a pixel.
- The scale factor and offset convert stored values into
  surface reflectance.
- The formula can be applied to a single pixel or an entire
  raster array.
- Always mask NoData values before calculating reflectance.
- Always select the correct bands for your analysis.
- Thermal bands use different scale factors and offsets.


7. ## Clipping, Zonal Statictics and Sampling
   - **Clipping**: Cuts a raster to a polygon's shape.Rasterio does this with *rasterio.mask.mask*. With *crop=True*
   - **Zonal Statistics** Summerise the cell inside each polygon: `mean elevation per ward`, `mean NDVI per ward`
   - **Sampling**: reads the cell value under each point: The elevation at each clinic.
  
8. ## Reprojecting Rasters and Resampling

Reprojection is the process of converting spatial data
from one Coordinate Reference System (CRS) to another.

- Vector reprojection changes the coordinates of geometries
  such as points, lines and polygons.
- Raster reprojection creates a new pixel grid that may
  not align with the original grid.

Because the new pixels may not align with the original
pixels, their values must be estimated from nearby pixels.

This process is called **resampling**.

### Resampling Methods

| Method | How it works | Use for |
|--------|--------------|---------|
| Nearest Neighbour | Takes the value of the closest original pixel. | Categorical data: land cover, land use and zone IDs. |
| Bilinear | Calculates a weighted average of the four nearest pixels. | Continuous data: elevation, NDVI and temperature. |
| Cubic | Uses sixteen neighbouring pixels to produce a smoother result. | Continuous data where a smoother appearance is required. |

### Choosing the Right Resampling Method

- **Nearest Neighbour:** Preserves original pixel values.
  Suitable for categorical data because averaging categories
  could produce meaningless values.

- **Bilinear:** Produces smoother results by calculating
  weighted averages of neighbouring pixels.

- **Cubic:** Produces an even smoother result but may
  introduce values outside the original data range.

### Important Considerations

Reprojecting a raster can alter its pixel values,
alignment and spatial resolution.

Avoid repeatedly reprojecting a raster, as this can
reduce data quality.

Where possible, reproject the vector layer to match
the raster's CRS instead of reprojecting the raster.
This preserves the original raster values.

