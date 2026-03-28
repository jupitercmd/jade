#!/usr/bin/env python3
"""
Script to create a zip archive of the Jade project
"""

import zipfile
import os
import sys

def create_zip_archive(source_dir, output_zip):
    """Create a zip archive of the source directory"""
    print(f"Creating zip archive: {output_zip}")
    
    with zipfile.ZipFile(output_zip, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(source_dir):
            for file in files:
                file_path = os.path.join(root, file)
                # Create relative path for the archive
                arc_path = os.path.relpath(file_path, source_dir)
                zipf.write(file_path, arc_path)
                print(f"Added: {arc_path}")
    
    print(f"Zip archive created successfully: {output_zip}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python create_zip.py <source_directory> <output_zip>")
        sys.exit(1)
    
    source_dir = sys.argv[1]
    output_zip = sys.argv[2]
    
    if not os.path.exists(source_dir):
        print(f"Error: Source directory '{source_dir}' does not exist")
        sys.exit(1)
    
    create_zip_archive(source_dir, output_zip)