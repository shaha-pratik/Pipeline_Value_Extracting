"""Tkinter UI for Gitlab Pipeline search string"""

import configparser
import tkinter as tk
from tkinter import messagebox, scrolledtext, ttk

from pipeline_value_finder.config.config import CONFIG_PATH, load_settings
from pipeline_value_finder.gitlab.gitlab_logic import get_uploaded_report_url


def open_settings_window() -> None:
    """Open a settings window for configuring GitLab and Search option"""
    settings = load_settings()
    win = tk.Toplevel()
    win.title("Configure Settings")
    win.geometry("450x320")

    def create_input(parent_widget, label_text, initial) -> ttk.Entry:
        ttk.Label(parent_widget, text=label_text).pack(anchor="w", pady=3)
        entry = ttk.Entry(parent_widget)
        entry.insert(0, initial)
        entry.pack(fill="x", pady=5)
        return entry

    frame = ttk.Frame(win, padding=15)
    frame.pack(fill="both", expand=True)

    url_entry = create_input(frame, "GitLab URL:", settings["gitlab_url"])
    token_entry = create_input(frame, "GitLab Token:", settings["gitlab_token"])
    project_id_entry = create_input(frame, "Project ID:", settings["project_id"])
    search_text_entry = create_input(frame, "Search text:", settings["search_text"])
    time_offset_day_entry = create_input(frame, "Time offset day:", settings["time_offset_days"])
    time_offset_hour_entry = create_input(frame, "Time offset hour:", settings["time_offset_hours"])
    gitlab_job_name_entry = create_input(frame, "GitLab Job In to Search:", settings["job_name"])

    def save_settings() -> None:
        """
        Save settings to the configuration file.
        """
        config = configparser.ConfigParser()

        config["gitlab"] = {
            "url": url_entry.get().strip(),
            "token": token_entry.get().strip(),
            "project_id": project_id_entry.get().strip(),
        }

        config["search"] = {
            "time_offset_days": time_offset_day_entry.get().strip(),
            "time_offset_hours": time_offset_hour_entry.get().strip(),
            "search_text": search_text_entry.get().strip(),
            "job_name": gitlab_job_name_entry.get().strip(),
        }
        with open(CONFIG_PATH, "w", encoding="utf-8") as f:
            config.write(f)

        messagebox.showinfo("Saved", "Settings updated successfully.")
        win.destroy()

    ttk.Button(frame, text="Save Settings", command=save_settings).pack(pady=15)


def run_search(entry_widget: ttk.Entry, output_widget: scrolledtext.ScrolledText) -> None:
    """Run the pipeline search and display results in the output widget"""

    raw_filter = entry_widget.get().strip()
    if not raw_filter:
        messagebox.showwarning("Missing Inputs", "Please enter pipeline name filters.")
        return

    pipeline_filter = [x.strip() for x in raw_filter.split(",") if x.strip()]

    try:
        results = get_uploaded_report_url(pipeline_filter)
    except Exception as e:
        output_widget.insert(tk.END, f"Error: {e}\n")
        return

    if results:
        for r in results:
            output_widget.insert(tk.END, r + "\n")
    else:
        output_widget.insert(tk.END, "No matching results found. \n")
    return


def main():
    """Main UI entry point"""
    root = tk.Tk()
    root.title("GitLab pipeline jira execution ID")
    root.geometry("520x400")

    menubar = tk.Menu(root)
    file_menu = tk.Menu(menubar, tearoff=0)
    file_menu.add_command(label="Configure Settings", command=open_settings_window)
    file_menu.add_separator()
    file_menu.add_command(label="Exit", command=root.quit)
    menubar.add_cascade(label="File", menu=file_menu)
    root.config(menu=menubar)

    main_frame = ttk.Frame(root, padding=15)
    main_frame.pack(fill="both", expand=True)

    ttk.Label(main_frame, text="Pipelines names filters (comma separated): ").pack(anchor="w")
    pipeline_filter_entry = ttk.Entry(main_frame, width=10)
    pipeline_filter_entry.pack(fill="x", expand=True)

    tk.Button(
        root,
        text="Search",
        command=lambda: run_search(pipeline_filter_entry, output_box),
    ).pack(pady=10)

    ttk.Label(main_frame, text="Result: ").pack(anchor="w")
    output_box = scrolledtext.ScrolledText(root, width=60, height=15)
    output_box.pack(fill="both", expand=True, pady=5)
    root.mainloop()


if __name__ == "__main__":
    main()
