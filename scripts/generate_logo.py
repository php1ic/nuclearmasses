import argparse
import pathlib
import sys

import cairosvg
from PIL import Image

# Project paths
PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS_DIR = PROJECT_ROOT / "assets"

# Canvas size in arbitrary SVG units.
# Probably should have picked a round number like 1000 to make other sizes simpler to calculate
CANVAS_WIDTH = 600
CANVAS_HEIGHT = 600

BACKGROUND = "#eef2ff"

BORDER_COLOUR = "#808080"
BORDER_WIDTH = 2

# LOGO APPEARANCE
CELL_SIZE = 40
GAP = CELL_SIZE // 10

# High level flag for the various alignment and border settings
DEBUG: bool = False

# https://coolors.co
# Accent Colours: Pair of colours with one primary, and a secondary that acts as a highlight
PALETTES = {
    "navy_teal": {
        "primary": "#10365A",
        "secondary": "#00A5A5",
    },
    "navy_cyan": {
        "primary": "#10365A",
        "secondary": "#06B6D4",
    },
    "navy_gold": {
        "primary": "#10365A",
        "secondary": "#D4A017",
    },
    "navy_green": {
        "primary": "#10365A",
        "secondary": "#7CB342",
    },
    "black_white": {
        "primary": "#000000",
        "secondary": "#FFFFFF",
    },
}

ACTIVE_PALETTE = "navy_gold"
PRIMARY = PALETTES[ACTIVE_PALETTE]["primary"]
SECONDARY = PALETTES[ACTIVE_PALETTE]["secondary"]

# In graphic design the brand name is called a wordmark
# To help with unique variable names, we will also use this term
SHOW_WORDMARK = False
WORDMARK = "nuclearmasses"
WORDMARK_COLOUR = PRIMARY
# Vertical distance between bottom of logo and top of wordmark
WORDMARK_GAP = 10

# Which font are we using?
# I like that the curved-ness of Montserrat contrasts with with the angular logo
FONT_FAMILY = "Montserrat, Arial, sans-serif"
FONT_SIZE = 60
FONT_WEIGHT = 600

# Alignment of the logo square
SHOW_GRID = DEBUG
GRID_COLOUR = "#d0d0d0"

# Box with a small margin around logo
SHOW_BOUNDING_BOX = DEBUG
# Margin is in grid units
BOUNDING_BOX_MARGIN = 1
BOUNDING_BOX_COLOUR = "#ff0000"
BOUNDING_BOX_WIDTH = 2

# Centre of the canvas
SHOW_CENTRE_LINES = DEBUG
CENTRE_LINE_COLOUR = "#00aa00"


