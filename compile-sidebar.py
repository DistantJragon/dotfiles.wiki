#!/usr/bin/python3
# This script compiles the sidebar for the wiki.
# Readers navigate the wiki using the sidebar.
# The sidebar uses Github's markdown format.
# The wiki is hosted on Github.
# This script goes through the files and directories in this repository to compile the sidebar.

from __future__ import annotations

import os
from typing import override

wiki_root = "https://github.com/DistantJragon/.dotfiles/wiki"
sidebar_file_name = "_Sidebar.md"
sidebar_file = open(sidebar_file_name, "w")
home_link_text = "Dotfiles Home"

# Directories and files can either start with a number or not. If they start with a number, they are ordered.
# Unordered directories and files are sorted alphabetically.

# This variable controls if the script should respect the order.
# If this is set to False, all directories will be sorted alphabetically.
respect_order = True

# This variable controls the order number separator.
order_number_separator = "-"

# This variable controls if the order number should be removed from the directory name.
remove_order_number = True

# This variable controls whether ordered items appear first or last.
ordered_directories_first = True

indentation = "  "


class DirectoryItem:
    def __init__(self, name: str, path: str, items: list[DirectoryItem] | None):
        self.name: str = name
        # Need to replace \ with /
        # Need to remove the ./ from the path.
        self.path: str = path.replace("\\", "/")[2:]
        self.items: list[DirectoryItem] | None = items

    def directory_tree_str(self, depth: int = 0) -> str:
        name_print = self.name + "/" if self.items is not None else self.name
        final_str: str = indentation * depth + f"{name_print}\n"
        if self.items is None:
            return final_str
        for directory in self.items:
            final_str += directory.directory_tree_str(depth + 1)
        return final_str

    @override
    def __str__(self, depth: int = 0) -> str:
        return self.directory_tree_str()[:-1]

    def filter_order_number(self) -> str:
        if (
            order_number_separator in self.name
            and self.name.split(order_number_separator, 1)[0].isdigit()
        ):
            return self.name.split(" ", 1)[1]
        return self.name

    def sort_items(self):
        if self.items is None:
            return
        if respect_order:
            ordered_items: list[DirectoryItem] = []
            unordered_items: list[DirectoryItem] = []
            for item in self.items:
                if (
                    order_number_separator in item.name
                    and item.name.split(order_number_separator, 1)[0].isdigit()
                ):
                    ordered_items.append(item)
                else:
                    unordered_items.append(item)

            ordered_items.sort(
                key=lambda x: int(x.name.split(order_number_separator)[0])
            )

            unordered_items.sort(key=lambda x: x.name)

            self.items.clear()
            if ordered_directories_first:
                self.items.extend(ordered_items)
                self.items.extend(unordered_items)
            else:
                self.items.extend(unordered_items)
                self.items.extend(ordered_items)

        elif remove_order_number:
            self.items.sort(key=lambda x: x.filter_order_number())
        else:
            self.items.sort(key=lambda x: x.name)

        for directory in self.items:
            directory.sort_items()

    def get_link(self) -> str:
        # name_print = self.name if remove_order_number else self.filter_order_number()
        # url_path = f"{wiki_root}/{self.path}"
        # if self.items is None:
        #     return f'<a href="{url_path}">{name_print}</a>'
        # else:
        #     directory_file = f"{self.path}/{self.name}.md"
        #     if os.path.exists(directory_file):
        #         return f'{name_print} <a href="{url_path}/{self.name}.md">(Home)</a>'
        #     return name_print
        #
        # GitHub wiki links work differently than the above code expects.
        # All wiki pages are hosted at f"{wiki_root}/{self.name}" without the .md extension.

        name_print = self.name if remove_order_number else self.filter_order_number()
        name_url = self.name.split(".")[0]
        url_path = f"{wiki_root}/{name_url}"
        if self.items is None:
            return f'<a href="{url_path}">{name_print}</a>'
        else:
            directory_file = f"{self.path}/{self.name}.md"
            if os.path.exists(directory_file):
                return f'{name_print} <a href="{url_path}">(Home)</a>'
            return name_print

    def write_to_sidebar(self, depth: int = 0):
        if self.items is None:
            _ = sidebar_file.write(
                indentation * depth + self.get_link() + "<br>\n")
        else:
            # make a details block for the directory
            # if the directory has a file with same name, link to it in the summary
            _ = sidebar_file.write(
                indentation * depth
                + "<details><summary>"
                + self.get_link()
                + "</summary>\n"
            )
            for item in self.items:
                if item.name == self.name + ".md":
                    continue
                item.write_to_sidebar(depth + 1)
            _ = sidebar_file.write(indentation * depth + "</details>\n")


# This function returns a list of files and directories.
def get_directory_items(directory: str) -> list[DirectoryItem]:
    directory_items: list[DirectoryItem] = []
    for de in os.scandir(directory):
        if de.name.startswith("."):
            continue
        elif de.is_dir():
            directory_items.append(
                DirectoryItem(de.name, de.path, get_directory_items(de.path))
            )
        else:
            directory_items.append(DirectoryItem(de.name, de.path, None))

    return directory_items


repo_file_tree: DirectoryItem = DirectoryItem(
    "Wiki", "./", get_directory_items("."))

if repo_file_tree.items is None:
    exit(1)

# This function
# def make_directory_block(directory: DirectoryItem | list[DirectoryItem]) -> str:

repo_file_tree.sort_items()

# Remove all files from the first level of the tree
repo_file_tree.items = [
    item for item in repo_file_tree.items if item.items is not None]

print(repo_file_tree)

# Write the starting Home.md link to the sidebar
_ = sidebar_file.write(f"[{home_link_text}]({wiki_root})\n")

# Write the rest of the sidebar
for item in repo_file_tree.items:
    item.write_to_sidebar()

sidebar_file.close()
