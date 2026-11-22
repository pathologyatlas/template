import os
import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox

import sanitize_sidecar

def convert_svs_to_dzi():
    # Open file dialog to select SVS files
    file_paths = filedialog.askopenfilenames(
        title="Select SVS files",
        filetypes=[("SVS files", "*.svs")]
    )

    if not file_paths:
        messagebox.showinfo("Info", "No files selected.")
        return

    for file_path in file_paths:
        # Get the directory and filename without extension
        directory = os.path.dirname(file_path)
        filename = os.path.splitext(os.path.basename(file_path))[0]
        
        # Construct the output path
        output_path = os.path.join(directory, filename)

        # Run the VIPS command
        try:
            # Only pixels, scale and geometry are published. Tiles get a colour
            # profile only when it is small; a scanner's own profile is megabytes.
            keep, _ = sanitize_sidecar.dzsave_keep(file_path)
            subprocess.run(["vips", "dzsave", file_path, output_path, f"--keep={keep}"], check=True)
            # dzsave copies scanner model, serial and software, scan and conversion
            # dates, and the scanner's file name into this sidecar; keep geometry only.
            sanitize_sidecar.sanitize_file(output_path + "_files/vips-properties.xml")
            # messagebox.showinfo("Success", f"Converted {filename}.svs to DZI format.")
        except subprocess.CalledProcessError as e:
            messagebox.showerror("Error", f"Failed to convert {filename}.svs: {str(e)}")
        except (OSError, ValueError) as e:
            messagebox.showerror(
                "Error",
                f"Converted {filename}.svs but could not strip scanner metadata from "
                f"its vips-properties.xml: {str(e)}\nDo not publish it until this is fixed.")

# Create the main window
root = tk.Tk()
root.title("SVS to DZI Converter")
root.geometry("300x100")

# Create and pack the convert button
convert_button = tk.Button(root, text="Select and Convert SVS Files", command=convert_svs_to_dzi)
convert_button.pack(expand=True)

# Start the GUI event loop
root.mainloop()
