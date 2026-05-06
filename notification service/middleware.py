from flask import request
import time

def logging_middleware(app):

    @app.before_request
    def start_timer():
        request.start_time = time.time()

    @app.after_request
    def log_request(response):
        duration = time.time() - request.start_time

        print(f"""
METHOD: {request.method}
PATH: {request.path}
STATUS: {response.status}
TIME: {duration:.4f}s
""")

        return response