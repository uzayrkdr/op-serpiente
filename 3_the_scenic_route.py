#!/usr/bin/env python3
"""
Filter CSV file to keep only coordinates within the UK bounding box.
"""

import csv

# UK bounding box: (min_lon, min_lat, max_lon, max_lat)
UK_BBOX = (-7.57216793459, 49.959999905, 1.68153079591, 58.6350001085)

def is_within_bbox(lat, lon, bbox):
    """
    Check if a coordinate is within a bounding box.
    
    Args:
        lat: Latitude
        lon: Longitude
        bbox: Tuple of (min_lon, min_lat, max_lon, max_lat)
    
    Returns:
        True if coordinate is within bbox, False otherwise
    """
    min_lon, min_lat, max_lon, max_lat = bbox
    return min_lon <= lon <= max_lon and min_lat <= lat <= max_lat

def filter_coordinates(input_file, output_file, bbox):
    """
    Filter coordinates from CSV file based on bounding box.
    
    Args:
        input_file: Path to input CSV file (lat,lon format)
        output_file: Path to output CSV file
        bbox: Bounding box tuple
    """
    filtered_count = 0
    total_count = 0
    
    with open(input_file, 'r') as infile, open(output_file, 'w', newline='') as outfile:
        reader = csv.reader(infile)
        writer = csv.writer(outfile)
        
        for row in reader:
            total_count += 1
            # Add the headings row
            if total_count == 1:
                writer.writerow(row)
            try:
                lat = float(row[0])
                lon = float(row[1])
                
                if is_within_bbox(lat, lon, bbox):
                    writer.writerow(row)
                    filtered_count += 1
                    print(f"✓ Included: {lat}, {lon}")
                else:
                    print(f"✗ Excluded: {lat}, {lon}")
                    
            except (ValueError, IndexError) as e:
                print(f"⚠ Skipping invalid row: {row} - {e}")
    
    print(f"\nTotal coordinates: {total_count}")
    print(f"Coordinates within UK: {filtered_count}")
    print(f"Filtered coordinates saved to: {output_file}")

if __name__ == "__main__":
    input_file = "tracker_coordinates.csv"
    output_file = "coordinates_uk.csv"
    
    filter_coordinates(input_file, output_file, UK_BBOX)
