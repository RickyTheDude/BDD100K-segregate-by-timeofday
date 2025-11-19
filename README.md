# BDD100K Time of Day Dataset Sorter

This script sorts BDD100K images and labels into separate directories based on time of day (daytime, night, dawn/dusk, etc.).

## Prerequisites

You must have the BDD100K dataset downloaded and organized with the following directory structure:

```
bdd/
├── sort_by_timeofday.py          # The sorting script
├── README.md                      # This file
│
├── bdd100k_images/
│   └── 100k/
│       ├── test/                  # Test images (.jpg files)
│       ├── train/                 # Training images (.jpg files)
│       └── val/                   # Validation images (.jpg files)
│
└── bdd100k_labels/
    └── 100k/
        ├── test/                  # Test labels (.json files)
        ├── train/                 # Training labels (.json files)
        └── val/                   # Validation labels (.json files)
```

## Usage

Simply run the script from the command line:

```bash
python sort_by_timeofday.py
```

## Output

The script will automatically discover all time of day types in your dataset and create corresponding directory structures. 

Common time of day categories include:
- **daytime** → `daytime_images/` and `daytime_labels/`
- **night** → `night_images/` and `night_labels/`
- **dawn/dusk** → `dawn_dusk_images/` and `dawn_dusk_labels/`

Example output structure:

```
bdd/
├── daytime_images/
│   ├── test/                      # Daytime test images
│   ├── train/                     # Daytime training images
│   └── val/                       # Daytime validation images
│
├── daytime_labels/
│   ├── test/                      # Daytime test labels
│   ├── train/                     # Daytime training labels
│   └── val/                       # Daytime validation labels
│
├── night_images/
│   ├── test/                      # Night test images
│   ├── train/                     # Night training images
│   └── val/                       # Night validation images
│
├── night_labels/
│   ├── test/                      # Night test labels
│   ├── train/                     # Night training labels
│   └── val/                       # Night validation labels
│
├── dawn_dusk_images/
│   ├── test/                      # Dawn/dusk test images
│   ├── train/                     # Dawn/dusk training images
│   └── val/                       # Dawn/dusk validation images
│
└── dawn_dusk_labels/
    ├── test/                      # Dawn/dusk test labels
    ├── train/                     # Dawn/dusk training labels
    └── val/                       # Dawn/dusk validation labels
```

**Note:** The script automatically sanitizes directory names by replacing invalid filesystem characters (like `/`) with underscores.

## How It Works

1. The script reads each JSON label file from `bdd100k_labels/100k/`
2. It extracts the `timeofday` attribute from the JSON file
3. For each unique time of day value found:
   - **Automatically creates** directories named `{timeofday}_images/` and `{timeofday}_labels/`
   - **Copies images and labels** to their respective directories
   - **Sanitizes directory names** to ensure filesystem compatibility (e.g., "dawn/dusk" → "dawn_dusk")
4. The original test/train/val directory structure is preserved in all output directories
5. **All time of day types are included** - nothing is skipped

## Statistics

After running, the script will display:
- Number of images per time of day type (daytime, night, dawn/dusk, etc.)
- Breakdown by split (test/train/val) for each time of day
- List of all discovered time of day categories
- Overall totals

## Notes

- The script uses `copy2()` to preserve file metadata
- Original files in `bdd100k_images/` and `bdd100k_labels/` are not modified
- If output directories already exist, the script will overwrite files with the same name
- Progress updates are displayed every 1000 files processed
- Directory names are automatically sanitized to be filesystem-safe (special characters like `/` are replaced with `_`)
- Directories are created on-demand as new time of day types are discovered
- All time of day values found in the dataset are processed - nothing is skipped