import tkinter as tk
from tkinter import filedialog
import yt_dlp
import os

def list_formats(url):
    with yt_dlp.YoutubeDL({'listformats': True}) as ydl:
        ydl.extract_info(url, download=False)


def download_video(url, fmt, location):
    options = {
        'format': fmt,
        'outtmpl': os.path.join(location, '%(title)s.%(ext)s'), 
    }
    with yt_dlp.YoutubeDL(options) as ydl:
        ydl.download([url])



def open_file_dialog():    
    folder = filedialog.askdirectory()
    if folder:
        print(f"Selected folder: {folder}")
    return folder
    
if __name__ == "__main__":
    url = input("PLease enter the YouTube video URL: ")
    list_formats(url) # List available formats
    format_code = input("Choose a format code (e.g. 137+140): ") # Request format code
    save_dir = open_file_dialog()
    try:
        download_video(url, format_code, save_dir)
        print("Download complete!")
    except Exception as e:
        print(f"An error occurred: {e}")