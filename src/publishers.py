"""InkWave Publishers — Blog, threads, newsletters."""
from datetime import datetime
from pathlib import Path
from typing import Any

class BasePublisher:
    def _slug(self, text, max_len=60): return text.lower().replace(" ", "-")[:max_len].rstrip("-")
    def _ensure_output_dir(self): Path("output").mkdir(exist_ok=True)

class BlogPublisher(BasePublisher):
    def write(self, edited: dict[str, Any], prompt: str) -> str:
        self._ensure_output_dir()
        slug = self._slug(prompt)
        filename = f"output/{slug}.md"
        date = datetime.now().strftime("%Y-%m-%d")
        Path(filename).write_text(f'---\ntitle: "{edited.get("title", prompt)}"\ndate: {date}\ndraft: false\nreadability: {edited.get("scores", {}).get("readability", 0)}\nseo_score: {edited.get("scores", {}).get("seo", 0)}\n---\n\n{edited.get("content", "")}\n')
        return filename

class ThreadPublisher(BasePublisher):
    def write(self, edited: dict[str, Any], prompt: str) -> str:
        self._ensure_output_dir()
        slug = self._slug(prompt)
        filename = f"output/{slug}-thread.txt"
        date = datetime.now().strftime("%Y-%m-%d")
        body = edited.get("content", prompt)
        chunks = [body[i:i+270] for i in range(0, min(len(body), 2700), 270)]
        Path(filename).write_text(f"# Thread: {prompt}\n# Date: {date}\n\n" + "\n---\n".join(chunks) + "\n")
        return filename

class NewsletterPublisher(BasePublisher):

def write(self, edited: dict[str, Any], prompt: str) -> str:
        self._ensure_output_dir()
        slug = self._slug(prompt)
        filename = f"output/{slug}-newsletter.html"
        date = datetime.now().strftime("%Y-%m-%d")
        Path(filename).write_text(f'<!DOCTYPE html>\n<html lang="en">\n<head><meta charset="utf-8"><title>{prompt}</title></head>\n<body style="max-width:600px;margin:0 auto;font-family:sans-serif">\n<h2>{edited.get("title", prompt)}</h2>\n<small>{date}</small>\n<div>{edited.get("content", "")}</div>\n</body>\n</html>')
        return filename
