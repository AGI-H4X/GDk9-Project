import unittest

from gdk9_pipeline import GDk9Pipeline, PipelineConfig
from gdk9_program import GDK9


class PipelineTests(unittest.TestCase):
    def test_pipeline_outputs_energy_and_counts(self) -> None:
        pipeline = GDk9Pipeline()
        context = {"config": PipelineConfig(allow_punctuation=True, allow_whitespace=False)}
        result = pipeline.run("Ab1!", context=context)

        self.assertEqual(result["symbol_count"], 4)
        self.assertEqual(result["energy"], 4)
        self.assertEqual(result["relation_count"], 3)

    def test_pipeline_strips_punctuation_when_disabled(self) -> None:
        pipeline = GDk9Pipeline()
        context = {"config": PipelineConfig(allow_punctuation=False, allow_whitespace=False)}
        result = pipeline.run("A!B?", context=context)

        self.assertEqual(result["symbol_count"], 2)
        self.assertEqual(result["energy"], 2)


class KernelTests(unittest.TestCase):
    def test_tokenize_keeps_function_key(self) -> None:
        kernel = GDK9()
        self.assertEqual(kernel._tokenize("F10Run"), ["F10", "R", "u", "n"])

    def test_similarity_is_bounded(self) -> None:
        kernel = GDK9()
        score = kernel.similarity("F5Reload", "F5Refresh")
        self.assertGreaterEqual(score, 0.0)
        self.assertLessEqual(score, 1.0)


if __name__ == "__main__":
    unittest.main()
