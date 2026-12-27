"""A trail of fluff that ends at an alibi with whiskers.

Seen from directly overhead, this living room becomes a map of a crime
nobody will confess to. At the top of the frame the mustard sofa has
clearly lost an argument: claw scores rake its seat cushion, white
stuffing erupts in soft clouds, and sunk into the middle is a deep
dent in the exact silhouette of a sleeping cat, pointed ears included.
Whatever happened here, it happened at leisure and it happened
repeatedly.

The evidence refuses to stay on the sofa. Grey fur, escaped cotton,
and a dotted arc of paw prints curve across the teal rug like a route
drawn on a chart, passing a tipped mug and an upside-down remote, and
the route terminates at the one suspect: a small grey cat seated at
the rug's edge with its tail curled neatly around its paws, staring
straight up at the viewer with huge, empty, utterly innocent eyes.
Its posture says it has just arrived. The trail says it never left.

That contradiction, readable in a single top-down glance even at
thumbnail size, is the entire joke, so this program does the simplest
honest thing: it copies sofa.png, the finished picture stored beside
this file, to entry.png in the output directory.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "sofa.png"
    if not source.is_file():
        raise FileNotFoundError(f"bundled picture missing: {source}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    # Sanity: the copied picture must be a non-empty PNG within the gate.
    data = destination.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "output is not a PNG"
    assert 0 < len(data) <= 1_048_576, "output exceeds the 1 MiB gate"


if __name__ == "__main__":
    main()
