import yt_dlp
import os
import logging

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def download_videos(queries, output_path='.'):
    """Downloads multiple YouTube videos as MP3 using yt-dlp.

    Args:
        queries: A list of URLs or search terms for the YouTube videos.
        output_path: The directory to save the videos in.
    """
    try:
        # Create the output directory if it doesn't exist
        if not os.path.exists(output_path):
            os.makedirs(output_path)

        ydl_opts = {
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
            'default_search': 'ytsearch',
            'quiet': True,
            'logger': logging.getLogger(__name__),
            'ffmpeg_location': 'D:/ffmpeg/bin',
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            logging.info(f"Attempting to download: {queries}")
            ydl.download(queries)
            logging.info("Download process completed!")

    except Exception as e:
        logging.error(f"An unexpected error occurred: {e}", exc_info=True)

if __name__ == "__main__":
    video_queries = input("Enter YouTube video URLs or search terms (separated by space): ")
    queries = video_queries.split()
    download_folder = "downloads"
    download_videos(queries, download_folder)
