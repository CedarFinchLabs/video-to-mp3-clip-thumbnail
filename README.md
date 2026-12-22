# Create a video clip, MP3 and thumbnail

Prepare a social media handoff from a single public video. Python creates a file manifest with sizes and download URLs. The n8n workflow makes a playable preview page.

[Open MediaBatch on Apify](https://apify.com/obliging_marshland/media-batch) · [n8n workflow](workflow.json) · [Example input](input.json)

**[Tutorial · How to check MP4 clips, MP3 audio and JPEG thumbnails with Python](TUTORIAL.md)**

## Try it offline

Download and extract this repository. Open a terminal in its folder and run the following command with Python 3.9 or newer. No packages, credentials or network connection are required.

```sh
python3 example.py
```

Open `report.csv` in your spreadsheet app. Each run replaces this file. The bundled sample is fictional and its links are placeholders.

| file | mime | KiB | url |
| --- | --- | --- | --- |
| clip.mp4 | video/mp4 | 900.0 | https://example.org/clip.mp4 |
| clip.mp3 | audio/mpeg | 64.0 | https://example.org/clip.mp3 |
| clip.jpg | image/jpeg | 28.0 | https://example.org/clip.jpg |

## Run with your data

1. Edit **url, start, seconds, formats, layout** in `input.json`. Use a direct public video up to 48 MB. A silent video cannot produce an MP3. Choose portrait for vertical output. Save files before temporary links expire.
2. Check [current pricing](https://apify.com/obliging_marshland/media-batch/pricing). Cedar Finch operates MediaBatch. Live requests use your own Apify credits. Only send data you have permission to process.
3. Set `APIFY_TOKEN` through your local environment or secret manager. Keep it out of files and command history. Run once with the following command.

```sh
python3 example.py --live
```

If the request times out, check your Apify runs before retrying. An empty result produces a CSV with column headers only.

## Use n8n instead

Import [workflow.json](workflow.json) from file. Edit **Set clip and layout** in n8n separately from the Python input. In the HTTP Request node select a Header Auth credential with name `Authorization` and value `Bearer YOUR_APIFY_TOKEN`. Replace the placeholder inside the credential only.

Run manually and download the HTML file and open it online from the final node. No schedule is enabled. No community nodes are required. Keep live outputs private.

MIT licensed integration examples · Cedar Finch
