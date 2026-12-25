"""Turn the pictures of Google's Noto 3D emojis into shapes of one colour each: source/emoji/Noto3D.zip.

    python3 trace_emojis.py

Google publishes the emojis as pictures. Fonts can hold pictures, but then much software shows nothing else of the
font. So each picture is reduced to a few colours, and potrace (a program, https://potrace.sourceforge.net) draws the
outline of each. The pictures are fetched once, into .cache/noto-3d. Needs numpy, scipy, Pillow and imagequant.
"""
import re, shutil, subprocess, time, urllib.error, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
from multiprocessing import Pool

import imagequant
import numpy as np
from PIL import Image, ImageFilter
from scipy.ndimage import binary_opening, distance_transform_edt, label, maximum, maximum_filter, mean, minimum_filter

import emoji

PICTURES = emoji.SOURCE.parent.parent / ".cache/noto-3d"
URL = "https://fonts.gstatic.com/s/e/noto3demoji/latest/{}/512.png"
DETAIL = 384  # pixels on each side; the outlines follow every one
COLOURS = 18
FEW = 6  # for keycaps and the signs ©®™‼⁉ℹ☸⚧: on the web, they come with the letters
RARE = 2  # more colours, for small things
CONTRAST = 60  # the difference from what is around them, of 255
SMOOTH = 3  # pixels; removes the thin lines of mixed colour between two areas
SOFT = 3  # pixels; removes fine grain from the picture first
SPECK = 36  # square pixels; smaller areas join what is next to them, unless they stand out
BLEND = 12  # the difference in brightness that makes an edge, of 255
TOLERANCE = 1  # for joining curves, as potrace counts it
UNDER = 3  # pixels by which each area reaches under the later ones, so that no gap shows
CLEAR = 1.5  # pixels
UNIT = 4  # parts of a pixel in which potrace counts
SOLID = 245  # transparency from which a colour counts as solid, of 255
STEP = 4  # colours are rounded to this, so that emojis share them


def picture(sequence):
    """The picture of an emoji, fetched if it is not there yet."""
    path = PICTURES / f"{emoji.file_name(sequence)}.png"
    if path.exists():
        return path
    full = emoji.wanted()[sequence][0]
    for name in dict.fromkeys("_".join(f"{c:x}" for c in s) for s in (full, sequence)):
        for wait in (1, 3, 9):
            try:
                with urllib.request.urlopen(URL.format(name), timeout=30) as answer:
                    data = answer.read()
            except urllib.error.HTTPError as error:
                if error.code == 404:
                    break
                time.sleep(wait)
            except OSError:
                time.sleep(wait)
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
                return path
    raise SystemExit(f"no picture for {emoji.wanted()[sequence][1]}")


def spread(area):
    """The area and what is around it, with round corners."""
    return distance_transform_edt(~area) <= UNDER


def distance(a, b):
    return np.abs(a.astype(int) - b).max(-1)


def see_through(alpha):
    """The transparency, without the half covered pixels along edges."""
    partly = binary_opening((alpha > 16) & (alpha < 240), np.ones((5, 5)))
    return np.where(partly, alpha, np.where(alpha > 127, 255, 0)).astype(np.uint8)


def nearest(index, inside, drop):
    """The numbers, with those to drop replaced by the nearest other one."""
    return index[tuple(distance_transform_edt(drop | ~inside, return_distances=False, return_indices=True))]


