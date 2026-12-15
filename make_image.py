# imports
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from classes import TasksMenu


def get_font(family: str, size: int) -> ImageFont.FreeTypeFont | None:
    font_path = str(Path(__file__).resolve().parent / "Fonts" / f"{family}.ttf")
    try:
        return ImageFont.truetype(font_path, size=size)
    except OSError:
        print(f"ERROR: Missing font in: {font_path}")
        return None


def tick_mark_image(box_length: int) -> Image.Image:
    tick_mark_im = Image.new("RGBA", (box_length, box_length), color=(255, 255, 255, 0))
    draw = ImageDraw.Draw(tick_mark_im)

    line_coordinates = [ # (x, y)
        (box_length * 0.2, box_length * 0.5), 
        (box_length * 0.4, box_length * 0.8), 
        (box_length * 0.8, box_length * 0.2)
        ]
    line_width = int(0.1 * box_length)
    draw.line(xy=line_coordinates, width=line_width, joint="curve", fill="white")
    
    return tick_mark_im


def checkbox_image(box_length: int, checked: bool) -> Image.Image: 
    tick_length = int(box_length * 0.80)

    checkbox_im = Image.new("RGBA", (box_length, box_length), color=(255, 255, 255, 0))
    draw = ImageDraw.Draw(checkbox_im)

    fill_color = "green" if checked else None
    border_width =  int((box_length - tick_length) * 0.5)
    border_radius = int(box_length * 0.2)
    draw.rounded_rectangle(
        xy=[(0, 0), (box_length, box_length)], 
        fill=fill_color, 
        width=border_width, 
        radius=border_radius,
        outline="gray"
        )

    if checked:
        tick = tick_mark_image(tick_length)
        tick_position = (border_width, border_width)
        checkbox_im.paste(tick, box=tick_position, mask=tick)

    return checkbox_im


def tasks_image(tasks: TasksMenu) -> Image.Image | None:
    COLUMN_HEIGHT = 70
    FONT_SIZE = COLUMN_HEIGHT - 20
    WIDTH_PADDING = 120
    HEIGHT_PADDING = 80
    BOX_LENGTH = 60
    BOX_COLUMN_POSITION = 10
    TEXT_COLUMN_POSITION = BOX_COLUMN_POSITION + BOX_LENGTH + 20

    title_font = get_font(family="ComicRelief-Bold", size=FONT_SIZE + 10)
    text_font = get_font(family="CourierPrime-Regular", size=FONT_SIZE)
    if title_font is None or text_font is None:
        return None

    width = max(int(text_font.getlength(task.name)) for task in tasks) + WIDTH_PADDING
    height = COLUMN_HEIGHT * len(tasks) + HEIGHT_PADDING
    
    im = Image.new("RGB", (width, height), (50, 50, 50))
    draw = ImageDraw.Draw(im)
    draw.text(xy=(TEXT_COLUMN_POSITION, 0), text="TODO", font=title_font)

    for task, y_pos in zip(tasks, range(80, height, COLUMN_HEIGHT)):
        box_position = (BOX_COLUMN_POSITION, y_pos)
        checkbox = checkbox_image(BOX_LENGTH, checked=task.marked) 
        im.paste(checkbox, box=box_position, mask=checkbox)
        draw.text(xy=(TEXT_COLUMN_POSITION, y_pos + 5), text=task.name, font=text_font)
    return im
