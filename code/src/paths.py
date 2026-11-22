"""Repository locations, so scripts work from any current directory."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'data' / 'asteria_student_data'
OUTPUTS = ROOT / 'outputs'


class Layout:
    """Sub-folders of an output directory, grouped by file type."""
    FOLDERS = ['tables', 'figures', 'models', 'predictions', 'features', 'audit', 'run']

    def __init__(self, root=OUTPUTS):
        self.root = Path(root)
        for name in self.FOLDERS:
            setattr(self, name, self.root / name)

    def make(self):
        for name in self.FOLDERS:
            getattr(self, name).mkdir(parents=True, exist_ok=True)
        return self
