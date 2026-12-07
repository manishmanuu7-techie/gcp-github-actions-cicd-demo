
import unittest
from app import app


class FlaskApplicationTests(unittest.TestCase):

    def setUp(self):

        app.config.update(
            TESTING=True,
            SECRET_KEY="cloudmart-test-secret",
            SESSION_COOKIE_SECURE=False
        )

        self.client = app.test_client()

    # Test 1: Homepage
    def test_home_page(self):

        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"CloudMart", response.data)
        self.assertIn(b"Explore products", response.data)

    # Test 2: Health endpoint
    def test_health_endpoint(self):

        response = self.client.get("/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["status"], "UP")

    # Test 3: Version endpoint
    def test_version_endpoint(self):

        response = self.client.get("/version")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["version"], "1.0.0")

    # Test 4: Product catalogue
    def test_products_api(self):

        response = self.client.get("/api/products")

        self.assertEqual(response.status_code, 200)
        self.assertGreater(response.json["total"], 0)

        self.assertIn(
            "MacBook Air",
            [product["name"] for product in response.json["products"]]
        )

    # Test 5: Add product to cart
    def test_add_to_cart(self):

        response = self.client.post(
            "/api/cart/add",
            json={"product_id": 1}
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["cart_count"], 1)

    # Test 6: Add invalid product
    def test_add_invalid_product(self):

        response = self.client.post(
            "/api/cart/add",
            json={"product_id": 999}
        )

        self.assertEqual(response.status_code, 404)

    # Test 7: Cart details
    def test_cart_details(self):

        self.client.post(
            "/api/cart/add",
            json={"product_id": 1, "quantity": 2}
        )

        response = self.client.get("/api/cart")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["cart_count"], 2)
        self.assertEqual(len(response.json["items"]), 1)

    # Test 8: Update cart quantity
    def test_update_cart(self):

        self.client.post(
            "/api/cart/add",
            json={"product_id": 1}
        )

        response = self.client.post(
            "/api/cart/update",
            json={
                "product_id": 1,
                "quantity": 3
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["cart_count"], 3)

    # Test 9: Remove product from cart
    def test_remove_from_cart(self):

        self.client.post(
            "/api/cart/add",
            json={"product_id": 1}
        )

        response = self.client.post(
            "/api/cart/remove",
            json={"product_id": 1}
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["cart_count"], 0)


if __name__ == "__main__":
    unittest.main()
