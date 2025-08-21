# Pulse Downloader 🎵📹

A modern, cross-platform media downloader application built with Python and CustomTkinter. Pulse Downloader provides a unified interface for downloading content from YouTube, TikTok, Instagram, and Spotify with an elegant dark theme and intuitive user experience.

## 🌟 Features

### Core Features
- **Multi-Platform Support**: Download from YouTube, TikTok, Instagram, and Spotify
- **Modern UI**: Clean, dark-themed interface built with CustomTkinter
- **Real-time Progress**: Visual progress bars and status updates
- **Preview System**: Thumbnail previews and content information
- **Clipboard Monitoring**: Automatic URL detection from clipboard
- **Threaded Downloads**: Non-blocking downloads with proper threading
- **Smart Quality Selection**: Automatic quality detection and selection
- **Cross-Platform**: Works on Windows, macOS, and Linux

### Platform-Specific Features

#### YouTube Downloader
- **Video Quality Selection**: Choose from available resolutions (720p, 1080p, 4K, etc.)
- **File Size Display**: Shows exact file size before download
- **Progressive Downloads**: Supports both progressive and adaptive streams
- **Metadata Preservation**: Keeps original video metadata

#### TikTok Downloader
- **HD Video Downloads**: Downloads highest quality available
- **Audio Extraction**: Option to download audio-only versions
- **Watermark Handling**: Clean downloads without watermarks
- **User Profile Downloads**: Support for user video collections

#### Instagram Downloader
- **Post & Reel Support**: Download both posts and reels
- **Multi-Media Support**: Handles images, videos, and carousels
- **High-Resolution**: Downloads original quality media
- **Caption Preservation**: Saves post captions and metadata

#### Spotify Downloader
- **Track Downloads**: Download individual Spotify tracks
- **Audio Quality**: High-quality 320kbps MP3 downloads
- **Metadata Tagging**: Proper ID3 tags with artist, album, track info
- **Playlist Support**: (Coming soon) Full playlist downloads

## 🚀 Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Quick Setup
1. Clone the repository:
```bash
git clone https://github.com/yourusername/PulseDownloader.git
cd PulseDownloader
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up Spotify API credentials (optional):
```bash
# Windows
set SPOTIPY_CLIENT_ID=your_client_id
set SPOTIPY_CLIENT_SECRET=your_client_secret

# macOS/Linux
export SPOTIPY_CLIENT_ID=your_client_id
export SPOTIPY_CLIENT_SECRET=your_client_secret
```

4. Run the application:
```bash
python main.py
```

## 📦 Dependencies

### Core Dependencies
- **customtkinter==5.2.0**: Modern tkinter wrapper for beautiful UI
- **Pillow==10.0.0**: Image processing for thumbnails and icons
- **pyperclip**: Clipboard monitoring for URL detection

### Platform-Specific Dependencies
- **pytube==15.0.0**: YouTube video downloading
- **yt-dlp==2023.7.6**: Universal media downloader (TikTok, general sites)
- **instaloader==4.10.0**: Instagram media downloading
- **spotipy==2.23.0**: Spotify Web API integration
- **requests==2.31.0**: HTTP requests for API calls

## 🎯 Usage Guide

### Basic Usage
1. **Launch**: Run `python main.py` to start the application
2. **Select Platform**: Click on the desired platform tab (YouTube, TikTok, Instagram, or Spotify)
3. **Paste URL**: Copy and paste the media URL into the input field
4. **Fetch Info**: Click "Fetch" to retrieve media information
5. **Download**: Select quality (if applicable) and click "Download"

### Advanced Features

#### URL Detection
The application automatically monitors your clipboard for supported URLs. When you copy a supported link, it will be automatically detected and ready for download.

#### Quality Selection
- **YouTube**: Choose from available resolutions and file sizes
- **Spotify**: Automatic highest quality (320kbps MP3)
- **TikTok/Instagram**: Automatic best quality selection

#### Download Location
All downloads are saved to:
- **Windows**: `C:\Users\[Username]\Downloads\`
- **macOS**: `~/Downloads/`
- **Linux**: `~/Downloads/`

## 🛠️ Development

### Project Structure
```
PulseDownloader/
├── main.py                 # Main application entry point
├── youtube_downloader.py   # YouTube-specific functionality
├── tiktok_downloader.py    # TikTok-specific functionality
├── instagram_downloader.py # Instagram-specific functionality
├── spotify_downloader.py   # Spotify-specific functionality
├── requirements.txt        # Python dependencies
├── icons/                 # Platform icons (optional)
│   ├── youtube.png
│   ├── tiktok.png
│   ├── instagram.png
│   └── spotify.png
└── README.md             # This file
```

### Architecture Overview
- **Main Application**: `main.py` handles UI, navigation, and clipboard monitoring
- **Platform Modules**: Each platform has its own dedicated module
- **Threading**: All downloads run in separate threads to prevent UI freezing
- **Error Handling**: Comprehensive error handling with user-friendly messages

### Adding New Platforms
To add support for a new platform:

1. Create a new frame class following the existing pattern
2. Implement the required methods:
   - `fetch_media_info()`: Retrieve media information
   - `start_download()`: Handle the download process
3. Add platform detection in `main.py`
4. Update the UI navigation

## 🔧 Configuration

### Environment Variables
```bash
# Spotify API (required for Spotify downloads)
SPOTIPY_CLIENT_ID=your_spotify_client_id
SPOTIPY_CLIENT_SECRET=your_spotify_client_secret

# Optional: Custom download directory
PULSE_DOWNLOAD_DIR=/custom/download/path
```

### Custom Icons
Place platform-specific icons in the `icons/` directory:
- Format: PNG with transparent background
- Size: 24x24 pixels recommended
- Naming: `[platform].png` (e.g., `youtube.png`)

## 🐛 Troubleshooting

### Common Issues

#### "No module named" errors
```bash
pip install -r requirements.txt
```

#### Spotify authentication errors
- Ensure SPOTIPY_CLIENT_ID and SPOTIPY_CLIENT_SECRET are set
- Check Spotify Developer Dashboard for valid credentials

#### Download failures
- Check internet connection
- Verify the URL is publicly accessible
- Try again later (rate limiting)

#### UI scaling issues
```python
# In main.py, adjust scaling:
ctk.set_widget_scaling(1.0)  # Adjust as needed
```

### Error Messages
- **"Invalid URL"**: Check the URL format for the specific platform
- **"Video unavailable"**: Content may be private or deleted
- **"Network error"**: Check internet connection and firewall settings

## 🤝 Contributing

### Development Setup
1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes
4. Test thoroughly: `python main.py`
5. Submit a pull request

### Code Style
- Follow PEP 8 Python style guidelines
- Use meaningful variable names
- Add comments for complex logic
- Test on multiple platforms

### Reporting Issues
When reporting bugs, please include:
- Operating system and version
- Python version
- Complete error message
- Steps to reproduce the issue

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- **CustomTkinter** for the beautiful UI framework
- **pytube** for YouTube downloading capabilities
- **yt-dlp** for universal media downloading
- **instaloader** for Instagram integration
- **spotipy** for Spotify Web API access
- All the open-source contributors who made this possible

## 📞 Support

For support, please:
1. Check the troubleshooting section above
2. Search existing issues on GitHub
3. Create a new issue with detailed information
4. Join our Discord community (link in repository)

---

**Made with ❤️ by yoni**