def areas(colours, most):
    """The number of a colour for each pixel, 0 for the most frequent one, -1 outside; and how many there are."""
    inside = colours[..., 3] > 0
    reduced = imagequant.quantize_pil_image(Image.fromarray(colours, "RGBA"), dithering_level=0, max_colors=most + 1, min_quality=0, max_quality=100)
    index, palette = np.asarray(reduced).copy(), np.asarray(reduced.getpalette("RGBA"), np.uint8).reshape(-1, 4)
    palette = palette[:index.max() + 1]
    # Colours that are rare but stand out, such as the light in an eye.
    for _ in range(RARE):
        wrong = distance(colours, palette[index]) * inside
        core = wrong * (minimum_filter(wrong, 3) > CONTRAST)  # an edge between two areas is thinner
        if not core.any():
            break
        new = colours[np.unravel_index(core.argmax(), core.shape)]
        palette = np.vstack([palette, new])
        index[inside & (distance(colours, new) < wrong)] = len(palette) - 1
    # Numbered from dark to light, so that the median between two areas is one of them or a colour in between.
    order = np.argsort(palette[:, :3] @ (.3, .59, .11) * (palette[:, 3] / 255), kind="stable")
    index = np.argsort(order, kind="stable").astype(np.uint8)[index]
    index, palette = np.asarray(Image.fromarray(index).filter(ImageFilter.MedianFilter(SMOOTH))), palette[order]

    # Give what should not be drawn to what is next to it: thin lines of a colour between those of both sides,
    # which are the blended edge of two areas, and parts that are too small, unless they stand out.
    light = (palette[:, :3] @ (.3, .59, .11))[index]
    blended = (light - minimum_filter(light, 5) > BLEND) & (maximum_filter(light, 5) - light > BLEND)
    blended &= minimum_filter(inside, 5)
    drop = np.zeros(index.shape, bool)
    for k in np.unique(index[inside]):
        here = (index == k) & inside
        drop |= here & ~binary_opening(here, np.ones((3, 3))) & blended
    index = nearest(index, inside, drop)
    drop = np.zeros(index.shape, bool)
    for k in np.unique(index[inside]):
        parts, _ = label((index == k) & inside)
        sizes = np.bincount(parts.ravel())
        sizes[0] = SPECK
        drop |= sizes[parts] < SPECK
    near = nearest(index, inside, drop)
    parts, count = label(drop)
    if count:
        numbers = range(1, count + 1)
        apart = mean(distance(palette[index], palette[near]), parts, numbers)
        thick = maximum(minimum_filter(drop, 3), parts, numbers)
        drop &= ~np.concatenate([[False], (thick > 0) & (apart > CONTRAST)])[parts]
    index = np.where(drop, near, index)

    found, sizes = np.unique(index[inside], return_counts=True)
    place = np.zeros(256, int)
    place[found[np.argsort(-sizes, kind="stable")]] = range(len(found))
    return np.where(inside, place[index], -1), len(found)


def trace(path, most=COLOURS):
    """An SVG of one path per colour, the largest first."""
    pixels = np.asarray(Image.open(path).convert("RGBA").resize((DETAIL, DETAIL), Image.LANCZOS))
    colours = np.dstack([pixels[..., :3], see_through(pixels[..., 3])])
    soft = np.asarray(Image.fromarray(pixels[..., :3]).filter(ImageFilter.MedianFilter(SOFT)))
    area, count = areas(np.dstack([soft, colours[..., 3]]), most)
    mix = [colours[area == k].mean(0) for k in range(count)]
    solid = np.isin(area, [k for k in range(count) if mix[k][3] > SOLID])
    paths, (height, width) = [], area.shape
    for k in range(count):
        here = area == k
        colour = "".join(f"{min(255, round(v / STEP) * STEP):02X}" for v in mix[k][:3])
        see = "" if mix[k][3] > SOLID else f' fill-opacity="{mix[k][3] / 255:.2f}"'
        # Where one of two areas is see-through, they may not overlap. And near earlier areas this colour would show
        # in a thin line, as no two outlines are quite the same.
        later = (area > k) & solid & (not see) & (distance_transform_edt((area >= k) | (area < 0)) > CLEAR)
        here |= spread(here) & later
        # Holes that later colours fill need not be drawn.
        holes, _ = label(~here)
        edge = np.unique(np.concatenate([holes[0], holes[-1], holes[:, 0], holes[:, -1]]))
        here |= ~np.isin(holes, edge) & later
        svg = subprocess.run(["potrace", "--svg", "-o", "-", "-u", str(UNIT), "-t", "2", "-a", "1.1", "-O", str(TOLERANCE)],
                             input=b"P4\n%d %d\n" % (width, height) + np.packbits(here, axis=1).tobytes(),
                             capture_output=True, check=True).stdout.decode()
        outline = " ".join(" ".join(d.split()) for d in re.findall(r' d="([^"]+)"', svg))
        if outline:
            paths.append(f'<path fill="#{colour}"{see} d="{outline}"/>')
    # potrace counts upwards from the bottom.
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">'
            f'<g transform="matrix({1 / UNIT} 0 0 {-1 / UNIT} 0 {height})">\n' + "\n".join(paths) + "\n</g></svg>\n")


def simple(sequence):
    return sequence[-1] == emoji.KEYCAP or sequence in {(ord(c),) for c in "©®™‼⁉ℹ☸⚧"}


def main():
    if not shutil.which("potrace"):
        raise SystemExit("potrace is not installed")
    sequences = sorted(emoji.wanted())
    with ThreadPoolExecutor(6) as pool:
        files = list(pool.map(picture, sequences))
    with Pool() as pool:
        drawn = pool.starmap(trace, [(f, FEW if simple(s) else COLOURS) for s, f in zip(sequences, files)], chunksize=8)
    with zipfile.ZipFile(emoji.COLOUR, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as out:
        for sequence, svg in zip(sequences, drawn):  # a fixed date, so that the same pictures give the same file
            out.writestr(zipfile.ZipInfo(f"{emoji.file_name(sequence)}.svg", (2026, 1, 1, 0, 0, 0)), svg, zipfile.ZIP_DEFLATED, 9)


if __name__ == "__main__":
    main()
