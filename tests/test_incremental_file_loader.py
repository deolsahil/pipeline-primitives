from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from projects.incremental_file_loader.incremental_loader import load_incremental


class IncrementalFileLoaderTest(unittest.TestCase):
    def test_loader_is_idempotent_with_checkpoint(self):
        with TemporaryDirectory() as tmp:
            source = Path(tmp) / "events.jsonl"
            target = Path(tmp) / "events.csv"
            source.write_text('{"id":"1","kind":"signup"}\n{"id":"2","kind":"upgrade"}\n', encoding="utf-8")

            first_count = load_incremental(source, target)
            second_count = load_incremental(source, target)

        self.assertEqual(first_count, 2)
        self.assertEqual(second_count, 0)


if __name__ == "__main__":
    unittest.main()

