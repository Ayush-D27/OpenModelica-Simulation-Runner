"""
Runner utility for launching the OpenModelica executable.
"""

import os
import subprocess


def run_executable(
    executable_path: str,
    start_time: str,
    stop_time: str,
) -> tuple[bool, str]:
    """
    Execute the OpenModelica executable with the given time range.

    Parameters
    ----------
    executable_path : str
        Path of the executable.
    start_time : str
        Simulation start time.
    stop_time : str
        Simulation stop time.

    Returns
    -------
    tuple
        (True, success_message)
        or
        (False, error_message)
    """

    executable_path = os.path.abspath(executable_path)

    if not os.path.isfile(executable_path):
        return False, f"Executable not found:\n{executable_path}"

    working_dir = os.path.dirname(executable_path)

    command = [
        executable_path,
        f"-override=startTime={start_time},stopTime={stop_time}",
    ]

    env = os.environ.copy()
    om_bin = _find_openmodelica_bin()

    if om_bin:
        env["PATH"] = om_bin + os.pathsep + env["PATH"]

    try:
        result = subprocess.run(
            command,
            cwd=working_dir,
            env=env,
            capture_output=True,
            text=True,
        )
    except OSError as error:
        # Covers cases like a non-executable file, missing permissions,
        # or a corrupted binary that the OS itself refuses to launch.
        return False, f"Failed to launch executable:\n{error}"

    if result.returncode != 0:
        return (
            False,
            f"Return Code: {result.returncode}\n\n"
            f"STDOUT:\n{result.stdout}\n\n"
            f"STDERR:\n{result.stderr}",
        )

    return True, "Simulation completed successfully.\n\n" + result.stdout


def _find_openmodelica_bin() -> str | None:
    """
    Locate the OpenModelica "bin" folder so its DLLs are on PATH.

    Checks the OPENMODELICAHOME environment variable first, since
    that is set automatically by a standard OpenModelica install and
    works across machines and versions. Returns None if it cannot be
    determined, in which case the executable is run with the PATH
    unchanged.
    """

    om_home = os.environ.get("OPENMODELICAHOME")

    if om_home:
        bin_path = os.path.join(om_home, "bin")

        if os.path.isdir(bin_path):
            return bin_path

    return None