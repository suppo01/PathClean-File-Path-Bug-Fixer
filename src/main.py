# main.py
import argparse
import os

from detect_static_analysis import analyze_folder_access
from OpenCode_runner import run_opencode_prompt_sync
from pathlib import Path
from rich.console import Console
from rich import print
from rich.panel import Panel
from rich.text import Text


def main():
    console = Console()
    parser = argparse.ArgumentParser(
        description="WinClean - Windows Path Cleaning Engine"
    )


    parser.add_argument("--root", help="Filesystem root path")
    parser.add_argument("--script-path", help="Python script file")
    parser.add_argument("--path-command", help="Command path for static analysis")

    args = parser.parse_args()

    def validate_and_normalize_path(path):
        if path:
            normalized = str(Path(path).resolve())
            if not os.path.exists(normalized):
                raise FileNotFoundError(f"Path does not exist: {normalized}")
            return normalized
        return None

    try:
        root = validate_and_normalize_path(args.root)
        script_path = validate_and_normalize_path(args.script_path)
        path_command = args.path_command  # Don't validate - it's a command string

        input_path = (
            script_path or path_command
        )  # Use script_path if available, else path_command

        if not input_path:
            raise ValueError(
                "--script-path or --path-command required for analysis."
            )

        console.print()
        console.print(f"\nRunning static analysis on {input_path} with root {root or 'None'}!", style="bold yellow")
        # Pass the original path_command string for command analysis
        illegal_character_errors, reserved_device_errors, unc_path_errors, file_does_not_exist_errors, mixed_slash_errors, missing_drive_letter_errors, symbolic_analysis_results = analyze_folder_access(input_path, root or "")

        console.print("\nAnalysis complete.", style="bold cyan")
        console.print()
        panel = Panel(renderable=Text("Issues found:\n" + "Illegal Characters:\n" + "\n".join(err for err in illegal_character_errors) if illegal_character_errors else 
                                      "No illegal character issues detected.") + "\n" +
                                      Text("\nReserved Devices:\n" + "\n".join(err for err in reserved_device_errors) if reserved_device_errors else 
                                      "No reserved device issues detected.") + "\n" +
                                      Text("\nUNC Paths:\n" + "\n".join(err for err in unc_path_errors) if unc_path_errors else 
                                      "No UNC path issues detected.") + "\n" +
                                      Text("\nFile Does Not Exist:\n" + "\n".join(err for err in file_does_not_exist_errors) if file_does_not_exist_errors else 
                                      "No file does not exist issues detected.") + "\n" +
                                      Text("\nMixed Slashes:\n" + "\n".join(err for err in mixed_slash_errors) if mixed_slash_errors else 
                                      "No mixed slash issues detected.") + "\n" +
                                      Text("\nMissing Drive Letters:\n" + "\n".join(err for err in missing_drive_letter_errors) if missing_drive_letter_errors else 
                                      "No missing drive letter issues detected.") + "\n" +
                                      Text("\nSymbolic Analysis Error Results:\n" + "\n".join(err for err in symbolic_analysis_results) if symbolic_analysis_results else 
                                      "No symbolic analysis issues detected."), style="bold red"
                                      if illegal_character_errors or reserved_device_errors or unc_path_errors or file_does_not_exist_errors or mixed_slash_errors or missing_drive_letter_errors or symbolic_analysis_results else
                                      "bold green", title="Static Analysis Results")
        print(panel)
        if not (illegal_character_errors or reserved_device_errors or unc_path_errors or file_does_not_exist_errors or mixed_slash_errors or missing_drive_letter_errors or symbolic_analysis_results):
            print("Proceeding to OpenCode prompt for further analysis...")
            print(run_opencode_prompt_sync(broken_code=input_path or ""))
        console.print()

    except (FileNotFoundError, ValueError) as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
