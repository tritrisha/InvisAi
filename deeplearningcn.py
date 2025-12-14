import os
import shutil
import random
import argparse

def segregate_images(source_dir, dest_dir, split_ratio=0.9):
    """
    Segregates images from a source directory into a train/val structure.

    Args:
        source_dir (str): Path to the directory containing the source images.
        dest_dir (str): Path to the root directory where the segregated data will be stored.
        split_ratio (float): The proportion of images to be used for the training set.
    """
    print(f"Starting image segregation...")
    print(f"Source: {source_dir}")
    print(f"Destination: {dest_dir}")
    print(f"Train/Validation Split Ratio: {split_ratio*100:.0f}/{100-split_ratio*100:.0f}")

    # --- 1. Define destination paths and create directories ---
    train_path = os.path.join(dest_dir, 'train', 'train_class')
    val_path = os.path.join(dest_dir, 'val', 'val_class')

    print("Creating destination directories...")
    os.makedirs(train_path, exist_ok=True)
    os.makedirs(val_path, exist_ok=True)

    # --- 2. Find all valid images and shuffle them ---
    valid_extensions = ('.jpg', '.jpeg', '.png', '.bmp')
    try:
        all_images = [f for f in os.listdir(source_dir) if f.lower().endswith(valid_extensions)]
    except FileNotFoundError:
        print(f"ERROR: Source directory not found at '{source_dir}'. Please check the path.")
        return

    if not all_images:
        print("ERROR: No images found in the source directory.")
        return

    random.shuffle(all_images)
    print(f"Found {len(all_images)} images to process.")

    # --- 3. Calculate split point and divide the list ---
    split_point = int(len(all_images) * split_ratio)
    train_images = all_images[:split_point]
    val_images = all_images[split_point:]

    # --- 4. Helper function to copy and rename files ---
    def copy_and_rename(file_list, destination_folder, prefix):
        print(f"Processing {len(file_list)} images for the '{prefix}' set...")
        for i, filename in enumerate(file_list, 1):
            source_file = os.path.join(source_dir, filename)
            # Standardize the output extension to .jpg
            destination_file = os.path.join(destination_folder, f"{prefix}_image{i:05d}.jpg")
            shutil.copy2(source_file, destination_file)

    # --- 5. Run the copy process for both sets ---
    copy_and_rename(train_images, train_path, 'train')
    copy_and_rename(val_images, val_path, 'val')

    print("\n✅ Segregation complete!")
    print(f"   - {len(train_images)} images moved to {train_path}")
    print(f"   - {len(val_images)} images moved to {val_path}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Segregate images into a train/val structure.")
    parser.add_argument('--source_dir', type=str, required=True, help='Directory containing the source images.')
    parser.add_argument('--dest_dir', type=str, required=True, help='Destination directory for the segregated data.')
    parser.add_argument('--split_ratio', type=float, default=0.9, help='Ratio of training images to total images (e.g., 0.9 for 90%% train).')
    
    args = parser.parse_args()
    
    segregate_images(args.source_dir, args.dest_dir, args.split_ratio)