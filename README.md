# Framecheck

A dependency-free Python tool for checking numbered image sequences before
using them in a scroll animation or publishing them to the web.

## Real-world example: MR.BOX TEA scroll demo

[**Watch the MR.BOX TEA scroll demo →**](https://mrbox-tea-astro.vercel.app/)

The microsite uses an image sequence to animate a product as you scroll.
Here is Framecheck's report from a local copy of one of the demo's sequences:

```console
$ python3 framecheck.py assets/frames
ezgif-frame-: 150 files, 2.76 MiB total
  Largest: ezgif-frame-003.jpg (52.6 KiB)
```

All 150 frame numbers in that sequence were consecutive. In a separate
four-frame test, removing frame 3 produced:

```text
'frame_': missing frames 3.
```

## Usage

Requires Python 3.9 or newer. Run from the repository directory:

```sh
python3 framecheck.py /path/to/frames
```

For a sequence such as `frame_0001.webp`, `frame_0002.webp` and
`frame_0004.webp`, Framecheck reports that frame 3 is missing. It also
reports duplicates, inconsistent padding, mixed extensions, empty files,
total disk size and the largest frame.

Files are grouped by the exact prefix before the final digits. The tool scans
one directory level and recognizes AVIF, GIF, JPEG, PNG and WebP by extension.
It checks gaps between the lowest and highest frame numbers found. It does
not decode images, check dimensions or infer missing frames at the endpoints.
It never changes your files.

Exit codes are 0 for a clean report, 1 for sequence issues and 2 for invalid
arguments or filesystem errors.

## Contributing

Bug reports and pull requests are welcome. For a filename issue, include a
minimal list of example names and the report you expected. Please omit private
or client-owned media.

## License

MIT. See [LICENSE](LICENSE).
