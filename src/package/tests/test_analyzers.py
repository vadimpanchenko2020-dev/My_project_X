
from src.package.analyzer.analyzer import LogAnalyzer

class TestLogAnalyzer:
    def test_empty_analyzer(self):
        analyzer = LogAnalyzer()
        assert len(analyzer) == 0
        assert str(analyzer) == "Пустой лог"
        assert analyzer() == []

    def test_add_and_iteration(self):
        analyzer = LogAnalyzer()
        analyzer.add("первая")
        analyzer.add("вторая")
        assert len(analyzer) == 2
        assert list(analyzer) == ["первая", "вторая"]
        assert str(analyzer) == "первая\nвторая"

    def test_from_srting(self):
        text = "INFO: start\nERROR: fail"
        analyzer = LogAnalyzer.from_string(text)
        assert len(analyzer) == 2
        assert analyzer() == ["INFO: start", "ERROR: fail"]

    def test_from_file(self, tmp_path):
        log_file =  tmp_path / "test.log"
        log_file.write_text("line 1\nline 2\n", encoding="utf-8")
        analyzer = LogAnalyzer.from_file(log_file)
        assert len(analyzer) == 2
        assert analyzer() == ["line 1", "line 2"]
