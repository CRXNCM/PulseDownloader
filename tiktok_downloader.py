import customtkinter as ctk
from tkinter import messagebox
import threading
import os
import yt_dlp

class TikTokFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        # URL Entry
        self.url_frame = ctk.CTkFrame(self)
        self.url_frame.pack(fill="x", padx=20, pady=(20, 0))

        self.url_label = ctk.CTkLabel(self.url_frame, text="TikTok URL:")
        self.url_label.pack(side="left", padx=(0, 10))

        self.url_entry = ctk.CTkEntry(self.url_frame, width=400, placeholder_text="Paste TikTok video URL here...")
        self.url_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))

        self.fetch_button = ctk.CTkButton(self.url_frame, text="Fetch", width=100, command=self.fetch_video_info)
        self.fetch_button.pack(side="right")

        # Video Info Frame
        self.info_frame = ctk.CTkFrame(self)
        self.info_frame.pack(fill="x", padx=20, pady=20)

        self.title_label = ctk.CTkLabel(self.info_frame, text="", wraplength=500)
        self.title_label.pack(pady=10)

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

        self.video_info = None
        self.ydl_opts = {
            'format': 'best',
            'outtmpl': os.path.expanduser('~/Downloads/%(title)s.%(ext)s')
        }

    def fetch_video_info(self):
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showerror("Error", "Please enter a TikTok URL")
            return

        self.fetch_button.configure(state="disabled")
        self.status_label.configure(text="Fetching video information...")

        def fetch():
            try:
                with yt_dlp.YoutubeDL(self.ydl_opts) as ydl:
                    self.video_info = ydl.extract_info(url, download=False)
                    self.title_label.configure(text=self.video_info.get('title', 'Unknown Title'))
                    self.download_button.configure(state="normal")
                    self.status_label.configure(text="Ready to download")
            except Exception as e:
                messagebox.showerror("Error", str(e))
                self.status_label.configure(text="Error fetching video information")
            finally:
                self.fetch_button.configure(state="normal")

        threading.Thread(target=fetch, daemon=True).start()

    def start_download(self):
        if not self.video_info:
            return

        self.download_button.configure(state="disabled")
        self.progress_bar.grid()
        self.status_label.configure(text="Downloading...")

        def download_progress_hook(d):
            if d['status'] == 'downloading':
                try:
                    total_bytes = d.get('total_bytes') or d.get('total_bytes_estimate', 0)
                    downloaded_bytes = d.get('downloaded_bytes', 0)
                    if total_bytes:
                        percentage = downloaded_bytes / total_bytes
                        self.progress_bar.set(percentage)
                        self.status_label.configure(
                            text=f"Downloaded: {downloaded_bytes/1024/1024:.1f}MB / {total_bytes/1024/1024:.1f}MB")
                except Exception:
                    pass

        def download():
            try:
                ydl_opts = dict(self.ydl_opts)
                ydl_opts['progress_hooks'] = [download_progress_hook]
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    ydl.download([self.video_info['webpage_url']])
                self.status_label.configure(text="Download completed!")
                messagebox.showinfo("Success", "Video downloaded successfully to Downloads folder")
            except Exception as e:
                messagebox.showerror("Error", str(e))
                self.status_label.configure(text="Download failed")
            finally:
                self.download_button.configure(state="normal")
                self.progress_bar.grid_remove()

        threading.Thread(target=download, daemon=True).start()