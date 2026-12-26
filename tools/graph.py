"""Reads one of the engine's graphs (.muigraph) from the player's own copy; docs/notes/graphs.md describes the format.

Without --node it writes the whole graph as JSON. With it, prints that node and, indented, what flows into it: the input and
the output the wire joins, the node's number in the file and its type.
"""

import argparse
import json
import pathlib
import struct
import sys
from collections import defaultdict

MAGIC = b"\xffBVM"
FLOATS = {6: 1, 0xB: 2, 9: 3, 7: 4}


class Reader:
    def __init__(self, raw: bytes):
        if not raw.startswith(MAGIC):
            raise SystemExit("not a graph: it does not start with BVM")
        self.raw = raw
        self.at = len(MAGIC)
        self.strings = [self.take(self.count()).decode("latin-1") for _ in range(self.count())]

    def take(self, count: int) -> bytes:
        self.at += count
        return self.raw[self.at - count : self.at]

    def packed(self) -> tuple[int, int]:
        """A number and its bits; the top two bits of the first byte say how many bytes follow."""
        first = self.take(1)[0]
        more = (1 << (first >> 6)) - 1
        return (first & 0x3F) | int.from_bytes(self.take(more), "little") << 6, 6 + 8 * more

    def count(self) -> int:
        return self.packed()[0]

    def number(self) -> int:
        """Signed when more than one byte long."""
        value, bits = self.packed()
        return value - (1 << bits) if bits > 6 and value >> (bits - 1) else value

    def value(self):
        tag = self.take(1)[0]
        if tag in (0, 2, 3):
            return {0: None, 2: True, 3: False}[tag]
        if tag == 1:
            return self.table()
        if tag == 4:
            return self.number()
        if tag == 5:
            return struct.unpack("<q", self.take(8))[0]
        if tag in FLOATS:
            floats = list(struct.unpack(f"<{FLOATS[tag]}f", self.take(4 * FLOATS[tag])))
            return floats if len(floats) > 1 else floats[0]
        if tag == 8:
            return [self.number() for _ in range(4)]
        if tag == 0xC:
            return {"node": self.number(), "pin": self.number()}
        if tag in (0xD, 0xE):
            return self.strings[self.count()]
        if tag in (0xF, 0x10):
            return self.take(16).hex()
        raise SystemExit(f"unknown tag {tag:#x} at {self.at - 1:#x}")

    def table(self):
        listed, paired = self.count(), self.count()
        items = [self.value() for _ in range(listed)]
        if not paired:
            return items
        pairs = {}
        for _ in range(paired):
            key = self.value()
            pairs[key if isinstance(key, str) else json.dumps(key)] = self.value()
        return {"items": items, **pairs} if items else pairs


def show(runner: dict, start: int, depth: int) -> None:
    flows = defaultdict(list)
    for wire in runner["data"]:
        for end in wire.get("dests") or [wire.get("dest")]:
            if end:
                flows[end["node"]].append((end["pin"], wire["source"]["node"], wire["source"]["pin"]))
    shown = set()

    def line(node: int, left: int, indent: int, joined: str) -> None:
        kept = dict(runner["nodes"][node])
        kind = kept.pop("type")
        again = node in shown and bool(flows[node])
        print("  " * indent + f"{joined}[{node}] {kind} {json.dumps(kept)[:160] if kept else ''}{' ...' if again else ''}".rstrip())
        if again or left == 0:
            return
        shown.add(node)
        for pin, source, output in sorted(flows[node]):
            line(source, left - 1, indent + 1, f"{pin} < {output} of ")

    line(start, depth, 0, "")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("graph", type=pathlib.Path)
    parser.add_argument("--node", type=int, help="print this node, by its number in the file")
    parser.add_argument("--depth", type=int, default=3, help="how far to follow the wires (3)")
    arguments = parser.parse_args()
    reader = Reader(arguments.graph.read_bytes())
    graph = reader.value()
    if reader.at != len(reader.raw):
        raise SystemExit(f"{len(reader.raw) - reader.at} bytes are left after the graph")
    if arguments.node is None:
        json.dump(graph, sys.stdout, indent=1)
        print()
    else:
        show(graph["runner"], arguments.node, arguments.depth)
    return 0


if __name__ == "__main__":
    sys.exit(main())
