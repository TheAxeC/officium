"""Draw the diagrams of this repository's documentation as SVG files.

Writes each diagram at its path under docs/user/diagrams/:

- architecture.svg: the three builds of Officium over the shared view, reader and data code.
- document-loading.svg: the path of a library document from its YAML files to the reader.
- desktop-library-choice.svg: the order in which the desktop application picks its library.

Every box, arrow and label is written in this file; the script reads no other input. The
drawing engine is utils/figures.py beside this file, imported with sys.dont_write_bytecode set
so that no __pycache__ folder is written.

Run, from the repository root: python3 utils/diagrams.py
The script finds the repository root from its own location, so it runs from any directory.

Errors, each printed to stderr as "error: <message>":

- the drawing engine not found, or a name this script imports missing from it: the message
  names the engine's path and the ImportError;
- a diagram the engine refuses, each FigureError its head comment lists: the engine's message.

Exit status: 0 every file written and verified, 1 an error above.
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / "docs" / "user" / "diagrams"

sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
try:
    from figures import (
        Edge,
        FigureError,
        Kind,
        Legend,
        Node,
        Panel,
        Style,
        compose,
        describe,
        graph,
        with_kinds,
        write_figures,
    )
except ImportError as error:
    print(
        f"error: the drawing engine utils/figures.py cannot be imported: {error}",
        file=sys.stderr,
    )
    sys.exit(1)

PART = Style("#ffffff", "#64748b", "", "#0f172a", 1.5, False)
HOST = Style("#eceff3", "#64748b", "", "#0f172a", 1.5, False)
OUTSIDE = Style("#ffffff", "#64748b", "6 4", "#0f172a", 1.5, False)
ASK = Style("#ffffff", "#64748b", "", "#0f172a", 1.5, True)
KINDS = with_kinds(
    {
        "part": Kind(PART, "shared code of Officium"),
        "host": Kind(HOST, "code of one build"),
        "outside": Kind(OUTSIDE, "outside Officium"),
        "ask": Kind(ASK, "a check"),
    }
)


def architecture() -> tuple[str, str]:
    nodes = (
        Node('browser', 'Browser build: SvelteKit server, src/routes/', 'host'),
        Node('desktop', 'Desktop build: Tauri, src-tauri/ and src/lib/desktop/', 'host'),
        Node('oculus', 'Oculus app: src/oculus/ and src/lib/oculus/', 'host'),
        Node('views', 'Views: src/lib/views/', 'part'),
        Node('reader', 'Reader: src/lib/reader/', 'part'),
        Node('data', 'Data: src/lib/data/', 'part'),
        Node('files', 'The library: rituals/ or examples/rituals/', 'outside'),
    )
    edges = (
        Edge('browser', 'views', 'renders'),
        Edge('desktop', 'views', 'renders'),
        Edge('oculus', 'views', 'renders'),
        Edge('views', 'reader', 'index, state'),
        Edge('reader', 'data', 'model'),
        Edge('browser', 'data'),
        Edge('desktop', 'data'),
        Edge('oculus', 'data'),
        Edge('data', 'files', 'parses'),
    )
    panels = [Panel('', graph(nodes, edges))]
    title = 'The builds of Officium over its shared code'
    legend = (
        Legend('host', 'Grey box: the code of one build'),
        Legend('part', 'White box: code the three builds share'),
        Legend('outside', 'Dashed box: the document files outside the code'),
    )
    label = describe(title, panels, KINDS)
    return 'architecture.svg', compose('architecture.svg', label, panels, legend, '', KINDS)


def document_loading() -> tuple[str, str]:
    nodes = (
        Node('find', 'Find the documents: document.yaml folders and .yaml files', 'host'),
        Node('parse', 'Parse the YAML: src/lib/data/parse.ts', 'part'),
        Node('validate', 'Validate each document: src/lib/data/validate.ts', 'part'),
        Node('files', 'Resolve the source PDF and the images in the library', 'host'),
        Node('collection', 'Check unique id and order: src/lib/data/order.ts', 'part'),
        Node('reader', 'The reader shows the documents in order', 'part'),
        Node('error', 'The error names the file and the field', 'outside'),
    )
    edges = (
        Edge('find', 'parse'),
        Edge('parse', 'validate'),
        Edge('validate', 'files'),
        Edge('files', 'collection'),
        Edge('collection', 'reader'),
        Edge('validate', 'error', 'refused', 'dotted'),
    )
    panels = [Panel('', graph(nodes, edges))]
    title = 'How a library document reaches the reader'
    legend = (
        Legend('host', 'Grey box: done by each build in its own code'),
        Legend('part', 'White box: shared code of src/lib/'),
        Legend('outside', 'Dashed box: what a refused document gives'),
        Legend('dotted', 'Dotted arrow: a refusal'),
    )
    label = describe(title, panels, KINDS)
    return 'document-loading.svg', compose(
        'document-loading.svg', label, panels, legend, '', KINDS
    )


def desktop_library_choice() -> tuple[str, str]:
    nodes = (
        Node('start', 'The desktop application starts', 'host'),
        Node('remembered', 'Is a library folder remembered?', 'ask'),
        Node('bundled', 'Does the build bundle rituals/?', 'ask'),
        Node('picker', 'Show the folder picker', 'host'),
        Node('load', 'Load that folder as the library', 'host'),
    )
    edges = (
        Edge('start', 'remembered'),
        Edge('remembered', 'load', 'yes'),
        Edge('remembered', 'bundled', 'no'),
        Edge('bundled', 'load', 'yes'),
        Edge('bundled', 'picker', 'no'),
        Edge('picker', 'load', 'chosen'),
    )
    panels = [Panel('', graph(nodes, edges))]
    title = 'How the desktop application picks its library'
    legend = (
        Legend('host', 'Grey box: a step of the desktop application'),
        Legend('ask', 'Rounded box: a check'),
    )
    label = describe(title, panels, KINDS)
    return 'desktop-library-choice.svg', compose(
        'desktop-library-choice.svg', label, panels, legend, '', KINDS
    )


def diagrams() -> tuple[tuple[str, str], ...]:
    return (architecture(), document_loading(), desktop_library_choice())


def main() -> int:
    try:
        lines = write_figures(OUT, diagrams(), ROOT)
    except FigureError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    for line in lines:
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
