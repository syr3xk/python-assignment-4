import unittest

from analytics.analyser import TopStudentsAnalyser


class TestAnalyser(unittest.TestCase):

    def setUp(self):

        self.sample = [
            {"final_exam_score": "95"},
            {"final_exam_score": "72"},
            {"final_exam_score": "98"},
            {"final_exam_score": "55"},
            {"final_exam_score": "88"},
        ]

    def test_result_is_not_empty(self):

        analyser = TopStudentsAnalyser(self.sample)

        analyser.analyse()

        self.assertNotEqual(analyser.result, {})

    def test_total_students(self):

        analyser = TopStudentsAnalyser(self.sample)

        analyser.analyse()

        self.assertEqual(
            analyser.result["total_students"],
            5
        )

    def test_result_has_required_keys(self):

        analyser = TopStudentsAnalyser(self.sample)

        analyser.analyse()

        self.assertIn("top_10", analyser.result)

    def test_analyse_twice(self):

        analyser = TopStudentsAnalyser(self.sample)

        analyser.analyse()

        result1 = analyser.result.copy()

        analyser.analyse()

        self.assertEqual(
            analyser.result,
            result1
        )


if __name__ == "__main__":
    unittest.main()