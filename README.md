# OpenModelica Simulation Runner

A desktop application developed using **Python** and **PyQt6** that provides a graphical interface for executing compiled **OpenModelica** simulation executables. The application allows users to browse a compiled executable, specify simulation start and stop times, validate inputs, execute the simulation, and verify the generated result file.

---

## Features

- Browse and select a compiled OpenModelica executable (`.exe`)
- Validate simulation start and stop time inputs
- Execute simulations using Python's `subprocess` module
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
│       ├── Modelica source files (.mo)
│       ├── package.mo
│       ├── package.order
│       ├── TwoConnectedTanks.exe
│       ├── TwoConnectedTanks.bat
│       ├── Generated runtime files
│       └── TwoConnectedTanks_res.mat
│
├── screenshots/
│   ├── main_window.png
│   ├── success_dialog.png
│   └── omedit_output.png
│
├── ui/
│   └── main_window.py
│
├── utils/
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

## Acknowledgments

This project was developed as part of the **FOSSEE OpenModelica Internship Screening Task**.