#!/usr/bin/env python3
"""Keep a published slide down to pixels, scale and geometry.

``vips dzsave`` copies every field of the source slide into the sidecar it
writes next to the tiles: scanner model, serial number and software, scan date
and time, operator, rack and slide position, calibration values, a hash of the
source file, the title typed at the scanner, and the scanner's own file name,
which has carried accession numbers. It also stamps the conversion date and the
vips version on the root element. None of that may be published.

Only what is listed in KEEP survives (pixel size of the image, colour bands,
and resolution, which the scale bar reads). This is an allow-list: a field
nobody has thought of yet is dropped, not kept.

Tiles are checked too: a tile must carry no EXIF, XMP, IPTC or comment block,
because those name the scanner and its software. An embedded ICC colour profile
is allowed; it is what makes the colours render as intended. dzsave_keep()
picks the `--keep` value for a conversion: the profile is kept unless it is so
large (scanner profiles run to 1.7 and 13 MB) that repeating it in every tile
would multiply the size of the published slide.

    python3 sanitize_sidecar.py              # clean every *_files/vips-properties.xml here
    python3 sanitize_sidecar.py --check      # change nothing; exit 1 if anything is unclean

The same file is copied into the pathologyatlas/template repository; keep the
two copies identical.
"""

import argparse
import glob
import os
import re
import struct
import subprocess
import sys
import xml.etree.ElementTree as ET

KEEP = ("width", "height", "bands", "xres", "yres")
# Scanner-recorded microns per pixel, used only when vips left xres uncalibrated.
MPP_KEYS = ("openslide.mpp-x", "aperio.MPP")


def _local(tag):
    return tag.split("}")[-1]


def _read(xml_text):
    """Return (root, {name: (value, type)}) for a vips-properties document."""
    # vips never writes a DTD; refusing one closes off entity-expansion and
    # external-entity tricks without needing a hardened parser dependency.
    if "<!DOCTYPE" in xml_text or "<!ENTITY" in xml_text:
        raise ValueError("sidecar contains a DTD; refusing to parse it")
    root = ET.fromstring(xml_text)
    props = {}
    for el in root.iter():
        if _local(el.tag) != "property":
            continue
        name = value = None
        for child in el:
            if _local(child.tag) == "name":
                name = (child.text or "").strip()
            elif _local(child.tag) == "value":
                value = ((child.text or "").strip(), child.get("type"))
        if name and value is not None:
            props[name] = value
    return root, props


def _positive(text):
    try:
        number = float(text)
    except (TypeError, ValueError):
        return None
    return number if number > 0 else None


def extras(xml_text):
    """Names of everything in the sidecar beyond plain geometry (empty = clean)."""
    root, props = _read(xml_text)
    found = sorted(name for name in props if name not in KEEP)
    return found + sorted("@" + _local(attr) for attr in root.attrib)


def sanitize(xml_text):
    """Return a sidecar holding only the KEEP properties of ``xml_text``."""
    _, props = _read(xml_text)
    if "width" not in props or "height" not in props:
        raise ValueError("not a vips-properties sidecar: width/height missing")
    kept = {name: props[name] for name in KEEP if name in props}
    # vips writes xres = yres = 1 pixel/mm when the loader gave it no
    # resolution. The scanner's own value would be dropped with the vendor
    # keys, so carry it across first.
    xres = _positive(kept.get("xres", ("", None))[0])
    if xres is None or xres <= 1:
        for key in MPP_KEYS:
            mpp = _positive(props.get(key, ("", None))[0])
            if mpp:
                kept["xres"] = kept["yres"] = (repr(1000 / mpp), "gdouble")
                break
    root = ET.Element("image")
    properties = ET.SubElement(root, "properties")
    for name in KEEP:
        if name not in kept:
            continue
        text, value_type = kept[name]
        prop = ET.SubElement(properties, "property")
        ET.SubElement(prop, "name").text = name
        value = ET.SubElement(prop, "value")
        if value_type:
            value.set("type", value_type)
        value.text = text
    return '<?xml version="1.0"?>\n' + ET.tostring(root, encoding="unicode") + "\n"


def sanitize_file(path):
    """Sanitize ``path`` in place. Returns True when the file changed."""
    with open(path, encoding="utf-8") as stream:
        original = stream.read()
    cleaned = sanitize(original)
    if cleaned == original:
        return False
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(cleaned)
    return True


# A colour profile is written into every tile. 64 KB covers sRGB, Display P3,
# Adobe RGB and camera profiles; a 300,000-tile slide gains at most a few GB.
ICC_EMBED_LIMIT = 65536


def profile_bytes(header_text):
    """Size of the embedded colour profile, from `vipsheader -a` output (0 = none)."""
    match = re.search(r"^icc-profile-data: (\d+) bytes", header_text, re.MULTILINE)
    return int(match.group(1)) if match else 0


def is_openslide(header_text):
    """True when `vipsheader -a` reports libvips' OpenSlide loader."""
    return bool(re.search(r"^vips-loader:\s*openslideload\b", header_text, re.MULTILINE))


