from src.package.factories.transformers import create_level_filter, create_path_filter, create_pipeline, create_status_filter


class TestFactories:
    def test_filters_correctly(self):
        level_f = create_level_filter("ERROR")
        path_f = create_path_filter("/api/users")
        status_f = create_status_filter(500)

        good_log = {"level": "ERROR", "endpoint": "/api/users", "status": 500}
        bad_log = {"level": "INFO", "endpoint": "/api/orders", "status": 200}

        assert level_f(good_log)
        assert not path_f(bad_log)

    def test_pipeline_and_empty_input(self):
        pipeline = create_pipeline([create_status_filter(500)])
        assert not pipeline({})