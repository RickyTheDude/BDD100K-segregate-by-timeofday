import json
import shutil
from pathlib import Path
import re

# Define base paths
base_dir = Path(__file__).parent
images_dir = base_dir / "bdd100k_images" / "100k"
labels_dir = base_dir / "bdd100k_labels" / "100k"

# Subdirectories to process
subdirs = ["test", "train", "val"]

# Dictionary to store discovered timeofday types and their directories
timeofday_dirs = {}

def sanitize_dirname(name):
    """Sanitize timeofday value to be filesystem-safe"""
    # Replace forward slashes and backslashes with underscores
    # Also replace any other potentially problematic characters
    sanitized = re.sub(r'[/\\:*?"<>|]', '_', name)
    # Remove leading/trailing whitespace and underscores
    sanitized = sanitized.strip().strip('_')
    return sanitized

def create_output_directories(timeofday):
    """Create output directory structure for a specific timeofday type"""
    # Sanitize the timeofday value for directory naming
    safe_timeofday = sanitize_dirname(timeofday)
    images_dir_name = f"{safe_timeofday}_images"
    labels_dir_name = f"{safe_timeofday}_labels"
    
def create_output_directories(timeofday):
    """Create output directory structure for a specific timeofday type"""
    # Sanitize the timeofday value for directory naming
    safe_timeofday = sanitize_dirname(timeofday)
    images_dir_name = f"{safe_timeofday}_images"
    labels_dir_name = f"{safe_timeofday}_labels"
    
    images_output_dir = base_dir / images_dir_name
    labels_output_dir = base_dir / labels_dir_name
    
    for subdir in subdirs:
        (images_output_dir / subdir).mkdir(parents=True, exist_ok=True)
        (labels_output_dir / subdir).mkdir(parents=True, exist_ok=True)
    
    timeofday_dirs[timeofday] = {
        'images': images_output_dir,
        'labels': labels_output_dir
    }
    print(f"Created directories for '{timeofday}' -> {safe_timeofday}_images / {safe_timeofday}_labels")

def get_timeofday_from_label(label_path):
    """Extract timeofday from label JSON file"""
    try:
        with open(label_path, 'r') as f:
            data = json.load(f)
            # The timeofday field is in the attributes section
            if 'attributes' in data:
                return data['attributes'].get('timeofday', None)
            return None
    except Exception as e:
        print(f"Error reading {label_path}: {e}")
        return None

def process_dataset():
    """Process all images and labels, sorting by timeofday"""
    stats = {}
    
    for subdir in subdirs:
        print(f"\nProcessing {subdir} dataset...")
        
        labels_subdir = labels_dir / subdir
        images_subdir = images_dir / subdir
        
        # Get all label files
        label_files = list(labels_subdir.glob("*.json"))
        total_files = len(label_files)
        print(f"Found {total_files} label files in {subdir}")
        
        for idx, label_path in enumerate(label_files, 1):
            if idx % 1000 == 0:
                print(f"  Processed {idx}/{total_files} files...")
            
            # Get timeofday from label
            timeofday = get_timeofday_from_label(label_path)
            
            # Skip if no timeofday found
            if not timeofday:
                print(f"Warning: No timeofday found in {label_path.name}")
                continue
            
            # Get corresponding image file (assuming .jpg extension)
            image_name = label_path.stem + ".jpg"
            image_path = images_subdir / image_name
            
            # Check if image exists
            if not image_path.exists():
                print(f"Warning: Image not found for {label_path.name}")
                continue
            
            # Create directories for this timeofday if not already created
            if timeofday not in timeofday_dirs:
                create_output_directories(timeofday)
            
            # Initialize stats for this timeofday if not already done
            if timeofday not in stats:
                stats[timeofday] = {'test': 0, 'train': 0, 'val': 0}
            
            # Copy files to appropriate timeofday directories
            shutil.copy2(image_path, timeofday_dirs[timeofday]['images'] / subdir / image_name)
            shutil.copy2(label_path, timeofday_dirs[timeofday]['labels'] / subdir / label_path.name)
            stats[timeofday][subdir] += 1
        
        print(f"  Completed {subdir} dataset.")
    
    return stats

def print_statistics(stats):
    """Print sorting statistics"""
    print("\n" + "="*60)
    print("SORTING STATISTICS")
    print("="*60)
    
    # Get all timeofday types found
    timeofday_types = sorted(stats.keys())
    
    for timeofday in timeofday_types:
        print(f"\n{timeofday.upper()}:")
        for subdir in subdirs:
            count = stats[timeofday].get(subdir, 0)
            print(f"  {subdir}: {count}")
        total = sum(stats[timeofday].values())
        print(f"  Total: {total}")
    
    # Calculate grand totals
    grand_total = 0
    print(f"\nOVERALL SUMMARY:")
    for timeofday in timeofday_types:
        total = sum(stats[timeofday].values())
        print(f"  {timeofday}: {total}")
        grand_total += total
    
    print(f"\nGrand total: {grand_total}")
    print("="*60)

def main():
    print("BDD100K Dataset Sorter - Time of Day Separation")
    print("="*60)
    
    # Process all images and labels (directories created on-demand)
    print("\nStarting dataset processing...")
    print("Directories will be created automatically for each time of day type found.")
    stats = process_dataset()
    
    # Print statistics
    print_statistics(stats)
    
    print("\nDataset sorting completed successfully!")
    print(f"Created {len(timeofday_dirs)} time of day categories: {', '.join(sorted(timeofday_dirs.keys()))}")

if __name__ == "__main__":
    main()
