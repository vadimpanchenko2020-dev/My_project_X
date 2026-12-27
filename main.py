import argparse
import sys
import logging
from src.package.pipeline.processor import TextPipeline
from src.package.analyzer.analyzer import LogAnalyzer
from src.package.decorators.tools import retry, log_and_count, measure_time
from src.package.factories.transformers import create_status_filter, create_path_filter, create_pipeline, create_level_filter

def parse_args():
    parser = argparse.ArgumentParser(description="Обработчик Логов")
    parser.add_argument("-i", "--input", required=True, help="Путь к файлу логов")
    parser.add_argument("-o", "--output", default="output.json", help="Путь для сохранения отчета")
    parser.add_argument('--level', default="INFO", help="Выбор уровня логирования")
    parser.add_argument("-m", "--mode", choices=["pipeline", "analyze"], default="pipeline")
    parser.add_argument("--log-level", default=None, help="Фильтр записей по уровню (INFO, ERROR, WARNING)")
    parser.add_argument("--status", type=int, default=None, help="Фильтр по HTTP-статусу (например, 200 или 500)")
    parser.add_argument("--path", default=None, help="Фильтр по пути запроса")
    parser.add_argument("-v", "--verbose", action="store_true", help="Подробный вывод (DEBUG)")
    return parser.parse_args()

def main():
    args = parse_args()
    logging.basicConfig(level=args.level.upper(), format=("%(asctime)s [%(levelname)s] %(message)s"))
    try:
        filters = []
        if args.log_level:
            filters.append(create_level_filter(args.log_level))
        if args.status:
            filters.append(create_status_filter(args.status))
        if args.path:
            filters.append(create_path_filter(args.path))
        combined_filter = create_pipeline(filters)
        if args.mode == "analyze":
            analyzer = LogAnalyzer.from_file(args.input)
            logging.info(f"Всего записей: {len(analyzer)} \n{analyzer}")
        else:
            pipeline = TextPipeline(args.input, args.output, filter_func=combined_filter)
            result = pipeline.run()
            logging.info(f"Результат конвейреа: {result}")
    except (FileNotFoundError,Exception) as e:
        logging.error(f"Ошибка: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()