import json
import unittest
from io import BytesIO
from wsgiref.util import setup_testing_defaults

from src.app import application


def request(payload, method="POST", path="/api/shipping/quote"):
    data = payload if isinstance(payload, bytes) else json.dumps(payload).encode()
    env = {}
    setup_testing_defaults(env)
    env.update({"REQUEST_METHOD": method, "PATH_INFO": path,
                "CONTENT_TYPE": "application/json", "CONTENT_LENGTH": str(len(data)),
                "wsgi.input": BytesIO(data)})
    statuses = []
    body = b"".join(application(env, lambda status, headers: statuses.append(status)))
    return int(statuses[0].split()[0]), json.loads(body)


class ShippingTests(unittest.TestCase):
    def test_standard(self):
        for amount in (0, 3000, 4999):
            with self.subTest(amount=amount):
                self.assertEqual(request({"subtotal_yen": amount, "region": "standard"}),
                                 (200, {"shipping_yen": 600, "total_yen": amount + 600}))

    def test_free_shipping_boundary(self):
        for amount in (5000, 5001):
            with self.subTest(amount=amount):
                self.assertEqual(request({"subtotal_yen": amount, "region": "standard"}),
                                 (200, {"shipping_yen": 0, "total_yen": amount}))

    def test_remote(self):
        for amount in (3000, 6000):
            with self.subTest(amount=amount):
                self.assertEqual(request({"subtotal_yen": amount, "region": "remote"}),
                                 (200, {"shipping_yen": 1200, "total_yen": amount + 1200}))

    def test_missing_region(self):
        self.assertEqual(request({"subtotal_yen": 3000}), (422, {"error": "invalid_region"}))

    def test_unknown_region(self):
        self.assertEqual(request({"subtotal_yen": 3000, "region": "other"}),
                         (422, {"error": "invalid_region"}))

    def test_invalid_subtotal(self):
        for amount in (-1, 1.2, True, "100", None):
            with self.subTest(amount=amount):
                self.assertEqual(request({"subtotal_yen": amount, "region": "remote"}),
                                 (422, {"error": "invalid_subtotal"}))

    def test_wrong_method(self):
        self.assertEqual(request({}, method="PUT")[0], 405)

    def test_not_found(self):
        self.assertEqual(request({}, path="/other")[0], 404)

    def test_broken_json(self):
        self.assertEqual(request(b"{")[0], 400)


if __name__ == "__main__":
    unittest.main()
