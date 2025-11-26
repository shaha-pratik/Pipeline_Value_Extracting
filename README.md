# Gitlab Pipeline Value Extracting

A Python desktop application to search GitLab pipeline job traces and extract specific value mentioned in the
settings.ini, built with Tkinter and GitLab API integration.

---

Features

- Search pipelines based on multiple comma-separated filters.
- Extract specific value from the pipeline.
- Configure GitLab settings (URL, token, project ID, job name, search text, time offsets) via a GUI.
- Handles multiple pipelines and jobs.
- Pylint-clean codebase and structured for maintainability.

---

Installation

1. Clone the repository

    ```bash
    git clone https://github.com/yourusername/pipeline-value-finder.git
    cd pipeline-value-finder
    ```

2. Install Poetry (if not already installed)

   ```bash
   pip install poetry
   ```

3. Install dependencies

   ```bash
   poetry install
   ```

4. Activate virtual environment

   ```bash
    poetry shell
    ```

---

Running the Application

- From root folder run following command
    ```bash
    poetry run python -m pipeline_value_finder.ui.ui_main
    ```

- As Executable

    1. Build with PyInstaller
    2. Execute the file
       ```bash
       build_exe.bat
       ```
    3. Run the executable
       ```
       dist\pipeline-finder.exe
       ```

---

Usage

1. Launch the app.
2. Open File → Configure Settings and set:
    - GitLab URL
    - GitLab private token
    - Project ID
    - job name to search
    - Search text (pattern to match in job trace)
    - Time offset (days and hours)
3. Enter pipeline filters (comma-separated) in the main window.
4. Click Search to fetch and display the uploaded report URLs.

---

Project Structure

```
├── pipeline_value_finder/
│ ├── config/
│ │ ├── config.py # Handles settings and defaults
│ ├── gitlab/
│ │ ├── gitlab_login.py # GitLab authentication
│ │ ├── gitlab_logic.py # Pipeline processing and trace extraction
│ ├── ui/
│ │ ├── ui_main.py # Tkinter GUI
├── README.md
├── pyproject.toml

```

---

Requirements

- Python 3.10+
- Tkinter
- GitLab Python SDK ("python-gitlab")
- Poetry (optional, recommended for dependency management)

---

Notes

- If "settings.ini" does not exist, the app will automatically create a default configuration.
- Exceptions from GitLab or missing configurations will be displayed in the UI.

---

License

GNU GENERAL PUBLIC LICENSE

---

Author

Pratik Shaha
