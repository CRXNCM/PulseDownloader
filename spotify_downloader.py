import customtkinter as ctk
from tkinter import messagebox
import threading
import os
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import yt_dlp

class SpotifyFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        # URL Entry
        self.url_frame = ctk.CTkFrame(self)
        self.url_frame.pack(fill="x", padx=20, pady=(20, 0))

        self.url_label = ctk.CTkLabel(self.url_frame, text="Spotify URL:")
        self.url_label.pack(side="left", padx=(0, 10))

        self.url_entry = ctk.CTkEntry(self.url_frame, width=400, placeholder_text="Paste Spotify track/playlist URL here...")
        self.url_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))

        self.fetch_button = ctk.CTkButton(self.url_frame, text="Fetch", width=100, command=self.fetch_track_info)
        self.fetch_button.pack(side="right")

        # Info Frame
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

        # Initialize Spotify client
        try:
            self.sp = spotipy.Spotify(client_credentials_manager=SpotifyClientCredentials())
        except Exception as e:
            messagebox.showerror("Error", "Please set SPOTIPY_CLIENT_ID and SPOTIPY_CLIENT_SECRET environment variables")

        self.track_info = None
        self.ydl_opts = {
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '320',
            }],
            'outtmpl': os.path.expanduser('~/Downloads/%(title)s.%(ext)s')
        }

    def extract_spotify_id(self, url):
        if 'track' in url:
            return url.split('track/')[1].split('?')[0]
        elif 'playlist' in url:
            return url.split('playlist/')[1].split('?')[0]
        raise ValueError("Invalid Spotify URL")

    def fetch_track_info(self):
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showerror("Error", "Please enter a Spotify URL")
            return

        self.fetch_button.configure(state="disabled")
        self.status_label.configure(text="Fetching track information...")

        def fetch():
            try:
                track_id = self.extract_spotify_id(url)
                if 'track' in url:
                    self.track_info = self.sp.track(track_id)
                    track_name = self.track_info['name']
                    artist_name = self.track_info['artists'][0]['name']
                    self.title_label.configure(text=f"{track_name} - {artist_name}")
                    self.download_button.configure(state="normal")
                else:
                    messagebox.showinfo("Info", "Playlist downloading coming soon!")
                    return

                self.status_label.configure(text="Ready to download")
            except Exception as e:
                messagebox.showerror("Error", str(e))
                self.status_label.configure(text="Error fetching track information")
            finally:
                self.fetch_button.configure(state="normal")

        threading.Thread(target=fetch, daemon=True).start()

    def start_download(self):
        if not self.track_info:
            return

        self.download_button.configure(state="disabled")
        self.progress_bar.pack(padx=10, pady=10)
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
                track_name = self.track_info['name']
                artist_name = self.track_info['artists'][0]['name']
                search_query = f"ytsearch:{track_name} {artist_name} audio"

                ydl_opts = dict(self.ydl_opts)
                ydl_opts['progress_hooks'] = [download_progress_hook]

                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    ydl.download([search_query])

                self.status_label.configure(text="Download completed!")
                messagebox.showinfo("Success", "Track downloaded successfully to Downloads folder")
            except Exception as e:
                messagebox.showerror("Error", str(e))
                self.status_label.configure(text="Download failed")
            finally:
                self.download_button.configure(state="normal")
                self.progress_bar.grid_remove()

        threading.Thread(target=download, daemon=True).start()