import json
from src.package.decorators.tools import retry, log_and_count, measure_time
class TextPipeline:
    def __init__(self, input_path, output_path, filter_func=None):
        self.input_path = input_path
        self.output_path = output_path
        self.filter_func = filter_func
    
    @retry(times=3)
    @measure_time
    @log_and_count
    def parse(self) -> list:
        parsed = []
        with open(self.input_path, encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split()
                p = {
                    "timestamp": f"{parts[0]} {parts[1]}".strip("[]"),
                    "level": parts[2].strip("[]"),
                    "endpoint": parts[3],
                    "status": int(parts[4]),
                    "duration_ms": int(parts[5].rstrip("ms")),
                }
                parsed.append(p)
        return parsed

    @log_and_count
    def filter(self, parsed_data):
        filtered = []
        if self.filter_func is None:
            return parsed_data
        else:
            for item in parsed_data:
                if self.filter_func(item):
                    filtered.append(item)
        return filtered

    @log_and_count
    def aggregate(self, filtered_data):
        stats = {}
        for item in filtered_data:
            key = item["endpoint"]
            stats[key] = stats.get(key, 0) + 1
        return stats

    @retry(times=3)
    @measure_time
    def save(self, stats):
        with open(self.output_path, "w", encoding="utf-8") as file:
            json.dump(stats, file, ensure_ascii=False, indent=2)

    @measure_time
    def run(self):
        parsed = self.parse()
        filtered = self.filter(parsed)
        stats = self.aggregate(filtered)
        self.save(stats)
        return stats

    