import customtkinter as ctk
from tkinter import messagebox
import threading
import os
import instaloader
from PIL import Image, ImageTk
import urllib.request
import io

class InstagramFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.L = instaloader.Instaloader(
            download_pictures=True,
            download_videos=True,
            download_video_thumbnails=False,
            download_geotags=False,
            download_comments=False,
            save_metadata=False,
            post_metadata_txt_pattern="",
            dirname_pattern=os.path.expanduser("~/Downloads")
        )
        self.post = None
        self.shortcode = None

        # URL Entry
        self.url_frame = ctk.CTkFrame(self)
        self.url_frame.pack(fill="x", padx=20, pady=(20, 0))

        self.url_label = ctk.CTkLabel(self.url_frame, text="Instagram URL:")
        self.url_label.pack(side="left", padx=(0, 10))

        self.url_entry = ctk.CTkEntry(self.url_frame, width=400, placeholder_text="Paste Instagram post/reel URL here...")
        self.url_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))

        self.fetch_button = ctk.CTkButton(self.url_frame, text="Fetch", width=100, command=self.fetch_media_info)
        self.fetch_button.pack(side="right")

        # Info Frame
        self.info_frame = ctk.CTkFrame(self)
        self.info_frame.pack(fill="x", padx=20, pady=20)

        self.title_label = ctk.CTkLabel(self.info_frame, text="", wraplength=500)
        self.title_label.pack(pady=10)

        # Preview Frame
        self.preview_frame = ctk.CTkFrame(self)
        self.preview_frame.pack(fill="x", padx=20, pady=20)

        self.preview_label = ctk.CTkLabel(self.preview_frame, text="No preview available", image=None, compound="top")
        self.preview_label.pack(pady=10)

        # Download Button
        self.download_button = ctk.CTkButton(self.info_frame, text="Download",
                                             command=self.start_download, state="disabled")
        self.download_button.pack(pady=10)

        # Progress Bar
        self.progress_bar = ctk.CTkProgressBar(self.info_frame)
        self.progress_bar.set(0)
        self.progress_bar.pack(pady=10, fill="x")
        self.progress_bar.pack_forget()

        # Status Label
        self.status_label = ctk.CTkLabel(self.info_frame, text="")
        self.status_label.pack(pady=10)

    def extract_shortcode(self, url):
        # Extract shortcode from URL
        try:
            return url.split("/p/")[1].split("/")[0]
        except IndexError:
            try:
                return url.split("/reel/")[1].split("/")[0]
            except IndexError:
                raise ValueError("Invalid Instagram URL")

    def fetch_media_info(self):
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showerror("Error", "Please enter an Instagram URL")
            return

        self.fetch_button.configure(state="disabled")
        self.status_label.configure(text="Fetching media information...")

        def fetch():
            try:
                self.shortcode = self.extract_shortcode(url)
                self.post = instaloader.Post.from_shortcode(self.L.context, self.shortcode)

                # Update UI with post information
                caption = self.post.caption[:100] + "..." if self.post.caption and len(self.post.caption) > 100 else "No caption"
                self.title_label.configure(text=caption)

                # Fetch and display the thumbnail
                thumbnail_url = self.post.url
                image_data = urllib.request.urlopen(thumbnail_url).read()
                image = Image.open(io.BytesIO(image_data))
                image.thumbnail((300, 300))  # Resize the image for preview
                thumbnail = ImageTk.PhotoImage(image)

                self.preview_label.configure(image=thumbnail, text="")
                self.preview_label.image = thumbnail  # Keep a reference to avoid garbage collection

                self.download_button.configure(state="normal")
                self.status_label.configure(text="Ready to download")
            except Exception as e:
                messagebox.showerror("Error", str(e))
                self.status_label.configure(text="Error fetching media information")
            finally:
                self.fetch_button.configure(state="normal")

        threading.Thread(target=fetch, daemon=True).start()

    def start_download(self):
        if not self.post:
            return

        self.download_button.configure(state="disabled")
        self.progress_bar.pack(pady=10, fill="x")
        self.status_label.configure(text="Downloading...")

        def download():
            try:
                save_path = os.path.expanduser("~/Downloads/pulse")
                self.L.download_post(self.post, target=save_path)
                self.status_label.configure(text="Download completed!")
                messagebox.showinfo("Success", f"Media downloaded successfully to {save_path}")
            except Exception as e:
                messagebox.showerror("Error", str(e))
                self.status_label.configure(text="Download failed")
            finally:
                self.download_button.configure(state="normal")
                self.progress_bar.pack_forget()

        threading.Thread(target=download, daemon=True).start()