import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.pricing import calculate
from scripts.listing_lint import inspect_title
from scripts.ad_metrics import summarize
from scripts.review_stats import summarize as review_summary


class IndonesiaEditionTests(unittest.TestCase):
    def test_pricing_idr_and_fixed_fee_allocation(self):
        r = calculate(250000, 120000, 9, 0, 1250, units_per_order=1)
        self.assertEqual(r["currency"], "IDR")
        self.assertEqual(r["fixed_fee_per_unit_idr"], 1250)

    def test_pricing_rejects_missing_fee_as_non_numeric(self):
        with self.assertRaises(TypeError):
            calculate(250000, 120000, None, 0, 1250)

    def test_pricing_target_price(self):
        r = calculate(250000, 120000, 9, 0, 1250, target_margin=20)
        self.assertIsNotNone(r["target_price_idr"])

    def test_platform_keys(self):
        self.assertEqual(inspect_title("Produk rumah tangga", "shopee_id")["platform"], "shopee_id")
        with self.assertRaises(ValueError):
            inspect_title("Produto", "mercadolivre")

    def test_title_limit_is_optional_not_assumed(self):
        r = inspect_title("Produk", "tiktok_shop_id")
        self.assertFalse(r["platform_limit_verified"])

    def test_ad_roas_uses_attributed_gmv(self):
        r = summarize(10000, 50000, orders=2, clicks=20, impressions=1000)
        self.assertEqual(r["roas"], 5.0)

    def test_ad_zero_spend(self):
        self.assertIsNone(summarize(0, 1000)["roas"])

    def test_reviews(self):
        r = review_summary([{"rating": "5"}, {"rating": "2"}, {"rating": "4"}])
        self.assertEqual(r["total"], 3)
        self.assertEqual(r["negative_count"], 1)

    def test_empty_reviews(self):
        self.assertEqual(review_summary([])["total"], 0)


if __name__ == "__main__":
    unittest.main()
