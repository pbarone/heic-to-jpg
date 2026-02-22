"""
Unit tests for HEIC to JPG converter core functionality.
"""
import os
import tempfile
import shutil
from pathlib import Path
from heic_to_jpg import validate_folder, discover_heic_files, convert_heic_to_jpg


def test_validate_folder_with_valid_directory():
    """Test that validate_folder returns True for a valid directory."""
    with tempfile.TemporaryDirectory() as tmpdir:
        assert validate_folder(tmpdir) is True


def test_validate_folder_with_nonexistent_path():
    """Test that validate_folder returns False for a non-existent path."""
    assert validate_folder("/nonexistent/path/12345") is False


def test_validate_folder_with_file_instead_of_directory():
    """Test that validate_folder returns False when given a file path."""
    with tempfile.NamedTemporaryFile(delete=False) as tmpfile:
        tmpfile_path = tmpfile.name
    
    try:
        assert validate_folder(tmpfile_path) is False
    finally:
        os.unlink(tmpfile_path)


def test_discover_heic_files_in_empty_folder():
    """Test that discover_heic_files returns empty list for empty folder."""
    with tempfile.TemporaryDirectory() as tmpdir:
        result = discover_heic_files(tmpdir)
        assert result == []


def test_discover_heic_files_with_no_heic_files():
    """Test that discover_heic_files returns empty list when no HEIC files present."""
    with tempfile.TemporaryDirectory() as tmpdir:
        # Create some non-HEIC files
        Path(tmpdir, "test.jpg").touch()
        Path(tmpdir, "test.png").touch()
        Path(tmpdir, "test.txt").touch()
        
        result = discover_heic_files(tmpdir)
        assert result == []


def test_discover_heic_files_with_heic_files():
    """Test that discover_heic_files finds .heic and .HEIC files."""
    with tempfile.TemporaryDirectory() as tmpdir:
        # Create test files
        heic_lower = Path(tmpdir, "test1.heic")
        heic_upper = Path(tmpdir, "test2.HEIC")
        other_file = Path(tmpdir, "test.jpg")
        
        heic_lower.touch()
        heic_upper.touch()
        other_file.touch()
        
        result = discover_heic_files(tmpdir)
        
        # Should find exactly 2 HEIC files
        assert len(result) == 2
        assert str(heic_lower) in result
        assert str(heic_upper) in result
        assert str(other_file) not in result


def test_convert_heic_to_jpg_with_invalid_file():
    """Test that convert_heic_to_jpg returns False for invalid file."""
    with tempfile.TemporaryDirectory() as tmpdir:
        # Create a fake HEIC file (just text)
        fake_heic = Path(tmpdir, "fake.heic")
        fake_heic.write_text("This is not a real HEIC file")
        
        output_jpg = Path(tmpdir, "output.jpg")
        
        result = convert_heic_to_jpg(str(fake_heic), str(output_jpg))
        assert result is False
        assert not output_jpg.exists()


if __name__ == "__main__":
    # Run tests manually
    print("Running tests...")
    
    test_validate_folder_with_valid_directory()
    print("✓ test_validate_folder_with_valid_directory")
    
    test_validate_folder_with_nonexistent_path()
    print("✓ test_validate_folder_with_nonexistent_path")
    
    test_validate_folder_with_file_instead_of_directory()
    print("✓ test_validate_folder_with_file_instead_of_directory")
    
    test_discover_heic_files_in_empty_folder()
    print("✓ test_discover_heic_files_in_empty_folder")
    
    test_discover_heic_files_with_no_heic_files()
    print("✓ test_discover_heic_files_with_no_heic_files")
    
    test_discover_heic_files_with_heic_files()
    print("✓ test_discover_heic_files_with_heic_files")
    
    test_convert_heic_to_jpg_with_invalid_file()
    print("✓ test_convert_heic_to_jpg_with_invalid_file")
    
    print("\nAll tests passed!")
