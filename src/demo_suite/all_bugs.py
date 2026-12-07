"""This module contains code that targets all faults for Windows file paths for static analysis testing."""

def main():
    """Code Targeting Reserved Devices and Wrong File Paths for Static Analysis Testing."""
    # This is a reserved device name on Windows
    with open(r"test_suite/NUL", "w", encoding="utf-8") as f:
        f.write("This will cause an error on Windows due to reserved device names.")

    # This is a wrong file path that may cause issues
    with open(r"test_suite/invalid/path/to/file.txt", "w", encoding="utf-8") as f:
        f.write("This will cause an error due to invalid path.")

    # This is a set of mixed slashes that may cause issues
        with open(r"test_suite\\test_suite_Z3_symbolic/test_paths_Z3.py", "w", encoding="utf-8") as f:
            f.write("This will cause an error due to mixed slash styles.")

    # This is a raw UNC file path that is also invalid that may cause issues
        with open(r"\\invalid\\path\\to\\file.txt", "w", encoding="utf-8") as f:
            f.write("This will cause an error due to invalid UNC path.")

    # This is a file path missing a drive letter that may cause issues
        with open(r"/demo_suite/reserved_devices_and_wrong_file.py", "w", encoding="utf-8") as f:
            f.write("This will cause an error due to a missing drive letter and the folder not being recognized.")

    # This is a file path containing illegal characters that may cause issues
        with open(r"demo_!suite/reserved_devices_*and_wrong_fi|e.py", "w", encoding="utf-8") as f:
                f.write("This will cause an error due to illegal characters.")

    # This is a combination of all possible faults that may cause issues
    with open(r":test_suite\\COM8/invalid\\path/to<>/file.!txt", "w", encoding="utf-8") as f:
        f.write("This will cause an error due to a missing drive letter, mixed slash styles, a reserved device name, illegal characters, and an invalid path.")

if __name__ == "__main__":
    main()