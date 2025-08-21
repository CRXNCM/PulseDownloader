import customtkinter as ctk
import tkinter as tk
from PIL import Image, ImageTk
import os
import re
import pyperclip
import io
import urllib.request
from youtube_downloader import YouTubeFrame
from tiktok_downloader import TikTokFrame
from instagram_downloader import InstagramFrame
from spotify_downloader import SpotifyFrame

os.environ["SPOTIPY_CLIENT_ID"] = "15e5963be7b2496cb7c77f76ffe2d969"
os.environ["SPOTIPY_CLIENT_SECRET"] = "2242c74b45de48ab8cb5888d66aadd43"

class PulseDownloader(ctk.CTk):
    def __init__(self): 
        super().__init__()

        # Configure window
        self.title("Pulse Downloader")
        self.geometry("1000x600")
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Load icons if available
        self.icons = {}
        icon_path = os.path.join(os.path.dirname(os.path.realpath(__file__)), "icons")
        try:
            if os.path.exists(icon_path):
                for platform in ["youtube", "tiktok", "instagram", "spotify"]:
                    icon_file = os.path.join(icon_path, f"{platform}.png")
                    if os.path.exists(icon_file):
                        self.icons[platform] = ctk.CTkImage(
                            light_image=Image.open(icon_file),
                            dark_image=Image.open(icon_file),
                            size=(24, 24)
                        )
        except Exception as e:
            print(f"Error loading icons: {e}")

        # Configure grid layout
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        # Create navigation frame
        self.navigation_frame = ctk.CTkFrame(self, corner_radius=0, fg_color=("#e0e0e0", "#2b2b2b"))
        self.navigation_frame.grid(row=0, column=0, sticky="nsew")
        self.navigation_frame.grid_rowconfigure(5, weight=1)

        # App logo/title
        self.logo_label = ctk.CTkLabel(
            self.navigation_frame, 
            text="Pulse Downloader",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color=("#1a73e8", "#4da6ff")
        )
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 20))

        # Create navigation buttons with icons if available
        self.nav_buttons = {}
        platforms = [
            ("youtube", "YouTube", 1),
            ("tiktok", "TikTok", 2),
            ("instagram", "Instagram", 3),
            ("spotify", "Spotify", 4)
        ]
        
        for platform_id, platform_name, row in platforms:
            image = self.icons.get(platform_id, None)
            self.nav_buttons[platform_id] = ctk.CTkButton(
                self.navigation_frame, 
                corner_radius=10, 
                height=40,
                text=platform_name, 
                fg_color="transparent", 
                text_color=("gray10", "gray90"),
                hover_color=("#d0d0d0", "#3b3b3b"),
                image=image,
                anchor="w",
                compound="left"
            )
            self.nav_buttons[platform_id].grid(row=row, column=0, sticky="ew", padx=10, pady=5)

        # Create main frame
        self.main_frame = ctk.CTkFrame(self, corner_radius=0, fg_color=("gray95", "gray10"))
        self.main_frame.grid(row=0, column=1, sticky="nsew")
        self.main_frame.grid_rowconfigure(0, weight=1)
        self.main_frame.grid_columnconfigure(0, weight=1)
        
        # Create preview frame for thumbnails
        self.preview_frame = ctk.CTkFrame(self.main_frame, corner_radius=10, fg_color=("gray90", "gray15"))
        self.preview_frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        self.preview_frame.grid_rowconfigure(1, weight=1)
        self.preview_frame.grid_columnconfigure(0, weight=1)
        
        # Preview title
        self.preview_title = ctk.CTkLabel(
            self.preview_frame,
            text="Content Preview",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color=("#1a73e8", "#4da6ff")
        )
        self.preview_title.grid(row=0, column=0, padx=10, pady=10, sticky="nw")
        
        # Thumbnail display
        self.thumbnail_frame = ctk.CTkFrame(self.preview_frame, corner_radius=5, fg_color=("gray85", "gray20"))
        self.thumbnail_frame.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="nsew")
        self.thumbnail_frame.grid_rowconfigure(0, weight=1)
        self.thumbnail_frame.grid_columnconfigure(0, weight=1)
        
        # Thumbnail label
        self.thumbnail_label = ctk.CTkLabel(
            self.thumbnail_frame,
            text="No content selected",
            image=None,
            compound="top",
            font=ctk.CTkFont(size=14)
        )
        self.thumbnail_label.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        
        # Content info
        self.content_info = ctk.CTkLabel(
            self.preview_frame,
            text="",
            font=ctk.CTkFont(size=12),
            justify="left",
            wraplength=300
        )
        self.content_info.grid(row=2, column=0, padx=10, pady=(0, 10), sticky="nsew")

        # Create content frames for each platform
        self.youtube_frame = YouTubeFrame(self.main_frame, fg_color="transparent")
        self.tiktok_frame = TikTokFrame(self.main_frame, fg_color="transparent")
        self.instagram_frame = InstagramFrame(self.main_frame, fg_color="transparent")
        self.spotify_frame = SpotifyFrame(self.main_frame, fg_color="transparent")
        
        # Configure platform frames to use the preview functionality
        for frame_name in ["youtube_frame", "tiktok_frame", "instagram_frame", "spotify_frame"]:
            frame = getattr(self, frame_name)
            if hasattr(frame, "set_preview_callback"):
                frame.set_preview_callback(self.update_preview)

        # Configure platform buttons
        self.nav_buttons["youtube"].configure(command=lambda: self.show_frame(self.youtube_frame, "youtube"))
        self.nav_buttons["tiktok"].configure(command=lambda: self.show_frame(self.tiktok_frame, "tiktok"))
        self.nav_buttons["instagram"].configure(command=lambda: self.show_frame(self.instagram_frame, "instagram"))
        self.nav_buttons["spotify"].configure(command=lambda: self.show_frame(self.spotify_frame, "spotify"))

        # Show default frame
        self.current_frame = "youtube"
        self.show_frame(self.youtube_frame, "youtube")
        
        # Set up clipboard monitoring for URL detection
        self.clipboard_check()
        
        # Store the current thumbnail image to prevent garbage collection
        self.current_thumbnail = None

    def show_frame(self, frame, button_id=None):
        # Hide all frames
        frames = {
            "youtube": self.youtube_frame,
            "tiktok": self.tiktok_frame,
            "instagram": self.instagram_frame,
            "spotify": self.spotify_frame
        }
        for f in frames.values():
            f.grid_forget()  # Use grid_forget to hide frames

        # Show the selected frame
        frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

        # Reset all button colors
        for btn_id, button in self.nav_buttons.items():
            button.configure(fg_color="transparent")

        # Highlight selected button
        if button_id:
            self.nav_buttons[button_id].configure(fg_color=("#c0c0ff", "#3a3a5a"))
            self.current_frame = button_id

    def animate_frame_change(self, frame):
        """Apply a subtle fade-in animation to the frame"""
        frame.configure(fg_color="transparent")
        
        def change_alpha(alpha):
            if alpha <= 1.0:
                # Create a subtle color change effect
                if ctk.get_appearance_mode() == "Dark":
                    frame.configure(fg_color=f"gray{int(10 + alpha * 5)}")
                else:
                    frame.configure(fg_color=f"gray{int(95 - alpha * 5)}")
                self.after(10, lambda: change_alpha(alpha + 0.1))
            else:
                frame.configure(fg_color="transparent")
                
        change_alpha(0.0)
    
    def update_preview(self, title, thumbnail_url=None, info_text=""):
        self.preview_title.configure(text=f"Preview: {title}")
        self.content_info.configure(text=info_text)
        if thumbnail_url:
            # Fetch and display the thumbnail
            image_data = urllib.request.urlopen(thumbnail_url).read()
            image = Image.open(io.BytesIO(image_data))
            thumbnail = ImageTk.PhotoImage(image)
            self.thumbnail_label.configure(image=thumbnail, text="")
            self.thumbnail_label.image = thumbnail  # Keep a reference to avoid garbage collection
        else:
            self.thumbnail_label.configure(image=None, text="No thumbnail available")
    
    def clipboard_check(self):
        try:
            clipboard_content = pyperclip.paste()
            platform = self.detect_platform_from_url(clipboard_content)
            if platform:
                # Example: Update preview with dummy data
                self.update_preview(
                    title="Sample Title",
                    thumbnail_url="https://example.com/sample_thumbnail.jpg",
                    info_text="Sample description for the content."
                )
        except Exception as e:
            print(f"Clipboard error: {e}")
        self.after(1000, self.clipboard_check)
    
    def detect_platform_from_url(self, url):
        url = url.lower()
        if re.search(r'(youtube\.com|youtu\.be)', url):
            return "youtube"
        elif re.search(r'tiktok\.com', url):
            return "tiktok"
        elif re.search(r'instagram\.com', url):
            return "instagram"
        elif re.search(r'spotify\.com', url):
            return "spotify"
        return None

if __name__ == "__main__":
    app = PulseDownloader()
    app.mainloop()