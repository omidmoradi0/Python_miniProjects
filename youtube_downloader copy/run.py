import os
import re
from pytubefix import YouTube
from tqdm import tqdm

class YoutubeDownloader:
    def __init__(self, resolution="720p"):
        self.res = resolution
        self.output_dir = "videos"
        os.makedirs(self.output_dir, exist_ok=True)
        self._pbar = None
        self._last_update = 0  # To control update frequency (in bytes)

    def download(self, url):
        yt = YouTube(url, on_progress_callback=self.download_bar)

        print(f"\n🎬 Downloading: {yt.title}")

        # ✅ Select progressive stream (video+audio)
        stream = yt.streams.filter(res=self.res, progressive=True, file_extension="mp4").first()
        if not stream:
            print(f"⚠️ {self.res} not found — using highest available progressive stream.")
            stream = yt.streams.filter(progressive=True, file_extension="mp4").order_by("resolution").desc().first()

        # ✅ Sanitize title
        safe_title = re.sub(r'[\\/*?:"<>|]', "", yt.title).strip()
        if len(safe_title) > 80:
            safe_title = safe_title[:80]

        filename = f"{safe_title}_{stream.resolution}.mp4"
        output_path = os.path.join(self.output_dir, filename)

        # ✅ Setup tqdm progress bar
        self._pbar = tqdm(total=stream.filesize, unit="B", unit_scale=True, desc="Downloading", dynamic_ncols=True)
        self._last_update = 0

        # ✅ Start download
        stream.download(filename=output_path)

        # ✅ Finish bar cleanly
        self._pbar.n = self._pbar.total
        self._pbar.refresh()
        self._pbar.close()

        print(f"\n✅ Download completed: {output_path}")

    def download_bar(self, stream, chunk, bytes_remaining):
        """Smooth progress bar updates every ~1 MB."""
        if not self._pbar:
            return

        total_size = stream.filesize
        bytes_downloaded = total_size - bytes_remaining
        diff = bytes_downloaded - self._last_update

        # Update every 1 MB (1_000_000 bytes)
        if diff >= 1_000_000 or bytes_remaining == 0:
            self._pbar.update(diff)
            self._last_update = bytes_downloaded


if __name__ == "__main__":
    yd = YoutubeDownloader(resolution="720p")
    yd.download("https://www.youtube.com/watch?v=KArxEMKREwI")
