# How to check MP4 clips, MP3 audio and JPEG thumbnails with Python

A video export can finish successfully and still leave a producer waiting for audio. A silent source may yield a clip and a thumbnail with no MP3. Checking the output manifest before sending links catches that gap.

This example checks the three expected file types, rejects zero-byte results and shows what happens when the source has no audio.

## Run the offline example

You'll need Python 3.9 or newer. [Download the example ZIP](https://github.com/CedarFinchLabs/video-to-mp3-clip-thumbnail/archive/refs/heads/main.zip), extract it and open a terminal in the folder containing [example.py](https://github.com/CedarFinchLabs/video-to-mp3-clip-thumbnail/blob/main/example.py).

```sh
python3 example.py
```

This reads the fictional data in `sample.json` and writes `report.csv`. No API key, account or package installation is needed. Each run replaces that CSV.

## Validate the delivery manifest

Run this against the sample metadata. Then simulate a missing audio file by filtering the list. The code never opens a media URL.

Save this as `check.py` next to `example.py` and run `python3 check.py`.

```python
from example import load

expected = {"video/mp4", "audio/mpeg", "image/jpeg"}
def missing(files):
    return expected - {f["mime"] for f in files if f["bytes"] > 0}

files = load(False)
print("Total KiB", sum(f["bytes"] for f in files) // 1024)
silent = [f for f in files if f["mime"] != "audio/mpeg"]
print("Missing", sorted(missing(silent)))
assert not missing(files)
assert missing(silent) == {"audio/mpeg"}
```

### Expected output

```text
Total KiB 992
Missing ['audio/mpeg']
```

## Separate completeness from quality

The check tells you whether a nonempty entry exists for each format. It cannot tell you whether the clip starts at the right moment or whether the audio is intelligible. Open the MP4, listen to the first few seconds and check the JPEG for a fade or blank frame.

If you intentionally process silent footage, request only MP4 and JPEG and remove `audio/mpeg` from the expected set. That makes the check match the deliverables.

## Try a live MediaBatch export

Provide a direct public video URL that you have permission to process. Set `start` and `seconds` for your excerpt. The repository requests a portrait layout. Use `original` for the landscape example shown below. The preview comes from a real three-second export, so the file sizes differ from the mock data. Save the files before their links expire.

![Three-second landscape clip with MP4, stereo audio and a JPEG first frame](preview.png)

[Cedar Finch](https://github.com/CedarFinchLabs/video-to-mp3-clip-thumbnail) maintains [MediaBatch on Apify](https://apify.com/obliging_marshland/media-batch). The offline exercises are free. The optional live request uses your own Apify credits. Check [current pricing](https://apify.com/obliging_marshland/media-batch/pricing) before running it.

Set `APIFY_TOKEN` in your environment using a secret manager, then run `python3 example.py --live`. Keep your token out of source files. The [n8n workflow](https://github.com/CedarFinchLabs/video-to-mp3-clip-thumbnail/blob/main/workflow.json) offers another route with its own inputs and credential. The offline checks above use the fixture even after a live export.

*Written with AI assistance. The offline Python examples were tested against the linked sample data.*
