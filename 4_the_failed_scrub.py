#!/usr/bin/env python3
"""
Find the image with intact metadata containing Image Unique ID field
in a zip file of JPG images.
"""

import zipfile
import os
from PIL import Image
from PIL.ExifTags import TAGS
import io

def find_image_with_unique_id(zip_path):
    """
    Search through images in a zip file to find one with Image Unique ID metadata.
    
    Args:
        zip_path: Path to the zip file containing images
    
    Returns:
        Tuple of (filename, unique_id) or (None, None) if not found
    """
    print(f"Searching for Image Unique ID in: {zip_path}\n")
    
    with zipfile.ZipFile(zip_path, 'r') as zip_file:
        # Get list of image files
        image_files = [f for f in zip_file.namelist() 
                      if f.lower().endswith(('.jpg', '.jpeg'))]
        
        print(f"Found {len(image_files)} JPG images to check\n")
        
        for image_name in image_files:
            try:
                # Read image data from zip
                with zip_file.open(image_name) as img_file:
                    image_data = img_file.read()
                    
                # Open image with PIL
                img = Image.open(io.BytesIO(image_data))
                
                # Get EXIF data
                exif_data = img._getexif()
                
                if exif_data:
                    # Look for Image Unique ID
                    for tag_id, value in exif_data.items():
                        tag_name = TAGS.get(tag_id, tag_id)
                        
                        # Check if this is the Image Unique ID field
                        if tag_name == 'ImageUniqueID':
                            print(f"✓ FOUND! Image with Image Unique ID:")
                            print(f"  Filename: {image_name}")
                            print(f"  Image Unique ID: {value}")
                            print(f"  Length: {len(str(value))} characters")
                            return image_name, value
                    
                    print(f"✗ {image_name}: Has EXIF data but no Image Unique ID")
                else:
                    print(f"✗ {image_name}: No EXIF data")
                    
            except Exception as e:
                print(f"✗ {image_name}: Error reading - {e}")
    
    print("\nNo image with Image Unique ID found.")
    return None, None

if __name__ == "__main__":
    zip_path = "subject_images.zip"
    
    if not os.path.exists(zip_path):
        print(f"Error: {zip_path} not found!")
        print("Please ensure the zip file is in the current directory.")
    else:
        filename, unique_id = find_image_with_unique_id(zip_path)
        
        if unique_id:
            print(f"\n{'='*60}")
            print(f"ANSWER: {unique_id}")
            print(f"{'='*60}")
