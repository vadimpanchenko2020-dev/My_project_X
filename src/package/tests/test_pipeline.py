import json
from src.package.pipeline.processor import TextPipeline
from src.package.factories.transformers import create_status_filter
class TestTextPipeline:
    def test_parse(self, tmp_path):
        log_file = tmp_path / "log.txt"
        log_file.write_text(
        "[2026-12-07 14:32:01] [INFO] /api/users 200 120ms\n"
        "[2026-12-07 14:32:10] [ERROR] /api/users 500 234ms\n", 
        encoding="utf-8"
        )
        pipeline = TextPipeline(log_file, tmp_path / "out.json")
        result = pipeline.parse()

        assert len(result) == 2
        assert result[0] == {
            "timestamp": "2026-12-07 14:32:01",
            "level": "INFO",
            "endpoint": "/api/users",
            "status": 200,
            "duration_ms": 120,
        }

    def test_filter_with_and_without_func(self):
        good_log = {"level": "ERROR", "endpoint": "/api/users", "status": 500}
        bad_log = {"level": "INFO", "endpoint": "/api/orders", "status": 200}
        pipeline = TextPipeline("in.txt" , "out.json", filter_func = None)
        data = [good_log, bad_log]
        res_no_filter = pipeline.filter(data)
        assert len(res_no_filter) == 2
        pipeline_filtered = TextPipeline("in.txt", "out.json", filter_func=create_status_filter(500))
        res_with_filter = pipeline_filtered.filter(data)
        assert len(res_with_filter) == 1

    def test_aggregate(self):
        good1_log = {"level": "ERROR", "endpoint": "/api/users", "status": 500}
        bad_log = {"level": "INFO", "endpoint": "/api/orders", "status": 200}
        good2_log = {"level": "INFO", "endpoint": "/api/users", "status": 500}
        data = [good1_log, bad_log, good2_log]
        pipeline = TextPipeline("in.txt", "out.json")
        stats = pipeline.aggregate(data)
        assert stats == {"/api/users": 2, "/api/orders": 1}

    def test_run_full_pipeline(self, tmp_path):
        input_file = tmp_path / "input.log"
        input_file.write_text(
        "[2026-12-07 14:32:01] [INFO] /api/users 200 120ms\n"
        "[2026-12-07 14:32:10] [ERROR] /api/users 500 234ms\n"
        "[2026-12-07 14:33:02] [INFO] /api/users 500 123ms\n",
        encoding="utf-8",
        )
        output_file = tmp_path / "report.json"
        pipeline = TextPipeline(input_file, output_file, create_status_filter(500))
        result = pipeline.run()
        assert result == {"/api/users": 2}
        assert output_file.exists()
        assert json.loads(output_file.read_text(encoding="utf-8")) == result