def create_logo() -> list[str]:
    # Define the shape of the logo
    # The first container is used to draw the squares, the second to change the fill colour
    # The first one must therefore contain all squares that make up the logo
    # Complete logo shape
    rows = {
        0: [0],
        1: [1],
        2: [2, 3],
        3: [3, 4],
        4: [4, 5, 6],
        5: [5, 6, 7, 8],
        6: [7, 8, 9, 10],
        7: [8, 9, 10, 11],
        8: [10, 11],
    }

    # Highlighted squares
    highlight_rows = {
        4: [5],
        5: [6, 7],
        6: [8],
    }

    # Convert logo units to coordinates
    tiles = [(x, y) for y, xs in rows.items() for x in xs]
    highlight_tiles = {(x, y) for y, xs in highlight_rows.items() for x in xs}

    # Geometry calculations so items are correctly placed
    step = CELL_SIZE + GAP

    max_x = max(x for x, _ in tiles)
    max_y = max(y for _, y in tiles)

    logo_width = (max_x + 1) * step - GAP
    logo_height = (max_y + 1) * step - GAP

    wordmark_height = FONT_SIZE if SHOW_WORDMARK else 0

    x_offset = (CANVAS_WIDTH - logo_width) / 2
    logo_centre_x = x_offset + logo_width / 2

    total_logo_height = logo_height + (WORDMARK_GAP + wordmark_height)
    icon_top_y = (CANVAS_HEIGHT - total_logo_height) / 2
    text_y = icon_top_y + logo_height + WORDMARK_GAP + FONT_SIZE

    # Construct the SVG via a list of strings we will concatenate then write to file
    svg: list[str] = []

    # Header
    svg.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="{CANVAS_WIDTH}" '
        f'height="{CANVAS_HEIGHT}" '
        f'viewBox="0 0 {CANVAS_WIDTH} {CANVAS_HEIGHT}">'
    )

    # Canvas/background colour
    svg.append(
        f"<rect "
        f'x="0" '
        f'y="0" '
        f'width="{CANVAS_WIDTH}" '
        f'height="{CANVAS_HEIGHT}" '
        f'fill="{BACKGROUND}" '
        f'stroke="{BORDER_COLOUR}" '
        f'stroke-width="{BORDER_WIDTH}" />'
    )

    # Optionally draw centre lines of the canvas
    if SHOW_CENTRE_LINES:
        x_centre = CANVAS_WIDTH / 2
        y_centre = CANVAS_HEIGHT / 2

        svg.append(
            f"<line "
            f'x1="{x_centre}" '
            f'y1="0" '
            f'x2="{x_centre}" '
            f'y2="{CANVAS_HEIGHT}" '
            f'stroke="{CENTRE_LINE_COLOUR}" '
            f'stroke-width="1" />'
        )

        svg.append(
            f"<line "
            f'x1="0" '
            f'y1="{y_centre}" '
            f'x2="{CANVAS_WIDTH}" '
            f'y2="{y_centre}" '
            f'stroke="{CENTRE_LINE_COLOUR}" '
            f'stroke-width="1" />'
        )

    # Optionally draw a grid to help place squares that create the logo
    if SHOW_GRID:
        svg.append('<g id="grid">')

        margin = step
        x = x_offset - margin

        while x <= x_offset + logo_width + margin:
            svg.append(
                f"<line "
                f'x1="{x}" '
                f'y1="{icon_top_y - margin}" '
                f'x2="{x}" '
                f'y2="{icon_top_y + logo_height + margin}" '
                f'stroke="{GRID_COLOUR}" '
                f'stroke-width="1" />'
            )
            x += step

        y = icon_top_y - margin

        while y <= icon_top_y + logo_height + margin:
            svg.append(
                f"<line "
                f'x1="{x_offset - margin}" '
                f'y1="{y}" '
                f'x2="{x_offset + logo_width + margin}" '
                f'y2="{y}" '
                f'stroke="{GRID_COLOUR}" '
                f'stroke-width="1" />'
            )
            y += step

        svg.append("</g>")

    # Optionally put a border around the logo to help with alignment
    if SHOW_BOUNDING_BOX:
        margin = BOUNDING_BOX_MARGIN * step

        svg.append(
            f"<rect "
            f'x="{x_offset - margin}" '
            f'y="{icon_top_y - margin}" '
            f'width="{logo_width + (2 * margin)}" '
            f'height="{logo_height + (2 * margin)}" '
            f'fill="none" '
            f'stroke="{BOUNDING_BOX_COLOUR}" '
            f'stroke-width="{BOUNDING_BOX_WIDTH}" />'
        )

    # Place the squares to create the logo
    svg.append('<g id="logo">')

    for col, row in tiles:
        colour = SECONDARY if (col, row) in highlight_tiles else PRIMARY

        px = x_offset + col * step
        py = icon_top_y + logo_height - CELL_SIZE - row * step

        svg.append(f'<rect x="{px}" y="{py}" width="{CELL_SIZE}" height="{CELL_SIZE}" fill="{colour}" />')

    svg.append("</g>")

    # Optionally write the module name below the logo
    if SHOW_WORDMARK:
        svg.append(
            f"<text "
            f'x="{logo_centre_x}" '
            f'y="{text_y}" '
            f'font-family="{FONT_FAMILY}" '
            f'font-size="{FONT_SIZE}" '
            f'font-weight="{FONT_WEIGHT}" '
            f'fill="{WORDMARK_COLOUR}" '
            f'text-anchor="middle">'
            f"{WORDMARK}"
            f"</text>"
        )

    # Footer
    svg.append("</svg>")

    return svg


