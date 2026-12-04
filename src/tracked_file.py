from pathlib import Path
import os


class TrackedFile:
    def __init__(self,fp:Path):
        self.fp = fp
        self.mtime = os.stat(self.fp).st_mtime

    def is_modified(self)->bool:
        """Say if the file has been changed."""
        new_mtime = os.stat(self.fp).st_mtime
        if new_mtime == self.mtime:
            return False
        self.mtime = new_mtime
        return True
