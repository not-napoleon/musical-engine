# Python script to load images into the zola directory structure

import click
import pathlib

index_tempalte = """
+++
title = "{}"
description = ""
date = {}
[taxonomies]
tags = []
[extra]
thumbnail = "{}"
+++

{{% <img src="{}"> %}}
{{% </img> %}}
"""

def parse_filename(filename: str) -> (str, str):
    parts = filename.split(" - ")
    if (parts[0].lower() == "gallery"):
        date = parts[1]
        title = parts[2]
    else:
        # apparently at some point, I changed my file name convention
        date = parts[0]
        title = parts[1]
    date = f'{date[0:4]}-{date[4:6]}-{date[6:8]}'
    return (date, title)

def kebab_case(s: str) -> str:
    return s.lower().replace(" ", "-")

@click.command()
@click.argument('source', type=click.Path(exists=True, file_okay=False, dir_okay=True, readable=True, path_type=pathlib.Path))
@click.argument('target', type=click.Path(exists=True, file_okay=False, dir_okay=True, writable=True, path_type=pathlib.Path))
def load_images(source, target):
    count = 0
    for file in source.iterdir():
        if file.suffix != ".jpg":
            continue
        count += 1
        (date, title) = parse_filename(file.stem)
        page_path: pathlib.Path = target / kebab_case(title)
        if page_path.exists():
            print("{} already exists, skipping".format(title))
            continue
        print("{}, {}, {}".format(date, title, page_path))
        page_path.mkdir()
        file.copy_into(page_path, preserve_metadata=True)
        index_file = page_path / "index.md"
        index_file.write_text(index_tempalte.format(title, date, file.name, file.name))
    print("{} images loaded".format(count))

if __name__ == "__main__":
    load_images()
