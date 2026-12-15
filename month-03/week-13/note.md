# Week 13: Batch processing and automation


- **pathlip** This is a built-in library that treats path as an object and handles the difference btw `windows backslashes and macOS `and `Linux forward slashes` for you

| Code | Gives you |
| --- | --- |
| `Path("data/raw")` | A path object for that folder |
| `Path("data/processed") / "lga_points"` | A new path, joined with `/`. The `/` here joins paths; it does not divide. |
| `path.exists()` | `True` if the file or folder is there |
| `folder.glob("*.csv")` | Every file in the folder whose name ends `.csv`. `*` matches any characters. |
| `path.name` | `akinyele.csv` |
| `path.stem` | `akinyele`, the name without its extension |
| `path.suffix` | `.csv` |
| `folder.mkdir(parents=True, exist_ok=True)` | Create the folder, and any missing folders above it; do nothing if it exists |

- **Logging**: This writes messages with a time and a level, to the screen and to a file, so you can see afterwards what happened on a you didnt watch 

| Level | Use for|
| --- | --- |
| logging.info() | Normal process. `Converted akinyele.csv: 29points`|
|logging.warning() | something odd but not fatal: `Population matched only 10 of 12 wards`|
|logging.error() | Something failed: `Failed on egbeda.csv` : `missing columns` |