from youtube import extract_video_id


def main():
    url = input("Paste YouTube URL: ")

    video_id = extract_video_id(url)

    if video_id:
        print(f"Video ID: {video_id}")
    else:
        print("Invalid YouTube URL")


if __name__ == "__main__":
    main()
