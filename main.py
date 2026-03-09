import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image, ImageGrab, ImageTk
import os
import threading
from converter import convert_image, SUPPORTED_FORMATS






ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Image Converter - Studio Edition")
        self.geometry("1100x700")
        self.minsize(900, 600)

        # Set app icon
        import sys
        if getattr(sys, 'frozen', False):
            icon_path = os.path.join(sys._MEIPASS, "icon.ico")
        else:
            icon_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "icon.ico")
        if os.path.exists(icon_path):
            self.iconbitmap(icon_path)
            self.after(200, lambda: self.iconbitmap(icon_path))  # re-apply after CTk init
        
        self.folders = [{"name": "Imported Photos", "files": []}]
        self.active_folder_idx = 0
        self.selected_file_id = None
        self.file_id_counter = 0
        self.dragged_file_id = None
        self.output_dir = ""
        self.format_qualities = {'JPEG': 85, 'WEBP': 80, 'AVIF': 50}

        # Grid Layout: 3 Columns (Sidebar Left, Center Canvas, Sidebar Right)
        self.grid_columnconfigure(0, weight=0, minsize=200) # Left Sidebar
        self.grid_columnconfigure(1, weight=1)              # Center Canvas
        self.grid_columnconfigure(2, weight=0, minsize=280) # Right Sidebar
        self.grid_rowconfigure(0, weight=1)

        # ------------------- LEFT SIDEBAR (TOOLS & GALLERY) -------------------
        self.left_sidebar = ctk.CTkFrame(self, fg_color=("gray85", "gray13"), corner_radius=0)
        self.left_sidebar.grid(row=0, column=0, sticky="nsew")
        
        # Tools Title
        self.tools_label = ctk.CTkLabel(self.left_sidebar, text="Library", font=ctk.CTkFont(size=18, weight="bold"))
        self.tools_label.pack(pady=(20, 10), padx=15, anchor="w")

        # Action Buttons
        self.btn_open = ctk.CTkButton(self.left_sidebar, text="Open Files...", command=self.select_files, fg_color=("gray80", "gray25"), text_color=("gray10", "gray90"))
        self.btn_open.pack(fill="x", padx=15, pady=5)
        
        self.btn_paste = ctk.CTkButton(self.left_sidebar, text="Paste from Clipboard", command=self.paste_from_clipboard, fg_color=("gray80", "gray25"), text_color=("gray10", "gray90"))
        self.btn_paste.pack(fill="x", padx=15, pady=5)
        
        self.btn_new_folder = ctk.CTkButton(self.left_sidebar, text="New Folder", command=self.create_folder, fg_color=("gray80", "gray25"), text_color=("gray10", "gray90"))
        self.btn_new_folder.pack(fill="x", padx=15, pady=5)

        # Gallery ListBox (simulated with scrollable frame)
        self.gallery_label = ctk.CTkLabel(self.left_sidebar, text="Project Explorer", font=ctk.CTkFont(size=14, weight="bold"))
        self.gallery_label.pack(pady=(20, 5), padx=15, anchor="w")

        self.gallery_frame = ctk.CTkScrollableFrame(self.left_sidebar, fg_color="transparent")
        self.gallery_frame.pack(fill="both", expand=True, padx=10, pady=(0, 15))


        # ------------------- CENTER CANVAS (PREVIEW) -------------------
        self.center_frame = ctk.CTkFrame(self, fg_color=("gray95", "gray8"), corner_radius=0)
        self.center_frame.grid(row=0, column=1, sticky="nsew")
        
        self.preview_label = ctk.CTkLabel(self.center_frame, text="No Image Selected", text_color="gray", font=ctk.CTkFont(size=20))
        self.preview_label.pack(expand=True)
        self.preview_image_widget = None

        # ------------------- RIGHT SIDEBAR (PROPERTIES) -------------------
        self.right_sidebar = ctk.CTkFrame(self, fg_color=("gray90", "gray10"), corner_radius=0)
        self.right_sidebar.grid(row=0, column=2, sticky="nsew")

        self.props_label = ctk.CTkLabel(self.right_sidebar, text="Properties", font=ctk.CTkFont(size=18, weight="bold"))
        self.props_label.pack(pady=(20, 15), padx=15, anchor="w")

        # Card: Export Settings
        self.export_card = ctk.CTkFrame(self.right_sidebar, fg_color=("gray85", "gray17"), corner_radius=10)
        self.export_card.pack(fill="x", padx=15, pady=10, ipadx=5, ipady=10)

        ctk.CTkLabel(self.export_card, text="Format Target", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=10, pady=(0,5))
        self.format_var = ctk.StringVar(value="JPEG")
        self.format_dropdown = ctk.CTkOptionMenu(
            self.export_card, 
            values=SUPPORTED_FORMATS, 
            variable=self.format_var, 
            command=self.on_format_change,
            fg_color=("gray85", "gray17"),
            button_color=("gray85", "gray17"),
            button_hover_color=("gray80", "gray25"),
            dropdown_fg_color=("gray80", "gray20"),
            dropdown_hover_color=("gray75", "gray25"),
            text_color=("gray10", "gray90"),
            dropdown_font=ctk.CTkFont(size=14)
        )
        self.format_dropdown.pack(fill="x", padx=10, pady=(0, 15))

        self.quality_label = ctk.CTkLabel(self.export_card, text="Quality: 85", font=ctk.CTkFont(weight="bold"))
        self.quality_label.pack(anchor="w", padx=10, pady=(0, 5))
        self.quality_slider = ctk.CTkSlider(self.export_card, from_=1, to=100, command=self.update_quality_label, button_color="#3B8ED0")
        self.quality_slider.set(85)
        self.quality_slider.pack(fill="x", padx=10, pady=(0, 15))

        # Card: Location
        self.location_card = ctk.CTkFrame(self.right_sidebar, fg_color=("gray85", "gray17"), corner_radius=10)
        self.location_card.pack(fill="x", padx=15, pady=10, ipadx=5, ipady=10)

        ctk.CTkLabel(self.location_card, text="Save Location", font=ctk.CTkFont(weight="bold")).pack(anchor="w", padx=10, pady=(0, 5))
        self.select_dir_btn = ctk.CTkButton(self.location_card, text="Choose Folder", command=self.select_directory, fg_color=("gray80", "gray25"), text_color=("gray10", "gray90"))
        self.select_dir_btn.pack(fill="x", padx=10, pady=(0, 5))
        self.selected_dir_label = ctk.CTkLabel(self.location_card, text="Default: Source Folder", text_color="gray", font=ctk.CTkFont(size=11))
        self.selected_dir_label.pack(padx=10, anchor="w")

        # Spacing to push convert bottom
        ctk.CTkFrame(self.right_sidebar, fg_color="transparent", height=10).pack(fill="both", expand=True)

        # Status & ProgressBar inside right panel
        self.progress_bar = ctk.CTkProgressBar(self.right_sidebar, height=8, corner_radius=5)
        self.progress_bar.pack(fill="x", padx=15, pady=(0, 5))
        self.progress_bar.set(0)
        
        self.status_label = ctk.CTkLabel(self.right_sidebar, text="Ready", text_color="gray")
        self.status_label.pack(padx=15, pady=(0, 10))

        self.convert_btn = ctk.CTkButton(self.right_sidebar, text="Convert All", command=self.start_conversion, font=ctk.CTkFont(size=18, weight="bold"), height=50, corner_radius=8, fg_color="#1E90FF", hover_color="#007ACC")
        self.convert_btn.pack(fill="x", side="bottom", padx=15, pady=(0, 20))

        # Bind resize event to recalculate preview image size
        self.center_frame.bind("<Configure>", self.on_resize)


    # --- LOGIC & ACTIONS ---

    def create_folder(self):
        prompt = ctk.CTkInputDialog(text="Enter folder name:", title="New Folder")
        name = prompt.get_input()
        if name:
            self.folders.append({"name": name, "files": []})
            self.active_folder_idx = len(self.folders) - 1
            self.refresh_gallery_ui()

    def add_to_gallery(self, filepath, img_obj):
        self.file_id_counter += 1
        file_item = {"id": self.file_id_counter, "path": filepath, "image": img_obj, "selected": True}
        self.folders[self.active_folder_idx]["files"].append(file_item)
        self.selected_file_id = self.file_id_counter
        self.refresh_gallery_ui()
        self.update_preview()

    def get_file_by_id(self, file_id):
        for f in self.folders:
            for item in f["files"]:
                if item["id"] == file_id:
                    return item
        return None

    def delete_file(self, file_id):
        for f in self.folders:
            f["files"] = [item for item in f["files"] if item["id"] != file_id]
        if self.selected_file_id == file_id:
            self.selected_file_id = None
        self.refresh_gallery_ui()
        self.update_preview()

    def delete_folder(self, folder_idx):
        if len(self.folders) > 1:
            del self.folders[folder_idx]
            self.active_folder_idx = 0
            self.selected_file_id = None
            self.refresh_gallery_ui()
            self.update_preview()
        else:
            messagebox.showwarning("Warning", "Cannot delete the only remaining folder.")

        self.update_preview()

    def move_file(self, file_id, target_folder_idx):
        file_item, source_folder = None, None
        for idx, f in enumerate(self.folders):
            for item in f["files"]:
                if item["id"] == file_id:
                    file_item = item
                    source_folder = idx
                    break
            if file_item: break
            
        if file_item and source_folder != target_folder_idx:
            self.folders[source_folder]["files"] = [i for i in self.folders[source_folder]["files"] if i["id"] != file_id]
            self.folders[target_folder_idx]["files"].append(file_item)
            self.refresh_gallery_ui()

    def show_context_menu(self, event, file_id):
        import tkinter as tk

        # Close any existing context menu — if already open, just close and return (toggle)
        if hasattr(self, '_context_popup') and self._context_popup:
            try:
                self._context_popup.grab_release()
                self._context_popup.destroy()
            except Exception:
                pass
            self._context_popup = None
            return

        popup = tk.Toplevel(self)
        popup.overrideredirect(True)
        popup.attributes("-topmost", True)
        popup.configure(bg="#1e1e1e", bd=0, highlightthickness=1, highlightbackground="#444444")
        self._context_popup = popup

        def close_popup(action=None):
            self._context_popup = None
            try:
                self.unbind_all("<Button-1>")
                self.unbind_all("<Button-3>")
                popup.destroy()
            except Exception:
                pass
            if action:
                self.after(10, action)

        def make_btn(parent, text, fg, hover_bg, command):
            lbl = tk.Label(parent, text=text, bg="#1e1e1e", fg=fg,
                           font=("Segoe UI", 11), padx=12, pady=6, anchor="w", cursor="hand2")
            lbl.pack(fill="x")
            lbl.bind("<Enter>", lambda e: lbl.configure(bg=hover_bg))
            lbl.bind("<Leave>", lambda e: lbl.configure(bg="#1e1e1e"))
            lbl.bind("<Button-1>", lambda e: command())
            return lbl

        # Section label
        tk.Label(popup, text="Move to:", bg="#1e1e1e", fg="#888888",
                 font=("Segoe UI", 9), padx=12, pady=4, anchor="w").pack(fill="x")

        for idx, folder in enumerate(self.folders):
            make_btn(popup, f"  📂  {folder['name']}", "white", "#1f538d",
                     lambda fi=idx: close_popup(lambda f=fi: self.move_file(file_id, f)))

        # Separator
        tk.Frame(popup, bg="#444444", height=1).pack(fill="x", padx=8, pady=4)

        # Delete button
        make_btn(popup, "  🗑   Delete", "#ff6b6b", "#5c1a1a",
                 lambda: close_popup(lambda: self.delete_file(file_id)))

        popup.update_idletasks()
        w = max(popup.winfo_reqwidth(), 180)
        h = popup.winfo_reqheight()
        popup.geometry(f"{w}x{h}+{event.x_root}+{event.y_root}")

        popup.bind("<Escape>", lambda e: close_popup())

        # Close popup when clicking anywhere outside it
        def on_click_outside(e):
            try:
                if popup.winfo_exists():
                    px = popup.winfo_rootx()
                    py = popup.winfo_rooty()
                    pw = popup.winfo_width()
                    ph = popup.winfo_height()
                    if not (px <= e.x_root <= px + pw and py <= e.y_root <= py + ph):
                        close_popup()
            except Exception:
                pass

        self.after(100, lambda: self.bind_all("<Button-1>", on_click_outside))
        self.after(100, lambda: self.bind_all("<Button-3>", on_click_outside))

    def refresh_gallery_ui(self):
        # Clear existing
        for widget in self.gallery_frame.winfo_children():
            widget.destroy()

        for folder_idx, folder in enumerate(self.folders):
            is_active = (folder_idx == self.active_folder_idx)
            header_color = ("gray75", "gray25") if is_active else "transparent"
            text_color = ("black", "white") if is_active else ("gray40", "gray60")

            f_frame = ctk.CTkFrame(self.gallery_frame, fg_color=header_color, corner_radius=4)
            f_frame.pack(fill="x", pady=(5, 2))
            f_frame.folder_idx = folder_idx

            f_btn = ctk.CTkButton(f_frame, text=f"📂 {folder['name']}", anchor="w", fg_color="transparent", 
                                  hover_color=("gray70", "gray30"), text_color=text_color, font=ctk.CTkFont(weight="bold"),
                                  command=lambda i=folder_idx: self.set_active_folder(i))
            f_btn.pack(side="left", fill="x", expand=True)
            f_btn.folder_idx = folder_idx

            x_btn = ctk.CTkButton(f_frame, text="X", width=26, height=26, fg_color="transparent", hover_color="#dc3545",
                                 text_color=text_color, font=ctk.CTkFont(size=14, weight="bold"), command=lambda i=folder_idx: self.delete_folder(i))
            x_btn.pack(side="right", padx=2)
            x_btn.folder_idx = folder_idx

            # Files
            for item in folder["files"]:
                fid = item["id"]
                is_sel = (fid == self.selected_file_id)
                item_color = ("gray80", "gray20") if is_sel else "transparent"

                i_frame = ctk.CTkFrame(self.gallery_frame, fg_color=item_color, corner_radius=4)
                i_frame.pack(fill="x", padx=(15, 0), pady=1)
                i_frame.folder_idx = folder_idx

                var = ctk.BooleanVar(value=item.get("selected", True))
                def toggle(f=fid, v=var):
                    it = self.get_file_by_id(f)
                    if it: it["selected"] = v.get()

                chk = ctk.CTkCheckBox(i_frame, text="", variable=var, width=20, height=20, checkbox_width=18, checkbox_height=18, command=toggle)
                chk.pack(side="left", padx=(5, 0))
                chk.folder_idx = folder_idx

                name = os.path.basename(item["path"])
                if len(name) > 15: name = name[:12] + "..."

                i_btn = ctk.CTkButton(i_frame, text=f"• {name}", anchor="w", fg_color="transparent",
                                      text_color=("gray10", "gray90"), hover_color=("gray75", "gray25"),
                                      command=lambda i=fid: self.select_image_by_id(i))
                i_btn.pack(side="left", fill="x", expand=True)
                i_btn.folder_idx = folder_idx
                # Bind context menu
                i_btn.bind("<Button-3>", lambda e, f=fid: self.show_context_menu(e, f))

    def select_files(self):
        files = filedialog.askopenfilenames(title="Select Images")
        for f in files:
            try:
                img = Image.open(f)
                self.add_to_gallery(f, img)
            except Exception as e:
                print(f"Failed to open {f}: {e}")

    def paste_from_clipboard(self):
        try:
            img = ImageGrab.grabclipboard()
            if isinstance(img, Image.Image):
                # Save temporarily to trick the converter structure
                temp_path = os.path.join(os.path.expanduser("~"), "clipboard_image.png")
                img.save(temp_path, "PNG")
                self.add_to_gallery(temp_path, img)
            else:
                messagebox.showinfo("Clipboard", "No image found in clipboard.")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to read clipboard: {e}")

    def on_resize(self, event):
        # Debounce or simply update preview when canvas resizes
        if self.selected_file_id is not None:
            self.update_preview()

    def update_preview(self):
        item = self.get_file_by_id(self.selected_file_id)
        if hasattr(self, 'preview_label') and self.preview_label and not self.preview_label.winfo_exists():
            self.preview_label = None
            
        if not item:
            if self.preview_image_widget:
                self.preview_image_widget.destroy()
                self.preview_image_widget = None
            if self.preview_label and not self.preview_label.winfo_ismapped():
                self.preview_label.pack(expand=True)
            return

        if self.preview_label and self.preview_label.winfo_exists() and self.preview_label.winfo_ismapped():
            self.preview_label.pack_forget()

        img = item['image']
        
        # get available size
        center_w = self.center_frame.winfo_width()
        center_h = self.center_frame.winfo_height()
        
        if center_w < 10 or center_h < 10:
            return # too small, window is probably starting

        # Calculate ratio
        ratio_w = center_w / img.width
        ratio_h = center_h / img.height
        ratio = min(ratio_w, ratio_h) * 0.9 # 90% of available space

        new_size = (int(img.width * ratio), int(img.height * ratio))
        
        # We need to render the image. CTkImage handles HighDPI automatically
        ctk_img = ctk.CTkImage(light_image=img, dark_image=img, size=new_size)

        if self.preview_image_widget is None or not self.preview_image_widget.winfo_exists():
            self.preview_image_widget = ctk.CTkLabel(self.center_frame, text="", image=ctk_img)
            self.preview_image_widget.pack(expand=True)
        else:
            self.preview_image_widget.configure(image=ctk_img)

    def select_directory(self):
        directory = filedialog.askdirectory(title="Select Output Folder")
        if directory:
            self.output_dir = directory
            disp_dir = directory if len(directory) < 25 else f"...{directory[-20:]}"
            self.selected_dir_label.configure(text=disp_dir)

    def update_quality_label(self, value):
        self.quality_label.configure(text=f"Quality: {int(value)}")
        current_format = getattr(self, "format_var", None)
        if current_format and current_format.get() in getattr(self, "format_qualities", {}):
            self.format_qualities[current_format.get()] = int(value)

    def on_format_change(self, choice):
        if choice in ['JPEG', 'WEBP', 'AVIF']:
            self.quality_slider.configure(state="normal")
            self.quality_label.configure(text_color=("gray10", "gray90"))
            q = self.format_qualities.get(choice, 85)
            self.quality_slider.set(q)
            self.quality_label.configure(text=f"Quality: {q}")
        else:
            self.quality_slider.configure(state="disabled")
            self.quality_label.configure(text_color="gray")

    def get_all_files(self):
        files = []
        for f in self.folders:
            files.extend(f["files"])
        return files

    def get_selected_files(self):
        # returns only files where selected == True
        files = []
        for f in self.folders:
            for item in f["files"]:
                if item.get("selected", True):
                    files.append(item)
        return files

    def start_conversion(self):
        if not self.get_selected_files():
            messagebox.showwarning("Warning", "Please select at least one image with its checkbox to convert.")
            return

        self.convert_btn.configure(state="disabled", text="Converting...")
        self.progress_bar.set(0)
        self.status_label.configure(text="Processing...", text_color=("gray10", "gray90"))

        threading.Thread(target=self.convert_process, daemon=True).start()

    def convert_process(self):
        target_files = self.get_selected_files()
        total = len(target_files)
        success_count = 0
        error_msgs = []

        target_format = self.format_var.get()
        quality = int(self.quality_slider.get())

        for i, file_item in enumerate(target_files):
            try:
                file_path = file_item['path']
                # if clipboard logic temp file was used and no out_dir selected, use Desktop
                if not self.output_dir and file_path.endswith("clipboard_image.png"):
                    out_dir = os.path.join(os.path.expanduser("~"), "Desktop")
                else:
                    out_dir = self.output_dir if self.output_dir else os.path.dirname(file_path)
                
                convert_image(file_path, out_dir, target_format, quality)
                success_count += 1
            except Exception as e:
                error_msgs.append(str(e))
                
            progress = (i + 1) / total
            self.after(0, self.progress_bar.set, progress)
            self.after(0, self.status_label.configure, text=f"Processed {i+1}/{total}")

        self.after(0, self.finish_conversion, success_count, total, error_msgs)

    def finish_conversion(self, success_count, total, error_msgs):
        self.convert_btn.configure(state="normal", text="Convert All")
        
        if success_count == total:
            self.status_label.configure(text="Success! Conversion completed.", text_color="#28a745")
            self.after(3000, lambda: self.status_label.configure(text="Ready", text_color="gray"))
        elif success_count > 0:
            self.status_label.configure(text="Finished with errors.", text_color="#ffc107")
            error_text = "\n".join(error_msgs[:5]) + ("\n..." if len(error_msgs) > 5 else "")
            messagebox.showwarning("Partial Success", f"Errors:\n{error_text}")
        else:
            self.status_label.configure(text="Conversion failed.", text_color="#dc3545")
            error_text = "\n".join(error_msgs[:5])
            messagebox.showerror("Error", f"Errors:\n{error_text}")

if __name__ == "__main__":
    app = App()
    app.mainloop()
