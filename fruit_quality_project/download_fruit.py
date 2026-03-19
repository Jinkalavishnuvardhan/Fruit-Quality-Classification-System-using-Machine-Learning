from bing_image_downloader import downloader

fruits = [
    "apple fresh",
    "rotten apple",
    "banana fresh",
    "rotten banana",
    "orange fresh",
    "rotten orange"
]

for f in fruits:
    print(f"\n🔽 Downloading images for: {f}")
    downloader.download(
        f,
        limit=15,
        output_dir='dataset',
        adult_filter_off=True,
        force_replace=False,
        timeout=60
    )

print("\n✅ Download Completed!")
