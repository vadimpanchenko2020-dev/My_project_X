       
import functools
import random
import logging
import time

def retry(times=3):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == times - 1:
                        raise e
        return wrapper
    return decorator

logging.basicConfig(level="DEBUG")

def log_and_count(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.count_calls += 1
        logging.debug(f"{func.__name__}, {args}")
        return func(*args, **kwargs)
    wrapper.count_calls = 0
    return wrapper

def measure_time(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        res = end - start
        logging.debug(f'{res:.4f}')
        return result
    return wrapper