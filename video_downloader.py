from pytubefix import YouTube
import tkinter as tk
from tkinter import filedialog

def download_video(url,savepath):
    try:
        yt=YouTube(url)
        streams=yt.streams.filter(progressive=True,file_extension="mp4")
        highest_resolution_stream=streams.get_highest_resolution()
        highest_resolution_stream.download(output_path=savepath)
        print("Video downloaded sucessfully")
    except Exception as e:
        print(e)
    
def open_file_dialog():
    folder=filedialog.askdirectory()
    if folder:
        print(f"Select Folder {folder}")
    return folder

if __name__=="__main__":
    root = tk.Tk()
    root.withdraw()

    video_url=input("Please Enter a YouTue video URL: ")

    root.lift()
    root.attributes("-topmost",True)
    save_dir=open_file_dialog()

    if save_dir:
        print("Video started to download.....")
        download_video(video_url,save_dir)
    else:
        print("There was a error in choosing the folder")
