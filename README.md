# OpenModelica Simulation Runner

A desktop application developed using **Python** and **PyQt6** that provides a graphical interface for executing compiled **OpenModelica** simulation executables. The application allows users to browse a compiled executable, specify simulation start and stop times, validate inputs, execute the simulation, and verify the generated result file.

---

## Features

- Browse and select a compiled OpenModelica executable (`.exe`)
- Validate simulation start and stop time inputs
- Execute simulations using Python's `subprocess` module
- Pass simulation start and stop times to the executable using OpenModelica's `-override` option
- Automatically detect the generated `.mat` result file
- Display color-coded execution status
- Display success and error messages
- Modular code structure following Object-Oriented Programming (OOP) principles

---

## Technologies Used

- Python 3
- PyQt6
- OpenModelica
- subprocess
- Object-Oriented Programming (OOP)

---

## Project Structure

```text
OpenModelica-Simulation-Runner/
│
├── models/
│   └── NonInteractingTanks/
│       ├── Tank.mo                              # First tank model
│       ├── Tank2.mo                             # Second tank model
│       ├── FlowConnect.mo                       # Connector between tanks
│       ├── TwoConnectedTanks.mo                 # Top-level model
│       ├── package.mo
│       ├── package.order
│       ├── TwoConnectedTanks.exe                # Compiled executable
│       ├── TwoConnectedTanks.bat
│       ├── TwoConnectedTanks_res.mat            # Sample simulation result
│       └── Other generated runtime/profiling files (.json, .xml, .bin, .intdata, .realdata, .log)
│
├── screenshots/
│   ├── main_window.png
│   ├── success_dialog.png
│   └── omedit_output.png
│
├── ui/
│   ├── __init__.py
│   └── main_window.py
│
├── utils/
│   ├── __init__.py
│   ├── runner.py
│   └── validator.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/Ayush-D27/OpenModelica-Simulation-Runner.git
cd OpenModelica-Simulation-Runner
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

---

## How to Run

Run the application:

```bash
python main.py
```

---

## Usage

1. Launch the application.
2. Click **Browse** and select the compiled OpenModelica executable.
3. Enter the **Start Time**.
4. Enter the **Stop Time**.
5. Click **Run Simulation**.
6. View the execution status.
7. Access the generated `.mat` result file in the executable directory.

---

## Input Validation

The application validates user input before executing the simulation.

The required simulation condition is:

`0 <= Start Time < Stop Time < 5`

- Start Time and Stop Time must be integers.
- Start Time must be a non-negative integer.
- Stop Time must be less than **5**.
- Start Time must be less than Stop Time.
- A valid executable must be selected before execution.

---

## Screenshots

### Main Window

![Main Window](screenshots/main_window.png)

### Successful Simulation

![Successful Simulation](screenshots/success_dialog.png)

### Simulation Output in OMEdit

![Simulation Output](screenshots/omedit_output.png)

---

## Known Limitations

- The GUI is unresponsive while a simulation is running, since `subprocess.run()` is a blocking call on the main thread. A future improvement would be to run the executable in a background thread (`QThread`) or via `QProcess` so the interface stays responsive during longer simulations.
- The GUI currently accepts integer start and stop times, as required by the screening task. Stop Time is restricted to values below 5 to satisfy the required simulation condition and the included model configuration (the `Tank.mo` model's outflow logic changes at `time <= 5`). A more general version of this tool would make that bound configurable per model rather than hardcoded.
- Executable discovery for OpenModelica's runtime DLLs relies on the `OPENMODELICAHOME` environment variable being set correctly by the OpenModelica installer; if it is missing, the app still attempts to run the executable but PATH will not include OpenModelica's `bin` folder.

---

## Acknowledgments

This project was developed as part of the **FOSSEE OpenModelica Internship Screening Task**. The included `TwoConnectedTanks` model (two non-interacting tanks connected via a shared flow connector) was built and compiled in OMEdit as the target simulation for this GUI to run.