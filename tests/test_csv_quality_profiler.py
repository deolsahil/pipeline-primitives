from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from projects.csv_quality_profiler.profiler import profile_csv


class CsvQualityProfilerTest(unittest.TestCase):
    def test_profiles_nulls_and_types(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.csv"
            path.write_text("id,name,score\n1,Asha,9.5\n2,,8.0\n", encoding="utf-8")

            profile = profile_csv(path)

        self.assertEqual(profile["row_count"], 2)
        self.assertEqual(profile["columns"]["name"]["null_count"], 1)
        self.assertEqual(profile["columns"]["score"]["inferred_type"], "float")


if __name__ == "__main__":
    unittest.main()

