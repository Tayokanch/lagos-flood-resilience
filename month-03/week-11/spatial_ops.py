import geopandas as gpd

wards = gpd.read_file('data/processed/wards.gpkg', layer='wards').to_crs(epsg=32631)

facilties = gpd.read_file('data/processed/facilities.gpkg', layer='facilities').to_crs(epsg=32631)

## Buffer

reach = facilties.copy()

reach['geometory'] = facilties.buffer(2000)

print('Buffered', len(reach), 'facilties')


# count facilities per ward

joined = gpd.sjoin(facilties, wards[['ward_name', 'geometry']], how='inner', predicate='within')

counts = joined.groupby('ward_name').size().rename('facility_count').reset_index()

wards = wards.merge(counts, on='ward_name', how='left')

wards['facility_count'] = wards['facility_count'].fillna(0).astype(int) ## .fillna(0).astype(int) turns missing values into 0 and converts the result to integers.

print(wards[['ward_name', 'facility_count']])

print('Total counted', wards['facility_count'].sum(), 'of', len(facilties) )


## Note

# groupby('ward_name'): Groups rows that have the same ward name.

# .size() Counts the rows in each group. The result is a pandas Series with ward names as its index.

# .rename('facility_count') Gives the Series the name facility_count

# .reset_index()  turns the ward names from index back into a regular column 'ward_name', so we can use it to perform a merge


