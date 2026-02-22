"""
HEIC to JPG Converter
A simple command-line tool to convert HEIC images to JPG format.
"""
import os
import pillow_heif
from PIL import Image


def get_folder_path() -> str:
    """
    Prompt user for folder path via input.
    
    Returns:
        The folder path string entered by the user
    """
    folder_path = input("Enter the folder path containing HEIC files: ")
    return folder_path


def validate_folder(folder_path: str) -> bool:
    """
    Validate that the provided path exists and is a directory.
    
    Args:
        folder_path: Path to validate
        
    Returns:
        True if path exists and is a directory, False otherwise
    """
    return os.path.exists(folder_path) and os.path.isdir(folder_path)


def discover_heic_files(folder_path: str) -> list[str]:
    """
    Scan the folder for files with .heic or .HEIC extensions.
    
    Args:
        folder_path: Path to the folder to scan
        
    Returns:
        List of full file paths for all HEIC files found
    """
    heic_files = []
    
    for filename in os.listdir(folder_path):
        if filename.endswith('.heic') or filename.endswith('.HEIC'):
            full_path = os.path.join(folder_path, filename)
            heic_files.append(full_path)
    
    return heic_files


def convert_heic_to_jpg(heic_path: str, jpg_path: str) -> bool:
    """
    Convert a HEIC file to JPG format.
    
    Args:
        heic_path: Path to the input HEIC file
        jpg_path: Path where the output JPG file should be saved
        
    Returns:
        True if conversion was successful, False otherwise
    """
    try:
        # Register HEIF opener to enable PIL to open HEIC files
        pillow_heif.register_heif_opener()
        
        # Open the HEIC file
        with Image.open(heic_path) as img:
            # Convert to RGB mode (required for JPG)
            rgb_img = img.convert('RGB')
            
            # Save as JPG with quality setting
            rgb_img.save(jpg_path, 'JPEG', quality=95)
        
        return True
    except Exception:
        # Return False for any conversion errors
        return False


def main():
    """
    Main workflow orchestration for HEIC to JPG conversion.
    
    Handles user interaction, file discovery, batch conversion,
    progress display, and summary reporting.
    """
    print("HEIC to JPG Converter")
    print("-" * 40)
    
    # Get folder path from user
    folder_path = get_folder_path()
    
    # Validate folder exists
    if not validate_folder(folder_path):
        print(f"Error: Folder does not exist: {folder_path}")
        exit(1)
    
    # Discover HEIC files in the folder
    heic_files = discover_heic_files(folder_path)
    
    # Exit if no files found
    if not heic_files:
        print(f"No HEIC files found in {folder_path}")
        exit(0)
    
    # Track conversion results
    successful_count = 0
    failed_count = 0
    failed_files = []
    
    # Process each HEIC file
    for heic_path in heic_files:
        filename = os.path.basename(heic_path)
        
        # Display progress message
        print(f"Converting {filename}...")
        
        # Generate output JPG path
        base_name = os.path.splitext(filename)[0]
        jpg_path = os.path.join(folder_path, f"{base_name}.jpg")
        
        # Attempt conversion
        try:
            success = convert_heic_to_jpg(heic_path, jpg_path)
            
            if success:
                print(f"✓ Successfully converted {filename}")
                successful_count += 1
            else:
                print(f"✗ Error converting {filename}: Conversion failed")
                failed_count += 1
                failed_files.append(filename)
        except Exception as e:
            print(f"✗ Error converting {filename}: {str(e)}")
            failed_count += 1
            failed_files.append(filename)
    
    # Display summary
    print("-" * 40)
    print(f"Conversion complete!")
    print(f"Successfully converted: {successful_count} file(s)")
    if failed_count > 0:
        print(f"Failed conversions: {failed_count} file(s)")



if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nConversion cancelled by user.")
        exit(130)
    except Exception as e:
        print(f"\n\nUnexpected error: {str(e)}")
        print("The application encountered an unexpected error and must exit.")
        exit(1)
