#!/usr/bin/env python3
"""
YouTube 頻道影片下載工具
下載指定頻道最新 5 個影片為 MP4 格式
"""

import os
import sys
import subprocess
from pathlib import Path

# 下載目錄
DOWNLOAD_DIR = Path.home() / "LAB" / "Cursor" / "cursor_test1" / "Download"


def check_and_install_ytdlp():
    """檢查並安裝 yt-dlp"""
    try:
        import yt_dlp  # type: ignore
        return yt_dlp
    except ImportError:
        print("正在安裝 yt-dlp...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "yt-dlp"])
        import yt_dlp  # type: ignore
        return yt_dlp


def normalize_channel_url(url: str) -> str:
    """確保頻道 URL 使用 /videos tab，處理常見誤寫 /video"""
    url = url.rstrip("/")
    if url.endswith("/video"):
        url = url[:-6] + "/videos"
    if "/videos" not in url and ("/@" in url or "/channel/" in url):
        url = url + "/videos"
    return url


def download_channel_videos(channel_url: str, max_videos: int = 5) -> None:
    """下載頻道最新的影片"""
    yt_dlp = check_and_install_ytdlp()

    # 確保下載目錄存在
    DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)

    # 下載選項
    ydl_opts = {
        "format": "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best",
        "outtmpl": str(DOWNLOAD_DIR / "%(title)s.%(ext)s"),
        "noplaylist": True,
        "playlistend": max_videos,
        "quiet": False,
        "no_warnings": False,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"正在下載頻道: {channel_url}")
            print(f"下載目錄: {DOWNLOAD_DIR}")
            print(f"將下載最新的 {max_videos} 個影片...\n")
            ydl.download([channel_url])
            print(f"\n下載完成！影片已儲存至: {DOWNLOAD_DIR}")
    except Exception as e:  # pragma: no cover - 避免覆蓋簡單工具腳本
        print(f"下載時發生錯誤: {e}")
        sys.exit(1)


def main():
    if len(sys.argv) < 2:
        print("使用方法: python download_youtube.py <YouTube頻道URL>")
        print("範例: python download_youtube.py https://www.youtube.com/@channelname/videos")
        print("或: python download_youtube.py https://www.youtube.com/channel/CHANNEL_ID/videos")
        sys.exit(1)

    channel_url = normalize_channel_url(sys.argv[1])
    download_channel_videos(channel_url, max_videos=5)


if __name__ == "__main__":
    main()

