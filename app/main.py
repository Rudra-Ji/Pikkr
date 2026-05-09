from youtube import extract_video_id, open_youtube_video


def main():
    url = input("Paste YouTube URL: ")

    video_id = extract_video_id(url)

    if not video_id:
        print("Invalid YouTube URL")
        return

    print(f"Video ID: {video_id}")

    open_youtube_video(url)


if __name__ == "__main__":
    main()
