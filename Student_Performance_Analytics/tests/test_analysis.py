import unittest
import pandas as pd
from modules.analysis import calculate_statistics, add_screening_flags
from modules.data_loader import load_data

class TestStudentAnalytics(unittest.TestCase):
    def test_statistics_and_screening(self):
        df = pd.DataFrame({
            "StudentID": [1, 2, 3],
            "StudyTimeWeekly": [5.0, 10.0, 15.0],
            "Absences": [12, 2, 15],
            "GPA": [1.0, 3.0, 1.2],
        })
        stats = calculate_statistics(df)
        self.assertEqual(stats["n_students"], 3)
        flagged = add_screening_flags(df, gpa_threshold=1.5, absence_threshold=10)
        self.assertEqual(flagged["RiskLevel"].tolist(), ["High", "Lower", "High"])

    def test_loader_rejects_invalid_gpa(self):
        import tempfile
        from pathlib import Path
        data = pd.DataFrame({
            "StudentID": [1], "StudyTimeWeekly": [5.0],
            "Absences": [2], "GPA": [4.5]
        })
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "bad.csv"
            data.to_csv(p, index=False)
            with self.assertRaises(ValueError):
                load_data(p)

if __name__ == "__main__":
    unittest.main()
