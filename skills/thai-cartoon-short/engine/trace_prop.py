#!/usr/bin/env python3
"""trace_prop.py — Convert raster PNG/JPG illustration props into clean vector SVG via visioncortex/vtracer.
Usage: python3 trace_prop.py input.png output.svg [--mode spline|polygon|none] [--precision 6]
"""
import argparse, sys
import vtracer


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src", help="Input PNG/JPG image")
    ap.add_argument("dst", help="Output SVG path")
    ap.add_argument("--mode", default="spline", choices=["spline", "polygon", "none"])
    ap.add_argument("--colormode", default="color", choices=["color", "binary"])
    ap.add_argument("--speckle", type=int, default=8)
    ap.add_argument("--precision", type=int, default=6)
    a = ap.parse_args()
    if hasattr(vtracer, "convert_file"):
        cfg = vtracer.Config(
            clustering="color-cluster" if a.colormode == "color" else "binary",
            hierarchical="stacked",
            mode=a.mode,
            filter_speckle=a.speckle,
            color_precision=a.precision,
            layer_difference=16,
            corner_threshold=60,
            length_threshold=4.0,
            max_iterations=10,
            splice_threshold=45,
            path_precision=2,
        )
        vtracer.convert_file(a.src, a.dst, cfg)
    else:
        vtracer.convert_image_to_svg_py(
            a.src,
            a.dst,
            colormode=a.colormode,
            hierarchical="stacked",
            mode=a.mode,
            filter_speckle=a.speckle,
            color_precision=a.precision,
            layer_difference=16,
            corner_threshold=60,
            length_threshold=4.0,
            max_iterations=10,
            splice_threshold=45,
            path_precision=2,
        )
    print(f"[vtracer] {a.src} -> {a.dst}")


if __name__ == "__main__":
    main()
