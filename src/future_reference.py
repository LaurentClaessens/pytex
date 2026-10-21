# Copyright 2015-2017, 2019-2020, 2026
# Laurent Claessens
# contact : laurent@claessens-donadello.eu

from pathlib import Path

from colorama import Fore
from colorama import Style

from pytex.src.utilities import ColorOutput

"""Abstraction around a future reference."""


class FutureReference:
    """Represent a reference to the future."""
    def __init__(self, tested_label, label_line, ref_line,
                 myRequest, hexdigest):
        """Initialize."""
        self.tested_label = tested_label
        self.label_line = label_line
        self.ref_line = ref_line
        self.concerned_files:list[Path] = [self.label_line.filename,
                                self.ref_line.filename]
        self.hexdigest = hexdigest

        if self.hexdigest in myRequest.ok_hash:
            raise ValueError(f"__init__ : {self.hexdigest}")

    def output(self):
        """Print self."""
        linenumber = self.ref_line.linenumber
        rel_path = self.ref_line.filename
        filepath = rel_path
        with ColorOutput("green"):
            print(f"+{linenumber}  {filepath}")
        colored_label = Fore.MAGENTA + self.tested_label + Style.RESET_ALL
        str_line = self.ref_line.string
        print(str_line.replace(self.tested_label, colored_label))

        # Not test if ref_line.filename is already in concerned_files.
        # Thus the myRequest.append lines will appear
        # by pairs of linked files.

        print("")
        linenumber = self.label_line.linenumber
        filepath = self.label_line.filename
        with ColorOutput("yellow"):
            print(f"+{linenumber}  {filepath}")

        str_line = self.label_line.string


        print(str_line.replace(self.tested_label, colored_label))

        print("hash: ", self.hexdigest)