def svg2png(svg_file: pathlib.Path, sizes: list[int] | None = None, overwrite: bool = False) -> None:
    """
    Convert SVG file into PNGs of various sizes.
    """
    if not sizes:
        sizes = [16, 32, 64, 256, 128, 1024]

    if not svg_file.is_file():
        raise FileNotFoundError(f"SVG file not found: {svg_file}")

    if svg_file.suffix.lower() != ".svg":
        raise ValueError(f"Expected an SVG file: {svg_file}")

    for size in sizes:
        output_path = svg_file.parent / f"{size}_{svg_file.stem}.png"

        if output_path.exists() and not overwrite:
            print(f"Skipping existing file: {output_path.name}")
            continue

        cairosvg.svg2png(
            url=str(svg_file),
            write_to=str(output_path),
            output_width=size,
            output_height=size,
        )


def create_favicon(png_path: pathlib.Path, overwrite: bool = False) -> None:
    """
    Create an ICO favicon from a PNG image.
    """
    png_path = pathlib.Path(png_path)

    if not png_path.is_file():
        raise FileNotFoundError(f"PNG file not found: {png_path}")

    if png_path.suffix.lower() != ".png":
        raise ValueError(f"Expected a PNG file: {png_path}")

    output_path = png_path.with_suffix(".ico")

    if output_path.exists() and not overwrite:
        print(f"Skipping existing file: {output_path.name}")
        return

    with Image.open(png_path) as image:
        image.save(
            output_path,
            format="ICO",
            sizes=[(16, 16), (32, 32), (48, 48), (64, 64)],
        )

    print(f"Created: {output_path.name}")


def parse_args():
    parser = argparse.ArgumentParser(description="Generate logo files in the current or specified directory.")

    # To avoid accidental overwrites we will use a special option to create asset files
    # OR, the user can set an output directory of their choice.
    destination = parser.add_mutually_exclusive_group()

    destination.add_argument("--assets", action="store_true", help="Output to the project's assets directory.")

    destination.add_argument(
        "--output", type=pathlib.Path, metavar="DIRECTORY", help="Specify a custom output directory."
    )

    # More configuration to avoid accidental overwrites
    parser.add_argument("--force", action="store_true", help="Allow overwriting existing files.")

    return parser.parse_args()


def main():
    args = parse_args()

    # Determine output directory
    if args.assets:
        output_dir = ASSETS_DIR
    elif args.output:
        output_dir = args.output.expanduser().resolve()
    else:
        output_dir = pathlib.Path.cwd()

    # Create the output directory if necessary
    output_dir.mkdir(parents=True, exist_ok=True)

    # Check for existing files unless --force is specified
    if not args.force:
        expected_files = [
            "logo.svg",
        ]

        existing_files = [filename for filename in expected_files if (output_dir / filename).exists()]

        if existing_files:
            print(f"Error: The following files already exist in {output_dir}:")

            for filename in existing_files:
                print(f"  - {filename}")

            print("\nUse --force to overwrite existing files.")
            sys.exit(1)

    # Generate the logo
    file_contents: list[str] = create_logo()

    # SVG file
    svg_output_file = output_dir / pathlib.Path("logo.svg")

    # Write the SVG
    print(f"Generating logo in: {output_dir}")
    svg_output_file.write_text("\n".join(file_contents), encoding="utf-8")
    print(f"Logo files generated successfully in: {output_dir}")
    # Create various size pngs
    svg2png(svg_output_file)
    # Create a favicon
    create_favicon(output_dir / pathlib.Path("1024_logo.png"))


if __name__ == "__main__":
    main()
