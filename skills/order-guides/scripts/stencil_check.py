"""Check which stencil thickness releases the solder paste of every opening.

Usage: <python of KiCad> stencil_check.py board.kicad_pcb [--foil 0.08 0.10 0.12] [--show 8]
An opening releases well when area / (perimeter x thickness) is 0.66 or more.
Paste shapes drawn as graphics, not as pads, are not measured.
If nothing is printed for a minute, open the board once in KiCad and save it: a hidden question may be waiting.
"""
import argparse
import collections
import sys

try:
    import pcbnew
except ImportError:
    sys.exit("This script needs the Python that ships with KiCad. kicad_find.py prints its path.")

RELEASE_LIMIT = 0.66
NM_PER_MM = 1e6
ARC_ERROR_NM = 5000


def paste_shape(pad, layer):
    """The opening as KiCad plots it. The paste margin can differ in X and Y, so the pad copy is resized first."""
    margin = pad.GetSolderPasteMargin(layer)
    shape = pcbnew.SHAPE_POLY_SET()
    if pad.GetShape(layer) == pcbnew.PAD_SHAPE_CUSTOM:
        pad.TransformShapeToPolygon(shape, layer, margin.x, ARC_ERROR_NM, pcbnew.ERROR_INSIDE)
        box = shape.BBox()
        return shape, min(box.GetWidth(), box.GetHeight())
    size = pad.GetSize(layer)
    opening = pcbnew.VECTOR2I(size.x + 2 * margin.x, size.y + 2 * margin.y)
    if min(opening.x, opening.y) <= 0:
        return shape, 0
    copy = pcbnew.PAD(pad)
    copy.SetSize(layer, opening)
    copy.TransformShapeToPolygon(shape, layer, 0, ARC_ERROR_NM, pcbnew.ERROR_INSIDE)
    return shape, min(opening.x, opening.y)


def openings(board):
    """Yield (area/perimeter in mm, narrow side in mm, reference, pad, side) for each paste opening."""
    for layer, side in ((pcbnew.F_Paste, "top"), (pcbnew.B_Paste, "bottom")):
        for footprint in board.GetFootprints():
            for pad in footprint.Pads():
                if not pad.IsOnLayer(layer):
                    continue
                shape, narrow_side = paste_shape(pad, layer)
                if not shape.OutlineCount() or not shape.Outline(0).Length():
                    continue
                ratio = shape.Area() / shape.Outline(0).Length() / NM_PER_MM
                yield ratio, narrow_side / NM_PER_MM, footprint.GetReference(), pad.GetNumber(), side


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("board")
    parser.add_argument("--foil", type=float, nargs="+", default=[0.08, 0.10, 0.12])
    parser.add_argument("--show", type=int, default=8)
    args = parser.parse_args()
    found = sorted(openings(pcbnew.LoadBoard(args.board)))
    if not found:
        print("No paste openings on this board")
        return 1
    sides = collections.Counter(item[4] for item in found)
    print(f"Openings: {len(found)} (top {sides['top']}, bottom {sides['bottom']})")
    usable = []
    for foil in sorted(args.foil):
        low = [item for item in found if item[0] / foil < RELEASE_LIMIT]
        print(f"{foil:.2f} mm: {len(low)} openings under {RELEASE_LIMIT}")
        for reference, count in collections.Counter(item[2] for item in low).most_common(args.show):
            print(f"    {reference}: {count}")
        if not low:
            usable.append(foil)
    ratio, width, reference, pad, side = found[0]
    print(f"Hardest opening: {reference} pad {pad}, {side}, narrow side {width:.3f} mm")
    print(f"Thickest foil with no opening under the limit: {max(usable):.2f} mm" if usable else "None of these foils fits every opening. Change the openings or use a step stencil.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
