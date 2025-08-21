import customtkinter as ctk
from pytube import YouTube
from tkinter import messagebox
import threading
import os

class YouTubeFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        # URL Entry
        self.url_frame = ctk.CTkFrame(self)
        self.url_frame.pack(fill="x", padx=20, pady=(20, 0))

        self.url_label = ctk.CTkLabel(self.url_frame, text="YouTube URL:")
        self.url_label.pack(side="left", padx=(0, 10))

        self.url_entry = ctk.CTkEntry(self.url_frame, width=400, placeholder_text="Paste YouTube URL here...")
        self.url_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))

        self.fetch_button = ctk.CTkButton(self.url_frame, text="Fetch", width=100, command=self.fetch_video_info)
        self.fetch_button.pack(side="right")

        # Video Info Frame
        self.info_frame = ctk.CTkFrame(self)
        self.info_frame.pack(fill="x", padx=20, pady=20)

        self.title_label = ctk.CTkLabel(self.info_frame, text="", wraplength=500)
        self.title_label.pack(pady=10)

        # Quality Selection
        self.quality_var = ctk.StringVar(value="")
        self.quality_menu = ctk.CTkOptionMenu(self.info_frame, variable=self.quality_var,
                                             values=[], state="disabled")
        self.quality_menu.pack(pady=10)

        # Download Button
        self.download_button = ctk.CTkButton(self.info_frame, text="Download",
                                            command=self.start_download, state="disabled")
        self.download_button.pack(pady=10)

        # Progress Bar
        self.progress_bar = ctk.CTkProgressBar(self.info_frame)
        self.progress_bar.set(0)
        self.progress_bar.pack(pady=10, fill="x")
        self.progress_bar.grid_remove()

        # Status Label
        self.status_label = ctk.CTkLabel(self.info_frame, text="")
        self.status_label.pack(pady=10)

        self.yt = None
        self.streams = None

    def fetch_video_info(self):
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showerror("Error", "Please enter a YouTube URL")
            return

        self.fetch_button.configure(state="disabled")
        self.status_label.configure(text="Fetching video information...")

        def fetch():
            try:
                self.yt = YouTube(url)
                self.streams = self.yt.streams.filter(progressive=True)
                qualities = [f"{s.resolution} ({s.filesize_mb:.1f} MB)" for s in self.streams]

                self.title_label.configure(text=self.yt.title)
                self.quality_menu.configure(values=qualities, state="normal")
                self.quality_var.set(qualities[0] if qualities else "")
                self.download_button.configure(state="normal")
                self.status_label.configure(text="Ready to download")
            except Exception as e:
                messagebox.showerror("Error", str(e))
                self.status_label.configure(text="Error fetching video information")
            finally:
                self.fetch_button.configure(state="normal")

        threading.Thread(target=fetch, daemon=True).start()

    def start_download(self):
        if not self.yt or not self.streams:
            return

        save_path = os.path.expanduser("~/Downloads")
        selected_quality = self.quality_var.get()
        stream = self.streams[self.quality_menu.get_current_option_index()]

        self.download_button.configure(state="disabled")
        self.progress_bar.grid()
        self.status_label.configure(text="Downloading...")

        def on_progress(stream, chunk, bytes_remaining):
            total_size = stream.filesize
            bytes_downloaded = total_size - bytes_remaining
            percentage = bytes_downloaded / total_size
            self.progress_bar.set(percentage)
            self.status_label.configure(
                text=f"Downloaded: {bytes_downloaded/1024/1024:.1f}MB / {total_size/1024/1024:.1f}MB")

        def download():
            try:
                self.yt.register_on_progress_callback(on_progress)
                stream.download(output_path=save_path)
                self.status_label.configure(text="Download completed!")
                messagebox.showinfo("Success", f"Video downloaded successfully to {save_path}")
            except Exception as e:
                messagebox.showerror("Error", str(e))
                self.status_label.configure(text="Download failed")
            finally:
                self.download_button.configure(state="normal")
                self.progress_bar.grid_remove()

        threading.Thread(target=download, daemon=True).start()