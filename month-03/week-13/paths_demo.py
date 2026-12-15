from pathlib import Path

folder = Path('data/raw/lga_facilities')
print('Folder exist', folder.exists())

for path in sorted(folder.glob('*.csv')):
    print(path.name, '| stem:', path.stem, '| suffix:', path.suffix)

output = Path('data/processed') / 'lga_points'
output.mkdir(parents=True, exist_ok=True)
print('Output folder ready', output)

'''
parents=True : creates any missing parent folders. 
If data and processed are both missing, 
Python creates them before creating lga_points
'''

'''
exist_ok=True : if lga_points already exists as a folder, 
mkdir() skips creating it, 
leaves its contents untouched, and your script continues.
'''