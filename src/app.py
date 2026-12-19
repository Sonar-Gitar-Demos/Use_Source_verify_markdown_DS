"""ローカル実行用 WSGI アプリ。起動: python3 -m src.app"""

import json
from http import HTTPStatus
from wsgiref.simple_server import make_server

from .shipping import InvalidOrder, quote


def application(environ, start_response):
    def reply(status, payload, extra=()):
        body = json.dumps(payload).encode("utf-8")
        headers = [("Content-Type", "application/json"), ("Content-Length", str(len(body)))]
        start_response(f"{status} {HTTPStatus(status).phrase}", headers + list(extra))
        return [body]

    if environ["PATH_INFO"] != "/api/shipping/quote":
        return reply(404, {"error": "not_found"})
    if environ["REQUEST_METHOD"] != "POST":
        return reply(405, {"error": "method_not_allowed"}, [("Allow", "POST")])
    try:
        size = int(environ.get("CONTENT_LENGTH") or 0)
        if not 0 < size <= 16384:
            return reply(400, {"error": "invalid_body"})
        order = json.loads(environ["wsgi.input"].read(size).decode("utf-8"))
    except (ValueError, RecursionError):
        return reply(400, {"error": "invalid_json"})
    try:
        result = quote(order)
    except InvalidOrder as exc:
        return reply(422, {"error": str(exc)})
    return reply(200, result)


if __name__ == "__main__":
    with make_server("127.0.0.1", 8080, application) as server:
        print("Shipping API: http://127.0.0.1:8080")
        server.serve_forever()
