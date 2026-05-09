from urllib.parse import urlparse, parse_qs


def extract_video_id(url: str) -> str | None:
    parsed = urlparse(url)

    # Standard YouTube video
    if "youtube.com" in parsed.netloc:
        if parsed.path == "/watch":
            query = parse_qs(parsed.query)
            return query.get("v", [None])[0]

        # YouTube Shorts
        if parsed.path.startswith("/shorts/"):
            parts = parsed.path.split("/")
            if len(parts) >= 3:
                return parts[2]

    # Shortened youtu.be links
    if "youtu.be" in parsed.netloc:
        return parsed.path.strip("/")

    return None
