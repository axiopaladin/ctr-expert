#!/usr/bin/env python3

# Extracts segment metadata from a CRO module.

from enum import Enum
from pathlib import Path
from zlib import crc32 as crc32_hash
import json
import struct
import sys

CRO_MAGIC = b"CRO0"
FIXD_MAGIC = b"FIXD"
HEADER_SIZE = 0x138
SEG_TABLE_OFFSET = 0xC8
SEG_ENTRY_SIZE = 12
SEGMENT_KEYS = ["Index", "Offset", "Size", "CRC32"]


def jprint(items: dict[str, str], use_json: bool, file=None):
    if use_json:
        print(json.dumps(items))
        return
    for k, v in items.items():
        if k in ["()", "hint"]:
            print(f"({v})")
        else:
            print(f"{k.title()}: {v}", file=file)


class SegType(Enum):
    TEXT = 0  # Executable code
    RODATA = 1  # Read-only data (constants, strings)
    DATA = 2  # Read/write data (initialized globals)
    BSS = 3  # Zero-initialized data (uninitialized globals)

    def __str__(self):
        return "." + self.name.lower()


class Segment:
    def __init__(
        self, index: int, offset: int, size: int, type: SegType, parent: "CroFile"
    ) -> None:
        self.index = index
        self.offset = offset
        self.size = size
        self.type = type
        self.parent = parent

    @property
    def crc32(self) -> int:
        with self.parent.path.open("rb") as f:
            f.seek(self.offset)
            hash32 = crc32_hash(f.read(self.size))
        return hash32

    def json(self) -> dict:
        d = {k.lower(): getattr(self, k.lower()) for k in SEGMENT_KEYS}
        d["crc32"] = f"{self.crc32:x}"
        d["type"] = str(self.type)
        return d


class CroFile:
    def __init__(self, path: Path, j: bool) -> None:
        self.path: Path = path
        self.segments: list[Segment] = []
        self.valid = True

        # Get segments
        with self.path.open("rb") as f:
            f.seek(SEG_TABLE_OFFSET)
            seg_offset, seg_count = struct.unpack("<II", f.read(8))

            f.seek(seg_offset)
            for i in range(seg_count):
                offset, size, seg_type = struct.unpack("<III", f.read(SEG_ENTRY_SIZE))
                if any(x > 0 for x in [offset, size, seg_type]):
                    self.segments.append(
                        Segment(i, offset, size, SegType(seg_type), self)
                    )

        # Check segment counts
        for t in [SegType.BSS, SegType.TEXT, SegType.DATA]:
            n_seg = sum(int(s.type == t) for s in self.segments)
            if n_seg > 1:
                err = f"Invalid number of {t} segments in {self.path.name}."
                hint = f"Expected 0 or 1, found {n_seg}"
                jprint({"warning": err, "hint": hint}, j, file=sys.stderr)
                self.valid = False

    @staticmethod
    def try_file(path: Path, j: bool) -> "None|CroFile":
        if not path.exists():
            err = f"File {path} does not exist."
            if j:
                print(json.dumps({"error": err}))
            else:
                print(f"Error: {err}", file=sys.stderr)
            return None

        with path.open("rb") as f:

            # Check magic
            f.seek(0x80)
            magic = f.read(4)
            if magic not in (CRO_MAGIC, FIXD_MAGIC):
                # Fallback: check if ELF instead
                f.seek(0)
                if f.read(4) == b"\x7fELF":
                    err = "This is an ELF file, not a CRO."
                    hint = "Use objdump or readelf to inspect ELF files."
                    jprint(
                        {"error": err, "hint": hint},
                        j,
                        file=sys.stderr,
                    )
                    return None
                # Not CRO and not ELF
                else:
                    err = f"invalid magic (expected CRO0 or FIXD, got {magic})"
                    jprint({"warning": err}, j, file=sys.stderr)
                    return None

            # Check file size field
            f.seek(0x90)
            file_size = struct.unpack("<I", f.read(4))[0]
            if file_size < HEADER_SIZE:
                err = f"File too small ({file_size} < {HEADER_SIZE=})"
                jprint({"warning": err}, j, file=sys.stderr)
                return None

        if not j:
            print(f"Magic: {magic.decode()}")
            print(f"File size: {file_size:#x} (according to header)")
        return CroFile(path, j)

    def table(self):
        if len(self.segments) == 0:
            return "Segment Table: (empty)"

        # Check max width for each column
        w: dict[str, int] = {}
        for seg in self.segments:
            w["index"] = w["index"] = max(
                w.get("index", len("index")), len(str(seg.index))
            )
            for key in ["offset", "size"]:
                w[key] = max(w.get(key, len(key)), len(f"{getattr(seg, key):#x}"))
            w["crc32"] = max(w.get("hash", len("hash")), len(f"{seg.crc32:x}"))
            w["type"] = max(w.get("type", len("type")), len(str(seg.type)))

        # Create header row to table
        text = "|"
        for key in SEGMENT_KEYS:
            text += f" {key}{' '*(w[key.lower()] - len(key))} |"
        text += f" Type{' '*(w['type'] - len('type'))} |"
        lines: list[str] = [text]

        # Add underline below header row
        text = ""
        for c in lines[0]:
            text += "|" if c == "|" else "-"
        lines.append(text)

        # Add a row for each segment
        for seg in self.segments:
            text = f"| {seg.index:{w['index']}} |"
            for key in ["offset", "size"]:
                text += f" {getattr(seg, key):>#{w[key]}x} |"
            text += f" {seg.crc32:>{w['crc32']}x} |"
            text += f" {seg.type}{' '*(w['type'] - len(str(seg.type)))} |"
            lines.append(text)
        return "\n".join(lines)

    def json(self):
        return json.dumps(
            {
                "valid": self.valid,
                "n_segments": len(self.segments),
                "segments": [seg.json() for seg in self.segments],
                # 'file_size': f"{self.path.stat().st_size} B",
            }
        )


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <file.cro> [--json]", file=sys.stderr)
        sys.exit(1)

    filepath = sys.argv[1]
    use_json = "--json" in sys.argv
    cro = CroFile.try_file(Path(filepath), use_json)
    if cro is None:
        sys.exit(1)

    if use_json:
        print(cro.json())
    else:
        print(cro.table())
