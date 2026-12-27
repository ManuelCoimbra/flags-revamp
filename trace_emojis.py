"""Turn the pictures of Google's Noto 3D emojis into shapes of one colour each: source/emoji/Noto3D.zip.

    python3 trace_emojis.py

Google publishes the emojis as pictures. Fonts can hold pictures, but then much software shows nothing else of the
font. So each picture is reduced to a few colours, and potrace (a program, https://potrace.sourceforge.net) draws the
outline of each. Google draws an emoji of any skin tone on the same outlines as the yellow one, so its shapes only get
other colours: shapes that would need two are split. The pictures are fetched once, into .cache/noto-3d. Needs numpy, scipy, Pillow and imagequant.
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
SPLITS = 20  # more shapes for an emoji that comes in skin tones, at most
GAIN = 3  # what a split has to improve: the squared error of a colour channel, over the whole emoji
STRAY = 4  # and shapes for small things that stand out in some tone, at most
LOSS, NEAR = 1, 24  # areas whose colours are nearer than this are joined, if that costs less than this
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
    full, title, *_ = (emoji.wanted() | emoji.tones())[sequence]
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
    raise SystemExit(f"no picture for {title}")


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

    return ranked(np.where(inside, index.astype(int), -1))


def ranked(area):
    """The areas numbered by size, 0 for the largest, and how many there are."""
    found, sizes = np.unique(area[area >= 0], return_counts=True)
    place = np.zeros(found.max() + 1, int)
    place[found[np.argsort(-sizes, kind="stable")]] = range(len(found))
    return np.where(area >= 0, place[area], -1), len(found)


def join(area, count, looks, solid):
    """Fewer areas, where two of them can hardly be told apart in any look."""
    total, area = (area >= 0).sum(), area.copy()
    size = {k: (area == k).sum() for k in range(count) if solid[area == k].all()}
    colour = {k: looks[area == k].mean(0) for k in size}

    def loss(pair):
        apart = colour[pair[0]] - colour[pair[1]]
        near = abs(apart).max() < NEAR
        return size[pair[0]] * size[pair[1]] / (size[pair[0]] + size[pair[1]]) * (apart ** 2).mean() / total if near else np.inf

    while len(size) > 1:
        a, b = pair = min(((a, b) for a in size for b in size if a < b), key=loss)
        if loss(pair) > LOSS:
            break
        area[area == b] = a
        colour[a] = (colour[a] * size[a] + colour[b] * size[b]) / (size[a] + size[b])
        size[a] += size.pop(b)
    return ranked(area)


def halves(here, looks):
    """The part of an area to split off so that each part fits one colour in every look, and what that gains."""
    points = looks[here].astype(np.float32)
    points -= points.mean(0)
    direction = np.linalg.eigh(points.T @ points)[1][:, -1]
    side = points @ direction > 0
    for _ in range(12):
        if side.all() or not side.any():
            return None, 0
        a, b = points[side].mean(0), points[~side].mean(0)
        side = points @ (a - b) > (a @ a - b @ b) / 2
    part = np.zeros(here.shape, np.uint8)
    part[here] = side
    # Smooth, and without specks on either side.
    part = np.asarray(Image.fromarray(part).filter(ImageFilter.MedianFilter(5))).astype(bool) & here
    for whole in (True, False):
        parts, _ = label((part == whole) & here)
        sizes = np.bincount(parts.ravel())
        part[(sizes[parts] < 2 * SPECK) & (parts > 0)] = not whole
    side = part[here]
    if side.all() or not side.any():
        return None, 0
    gain = sum(n.sum() * (points[n].mean(0) ** 2).sum() for n in (side, ~side))
    return part, gain / looks.shape[-1]


def split(area, count, looks):
    """More areas, where one colour is not enough for all looks."""
    total, area = (area >= 0).sum(), area.copy()
    options = {k: halves(area == k, looks) for k in range(count)}
    for new in range(count, count + SPLITS):
        k = max(options, key=lambda k: options[k][1])
        part, gain = options[k]
        if gain < GAIN * total:
            break
        area[part] = new
        options |= {n: halves(area == n, looks) for n in (k, new)}
    return ranked(area)


def refine(area, count, looks, solid):
    """Move what stands out in some look to the area that fits it in all of them, or to a new one."""
    area, looks = area.copy(), looks.astype(np.float32)
    inside = (area >= 0) & solid
    for spare in range(STRAY + 1):
        colour = np.full((count, looks.shape[-1]), np.inf, np.float32)
        for k in range(count):
            if (here := (area == k) & inside).any():
                colour[k] = looks[here].mean(0)
        wrong = np.where(inside, abs(looks - colour[area]).max(-1), 0)
        stray = np.argwhere(wrong > CONTRAST / 2)
        apart = np.stack([abs(looks[tuple(stray.T)] - c).max(-1) for c in colour], 1)
        better = apart.min(1) < wrong[tuple(stray.T)] / 2
        stray, best = stray[better], apart.argmin(1)[better]
        area[tuple(stray.T)] = best
        wrong[tuple(stray.T)] = apart.min(1)[better]
        core = wrong * (minimum_filter(wrong, 3) > CONTRAST)
        if spare == STRAY or not core.any():
            break
        seed = looks[np.unravel_index(core.argmax(), core.shape)]
        area[inside & (abs(looks - seed).max(-1) < wrong / 2) & (wrong > CONTRAST / 2)] = count
        count += 1
    # Single pixels join what is next to them.
    drop = np.zeros(area.shape, bool)
    for k in range(count):
        parts, _ = label(area == k)
        drop |= (np.bincount(parts.ravel())[parts] < SPECK // 4) & (area == k)
    return ranked(np.where(drop & inside, nearest(area, inside, drop), area))


def load(path):
    return np.asarray(Image.open(path).convert("RGBA").resize((DETAIL, DETAIL), Image.LANCZOS))


def soften(pixels):
    return np.asarray(Image.fromarray(pixels[..., :3]).filter(ImageFilter.MedianFilter(SOFT)))


def hexa(colour):
    return "".join(f"{min(255, round(v / STEP) * STEP):02X}" for v in colour[:3])


def trace(path, most=COLOURS, others=(), differ=()):
    """An SVG of one path per colour, the largest first.

    others: pictures with the same outlines in other colours, which each path lists as well.
    differ: the numbers of those that together show all differences.
    """
    pixels = load(path)
    soft = soften(pixels)
    colours = np.dstack([pixels[..., :3], see_through(pixels[..., 3])])
    area, count = areas(np.dstack([soft, colours[..., 3]]), most)
    others = [load(p) for p in others]
    looks = [soft, *(soften(others[i]) for i in differ)]
    area, count = join(area, count, np.dstack(looks), colours[..., 3] > SOLID)
    if others:
        area, count = split(area, count, np.dstack(looks[1:]))
        area, count = refine(area, count, np.dstack(looks), colours[..., 3] > SOLID)
    mix = [colours[area == k].mean(0) for k in range(count)]
    solid = np.isin(area, [k for k in range(count) if mix[k][3] > SOLID])
    paths, (height, width) = [], area.shape
    for k in range(count):
        here = area == k
        colour = hexa(mix[k])
        tones = f' data-tones="{" ".join(hexa(p[here].mean(0)) for p in others)}"' if others else ""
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
            paths.append(f'<path fill="#{colour}"{see}{tones} d="{outline}"/>')
    # potrace counts upwards from the bottom.
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">'
            f'<g transform="matrix({1 / UNIT} 0 0 {-1 / UNIT} 0 {height})">\n' + "\n".join(paths) + "\n</g></svg>\n")


def simple(sequence):
    return sequence[-1] == emoji.KEYCAP or sequence in {(ord(c),) for c in "©®™‼⁉ℹ☸⚧"}


def main():
    if not shutil.which("potrace"):
        raise SystemExit("potrace is not installed")
    sequences, forms = sorted(emoji.wanted()), {}
    for sequence, (_, _, yellow) in emoji.tones().items():
        forms.setdefault(yellow, []).append(sequence)
    with ThreadPoolExecutor(6) as pool:
        files = dict(zip(every := [*sequences, *sum(forms.values(), [])], pool.map(picture, every)))
    jobs = []
    for sequence in sequences:
        toned = forms.get(sequence, [])
        extremes = [i for i, s in enumerate(toned) if not {*s} & {*emoji.TONES[2:4]}]  # the light, the blond and the dark
        jobs.append((files[sequence], FEW if simple(sequence) else COLOURS, [files[s] for s in toned], extremes))
    with Pool() as pool:
        drawn = pool.starmap(trace, jobs, chunksize=4)
    with zipfile.ZipFile(emoji.COLOUR, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as out:
        for sequence, svg in zip(sequences, drawn):  # a fixed date, so that the same pictures give the same file
            out.writestr(zipfile.ZipInfo(f"{emoji.file_name(sequence)}.svg", (2026, 1, 1, 0, 0, 0)), svg, zipfile.ZIP_DEFLATED, 9)


if __name__ == "__main__":
    main()
