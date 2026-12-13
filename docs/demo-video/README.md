# Cheap-Drive in 72 seconds

[Watch the film](https://kotviccodes.github.io/Cheap-Drive/video/) ·
[Download the MP4](https://kotviccodes.github.io/Cheap-Drive/video/cheap-drive-demo.mp4) ·
[Preview offline](../readme/film-preview.gif) · [Captions](captions.vtt)

[![Cheap-Drive, a map of the Finnish delivery network](assets/poster.png)](https://kotviccodes.github.io/Cheap-Drive/video/)

The film follows a dealer request from the first quote to the delivery
deadline. The renderer draws the routes and synthesizes the instrumental
soundtrack. There’s no narration.

| Time | Scene | Evidence |
| --- | --- | --- |
| 0:00 | Finland’s road network and five generations of dispatchers | [Strategy history](../../PROTOTYPES.md) |
| 0:13 | How Beta sets prices and times driver raises | [Beta results](../research/beta-results.md) |
| 0:20 | Looking up the note behind a missed pickup | [Week report](../screenshots/README.md) |
| 0:26 | Gamma misses the cutoff, then qualifies on eight new weeks | [Paired weeks](data/paired-weeks.csv) |
| 0:40 | Delta takes on more work | [Capacity experiments](../research/delta-results.md) |
| 0:53 | Epsilon slows down when deliveries slip | [Prime at 44% and 43%](../research/epsilon-prime.md) |
| 1:00 | All 2,627 practice runs and the link to the report | [Chart notes](../../presentations/README.md) |

The full chart uses [run-data.json](data/run-data.json). The smaller
[graph data](data/graph-data.json) and [comparison data](data/chart-data.json)
come from an earlier study of 1,155 practice runs through Gamma. The renderer
still uses those files for the early experiments. The counts overlap.

## Render locally

Use Python 3.12 or newer from the repository root. Installation downloads
the [pinned dependencies](requirements.txt). Rendering then works offline.

```sh
python3 -m venv runs/demo-video/.venv
runs/demo-video/.venv/bin/python -m pip install -r docs/demo-video/requirements.txt
runs/demo-video/.venv/bin/python docs/demo-video/render.py --draft
```

The draft is a 540p, 15 fps preview. Omit `--draft` for the 1080p, 30 fps
film at `runs/demo-video/cheap-drive-demo.mp4`. The renderer also writes
the soundtrack and both caption formats. Use `--output` to change the
output directory.

**`--stills` replaces the tracked [poster](assets/poster.png) and
[contact sheet](assets/contact-sheet.jpg)** as well as the review frames
in the output directory. Use it only when refreshing those assets.

Space Grotesk and IBM Plex Mono are bundled under their respective
[Space Grotesk](assets/SpaceGrotesk-OFL.txt) and
[IBM Plex Mono](assets/IBMPlexMono-OFL.txt) font licenses.
