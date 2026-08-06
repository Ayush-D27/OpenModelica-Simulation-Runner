"""
main_window.py

Defines the MainWindow class: a PyQt6 GUI that lets the user select a
compiled OpenModelica executable, provide start/stop simulation times,
and run the simulation.
"""

import os

from PyQt6.QtGui import QFont, QIcon
from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QFileDialog,
    QMessageBox,
    QApplication,
)

from utils.validator import validate_inputs
from utils.runner import run_executable

# Status colors used across the UI to give the user quick visual
# feedback on the current state of the application.
STATUS_COLORS = {
    "ready": "#1565C0",
    "selected": "#0D47A1",
    "running": "#F57C00",
    "success": "green",
    "warning": "orange",
    "error": "red",
}


class MainWindow(QWidget):
    """
    Main GUI window for launching an OpenModelica executable.

    Provides three input fields (executable path, start time, stop
    time) and a Run button that executes the selected OpenModelica
    executable with the given start/stop times as arguments.
    """

    def __init__(self) -> None:
        """Initialize the window, build the UI, and wire up signals."""
        super().__init__()

        self.setWindowTitle("OpenModelica Simulation Runner")
        self.setFixedSize(700, 340)

        icon_path = os.path.join("assets", "icon.png")
        if os.path.exists(icon_path):
            self.setWindowIcon(QIcon(icon_path))

        self.create_widgets()
        self.create_layout()
        self.connect_signals()

    def create_widgets(self) -> None:
        """Create all widgets used by the window."""

        font = QFont()
        font.setPointSize(10)

        self.executable_label = QLabel("Executable")
        self.start_label = QLabel("Start Time")
        self.stop_label = QLabel("Stop Time")
        self.status_label = QLabel()

        for label in (
            self.executable_label,
            self.start_label,
            self.stop_label,
            self.status_label,
        ):
            label.setFont(font)

        self.set_status("Ready", "ready")

        self.executable_input = QLineEdit()
        self.start_input = QLineEdit()
        self.stop_input = QLineEdit()

        self.executable_input.setMinimumHeight(36)
        self.start_input.setMinimumHeight(36)
        self.stop_input.setMinimumHeight(36)

        self.executable_input.setPlaceholderText(
            "Browse OpenModelica executable (.exe)"
        )
        self.start_input.setPlaceholderText("Example: 0")
        self.stop_input.setPlaceholderText("Example: 1")

        self.browse_button = QPushButton("Browse")
        self.run_button = QPushButton("Run Simulation")

        self.browse_button.setMinimumHeight(36)
        self.run_button.setMinimumHeight(42)
        self.run_button.setFixedWidth(220)

        self.browse_button.setStyleSheet("""
            QPushButton{
                background:#1976D2;
                color:white;
                font-weight:bold;
                border-radius:5px;
            }

            QPushButton:hover{
                background:#1565C0;
            }
        """)

        self.run_button.setStyleSheet("""
            QPushButton{
                background:#2E7D32;
                color:white;
                font-weight:bold;
                border-radius:5px;
            }

            QPushButton:hover{
                background:#1B5E20;
            }

            QPushButton:disabled{
                background:#9E9E9E;
            }
        """)

    def create_layout(self) -> None:
        """Arrange widgets into the main window layout."""

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(12)

        executable_layout = QHBoxLayout()
        executable_layout.addWidget(self.executable_input)
        executable_layout.addWidget(self.browse_button)

        main_layout.addWidget(self.executable_label)
        main_layout.addLayout(executable_layout)

        main_layout.addWidget(self.start_label)
        main_layout.addWidget(self.start_input)

        main_layout.addWidget(self.stop_label)
        main_layout.addWidget(self.stop_input)

        main_layout.addSpacing(20)

        button_layout = QHBoxLayout()
        button_layout.addStretch()
        button_layout.addWidget(self.run_button)
        button_layout.addStretch()

        main_layout.addLayout(button_layout)
        main_layout.addSpacing(15)
        main_layout.addWidget(self.status_label)

        self.setLayout(main_layout)

    def connect_signals(self) -> None:
        """Connect widget signals to their handler methods."""
        self.browse_button.clicked.connect(self.browse_file)
        self.run_button.clicked.connect(self.run_simulation)

    def set_status(self, text: str, level: str) -> None:
        """
        Update the status label's text and color together.

        Centralizing this avoids repeating the same setStyleSheet
        block at every call site.

        Args:
            text: Message to display (without the "Status: " prefix).
            level: One of the keys in STATUS_COLORS, selecting the
                color used to convey state at a glance.
        """
        color = STATUS_COLORS.get(level, STATUS_COLORS["ready"])
        self.status_label.setStyleSheet(f"""
            QLabel{{
                color:{color};
                font-weight:bold;
            }}
        """)
        self.status_label.setText(f"Status: {text}")

    def browse_file(self) -> None:
        """Open a file dialog to select the OpenModelica executable."""

        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select OpenModelica Executable",
            "",
            "Executable Files (*.exe);;All Files (*)"
        )

        if file_path:
            self.executable_input.setText(file_path)
            self.set_status(
                f"{os.path.basename(file_path)} selected", "selected"
            )

    def run_simulation(self) -> None:
        """
        Validate inputs and run the selected OpenModelica executable.

        Disables the Run button for the duration of the simulation so
        the user gets clear feedback and cannot trigger overlapping
        runs, then reports success or failure via the status label
        and a message dialog.
        """

        executable = self.executable_input.text().strip()
        start_time = self.start_input.text().strip()
        stop_time = self.stop_input.text().strip()

        if not executable:
            QMessageBox.warning(
                self, "Executable Missing", "Please select an executable."
            )
            return

        valid, message = validate_inputs(start_time, stop_time)

        if not valid:
            QMessageBox.warning(self, "Invalid Input", message)
            return

        self.run_button.setEnabled(False)
        self.set_status("Running simulation...", "running")

        # Force the UI to repaint immediately so the disabled button
        # and "Running..." status are visible before the (blocking)
        # simulation call starts.
        QApplication.processEvents()

        try:
            success, result_message = run_executable(
                executable,
                start_time,
                stop_time,
            )

            self._handle_result(
                executable,
                start_time,
                stop_time,
                success,
                result_message,
            )
        finally:
            self.run_button.setEnabled(True)

    def _handle_result(
        self,
        executable: str,
        start_time: str,
        stop_time: str,
        success: bool,
        message: str,
    ) -> None:
        """Update the status label and show a dialog for a run's outcome."""

        if not success:
            self.set_status("Simulation failed", "error")
            QMessageBox.critical(self, "Execution Error", message)
            return

        executable_folder = os.path.dirname(executable)
        executable_name = os.path.splitext(os.path.basename(executable))[0]
        result_file = os.path.join(
            executable_folder, executable_name + "_res.mat"
        )

        if not os.path.exists(result_file):
            self.set_status("Result file not found", "warning")
            QMessageBox.warning(
                self,
                "Result Missing",
                "Simulation finished but the result (.mat) file "
                "was not found.",
            )
            return

        self.set_status("Simulation completed successfully", "success")
        QMessageBox.information(
            self,
            "Simulation Successful",
            f"Simulation completed successfully.\n\n"
            f"Executable : {os.path.basename(executable)}\n"
            f"Start Time : {start_time}\n"
            f"Stop Time : {stop_time}\n"
            f"Status : Success\n\n"
            f"Result File:\n{result_file}"
        )