def _vipsheader(source):
    """Return `vipsheader -a` output for ``source``, or None if unreadable."""
    try:
        return subprocess.run(["vipsheader", "-a", str(source)],
                              capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return None


def dzsave_options(source):
    """Return ``(source_arg, keep, profile_size)`` for a `vips dzsave` call.

    - ``source_arg`` appends ``[rgb]`` when ``source`` is decoded by OpenSlide
      so libvips reads 3-band RGB directly instead of 4-band RGBA (TIFF and
      other loaders do not accept ``[rgb]``).
    - ``keep`` is ``"icc"`` only when an embedded ICC profile is present and at
      most ``ICC_EMBED_LIMIT`` bytes, and ``"none"`` otherwise (no profile,
      multi-MB scanner profile, or unreadable source).
    """
    source_str = str(source)
    header = _vipsheader(source_str)
    if header is None:
        return source_str, "none", 0
    size = profile_bytes(header)
    keep = "icc" if 0 < size <= ICC_EMBED_LIMIT else "none"
    if is_openslide(header) and not re.search(r"\[[^/\\]+\]$", source_str):
        source_arg = f"{source_str}[rgb]"
    else:
        source_arg = source_str
    return source_arg, keep, size


def dzsave_keep(source):
    """Value for `vips dzsave --keep=` when converting ``source``.

    Returns ("icc", size) to carry a small embedded colour profile into the
    tiles, or ("none", size) when there is no profile, when the profile is too
    large to repeat per tile, or when the file could not be inspected. Nothing
    but a profile is ever kept.
    """
    _, keep, size = dzsave_options(source)
    return keep, size


def dzsave_source(source):
    """Input argument for `vips dzsave` (appends ``[rgb]`` for OpenSlide slides)."""
    source_arg, _, _ = dzsave_options(source)
    return source_arg


# JPEG segments that only describe how to decode or colour-manage the pixels.
_JPEG_ALLOWED = {0xE0: "JFIF", 0xE2: "ICC_PROFILE", 0xEE: "Adobe"}
_PNG_METADATA = {b"tEXt", b"iTXt", b"zTXt", b"eXIf", b"tIME"}  # iCCP (colour profile) is allowed


def _embedded_blocks(data):
    """Names of the metadata blocks inside one JPEG or PNG tile."""
    found = []
    if data[:2] == b"\xff\xd8":
        position = 2
        while position + 4 <= len(data) and data[position] == 0xFF:
            marker = data[position + 1]
            length = struct.unpack(">H", data[position + 2:position + 4])[0]
            if marker == 0xDA:  # start of scan: pixel data follows
                break
            label = data[position + 4:position + 16].split(b"\x00")[0].decode("latin1")
            if marker == 0xFE:
                found.append("comment")
            elif 0xE0 <= marker <= 0xEF and not label.startswith(_JPEG_ALLOWED.get(marker, "\x00")):
                found.append(f"APP{marker - 0xE0} {label}".strip())
            position += 2 + length
    elif data[:8] == b"\x89PNG\r\n\x1a\n":
        position = 8
        while position + 8 <= len(data):
            length, kind = struct.unpack(">I4s", data[position:position + 8])
            if kind in _PNG_METADATA:
                found.append(kind.decode())
            if kind == b"IDAT":
                break
            position += 12 + length
    return found


def tile_metadata(tiles_dir):
    """Metadata blocks found in the tiles of ``tiles_dir`` (empty = clean).

    Reads one tile per zoom level. Every tile of a pyramid is written by the
    same command with the same settings, so one per level is representative
    without opening hundreds of thousands of files.
    """
    found = set()
    for level in os.scandir(tiles_dir):
        if not (level.is_dir() and level.name.isdigit()):
            continue
        for tile in os.scandir(level.path):
            if tile.name.lower().endswith((".jpeg", ".jpg", ".png")):
                with open(tile.path, "rb") as stream:
                    found.update(_embedded_blocks(stream.read(262144)))
                break
    return sorted(found)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("paths", nargs="*",
                        help="tile folders or sidecar files to process (default: ./*_files)")
    parser.add_argument("--check", action="store_true",
                        help="report anything unclean and exit 1; change nothing")
    args = parser.parse_args(argv)
    folders = [os.path.dirname(p) if p.endswith(".xml") else p.rstrip("/")
               for p in (args.paths or sorted(glob.glob("*_files")))]
    if not folders:
        print("No *_files tile folders found.")
        return 0
    unclean_sidecar = unclean_tiles = failed = False
    for folder in folders:
        sidecar = os.path.join(folder, "vips-properties.xml")
        try:
            if not os.path.exists(sidecar):
                print(f"ok      {folder}: no sidecar (the scale bar will be hidden)")
            elif args.check:
                with open(sidecar, encoding="utf-8") as stream:
                    found = extras(stream.read())
                if found:
                    unclean_sidecar = True
                    print(f"UNCLEAN {sidecar}: {len(found)} extra fields, e.g. {', '.join(found[:4])}")
                else:
                    print(f"ok      {sidecar}")
            else:
                print(f"{'cleaned' if sanitize_file(sidecar) else 'ok     '} {sidecar}")
            blocks = tile_metadata(folder)
            if blocks:
                unclean_tiles = True
                print(f"UNCLEAN {folder}: tiles carry {', '.join(blocks)}")
        except (OSError, ET.ParseError, ValueError) as error:
            failed = True
            print(f"ERROR   {folder}: {error}")
    if unclean_sidecar:
        print("Run `python3 sanitize_sidecar.py` to strip scanner metadata before publishing.")
    if unclean_tiles:
        print("Tiles with embedded metadata cannot be cleaned in place: convert the slide again "
              "with `vips dzsave ... --keep=none` (or `--keep=icc` only when the colour profile "
              "is 64 KB or smaller).")
    return 1 if failed or unclean_sidecar or unclean_tiles else 0


if __name__ == "__main__":
    sys.exit(main())
