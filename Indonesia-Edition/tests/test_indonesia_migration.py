from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIX = ROOT / "tests" / "fixtures"
sys.path.insert(0, str(ROOT / "shared"))
from locale_numbers import parse_localized_number


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


class IndonesiaMigrationTests(unittest.TestCase):
    def test_idr_locale_parsing(self):
        self.assertEqual(parse_localized_number("Rp 1.234.567"), 1234567)
        self.assertEqual(parse_localized_number("IDR 1.234.567,00"), 1234567)
        self.assertEqual(parse_localized_number("1.234.567,89"), 1234567.89)
        self.assertEqual(parse_localized_number("1,234,567"), 1234567)
        self.assertEqual(parse_localized_number("12,5"), 12.5)

    def test_market_parser_keeps_missing_revenue_missing_by_default(self):
        parser = load_module("market_parser", ROOT / "Agents/01_Market_Research_Agent/scripts/shaduola_parser.py")
        rows = parser.read_rows(str(FIX / "indonesia_market_export.csv"))
        mapping = parser.build_column_map(list(rows[0].keys()))
        items = parser.normalize(rows, mapping, locale="id-ID")
        self.assertEqual(items[0]["price"], 1234567)
        self.assertIsNone(items[1]["monthly_revenue"])
        estimated = parser.normalize(rows, mapping, locale="id-ID", estimate_revenue=True)
        self.assertTrue(estimated[1]["monthly_revenue_is_estimate"])

    def test_market_metrics_report_idr_and_revenue_coverage(self):
        parser = load_module("market_parser2", ROOT / "Agents/01_Market_Research_Agent/scripts/shaduola_parser.py")
        metrics = load_module("market_metrics", ROOT / "Agents/01_Market_Research_Agent/scripts/market_metrics.py")
        rows = parser.read_rows(str(FIX / "indonesia_market_export.csv"))
        mapping = parser.build_column_map(list(rows[0].keys()))
        items = parser.normalize(rows, mapping, locale="id-ID")
        cap = metrics.market_capacity(items)
        self.assertEqual(cap["revenue_missing_count"], 2)
        report = metrics.render_md({"meta": {"source_file": "synthetic.csv"}, "market_capacity": cap})
        self.assertIn("Rp ", report)
        self.assertIn("销售额覆盖率", report)

    def test_shopee_pricing_requires_commission_and_tax(self):
        script = ROOT / "Agents/02_Product_Strategy_Agent/scripts/sku_pricing.py"
        ok = subprocess.run([sys.executable, str(script), "calc", "--platform", "shopee_id",
                             "--price", "250000", "--cost", "120000", "--commission", "9", "--tax", "0", "--json"],
                            text=True, capture_output=True)
        self.assertEqual(ok.returncode, 0, ok.stderr)
        data = json.loads(ok.stdout)
        self.assertEqual(data["currency"], "IDR")
        self.assertEqual(data["fixed_fee_order_applied"], 1250)
        missing = subprocess.run([sys.executable, str(script), "calc", "--platform", "shopee_id",
                                  "--price", "250000", "--cost", "120000", "--tax", "0"],
                                 text=True, capture_output=True)
        self.assertNotEqual(missing.returncode, 0)
        self.assertIn("[INPUT_MISSING]", missing.stderr + missing.stdout)

    def test_tiktok_shop_requires_fixed_fee_input(self):
        script = ROOT / "Agents/02_Product_Strategy_Agent/scripts/sku_pricing.py"
        missing = subprocess.run([sys.executable, str(script), "calc", "--platform", "tiktok_shop_id",
                                  "--price", "250000", "--cost", "120000", "--commission", "5", "--tax", "0"],
                                 text=True, capture_output=True)
        self.assertNotEqual(missing.returncode, 0)
        self.assertIn("fixed_fee", missing.stderr + missing.stdout)
        ok = subprocess.run([sys.executable, str(script), "calc", "--platform", "tiktok_shop_id",
                             "--price", "250000", "--cost", "120000", "--commission", "5", "--tax", "0",
                             "--fixed-fee", "0", "--creator-commission", "8", "--json"],
                            text=True, capture_output=True)
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertEqual(json.loads(ok.stdout)["creator_commission_pct_applied"], 8)

    def test_title_linter_accepts_only_indonesia_platform_keys(self):
        script = ROOT / "Agents/03_Listing_Creative_Agent/scripts/title_lint.py"
        ok = subprocess.run([sys.executable, str(script), "Skuter Listrik Lipat 500W",
                             "--platform", "shopee_id", "--json"], text=True, capture_output=True)
        self.assertEqual(ok.returncode, 0, ok.stderr)
        bad = subprocess.run([sys.executable, str(script), "Electric Scooter",
                              "--platform", "mercadolivre"], text=True, capture_output=True)
        self.assertNotEqual(bad.returncode, 0)

    def test_ad_calculator_requires_account_fees(self):
        script = ROOT / "Agents/06_Advertising_Optimization_Agent/scripts/ad_metrics.py"
        ok = subprocess.run([sys.executable, str(script), "calc", "--platform", "tiktok_shop_id",
                             "--price", "250000", "--product-cost", "120000", "--commission", "5",
                             "--fixed-fee", "0", "--tax", "0", "--creator-commission", "8", "--json"],
                            text=True, capture_output=True)
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertEqual(json.loads(ok.stdout)["currency"], "IDR")

    def test_ad_diagnosis_requires_attributed_gmv_column(self):
        script = ROOT / "Agents/06_Advertising_Optimization_Agent/scripts/ad_metrics.py"
        ok = subprocess.run([sys.executable, str(script), "diagnose", "--platform", "shopee_id",
                             "--file", str(FIX / "indonesia_ad_report.csv"), "--price", "250000",
                             "--product-cost", "120000", "--commission", "9", "--tax", "0", "--json"],
                            text=True, capture_output=True)
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertEqual(json.loads(ok.stdout)["currency"], "IDR")

    def test_review_stats_reads_indonesian_columns(self):
        script = ROOT / "Agents/07_Review_Analysis_Agent/scripts/review_stats.py"
        result = subprocess.run([sys.executable, str(script), "--file", str(FIX / "indonesia_reviews.csv"),
                                 "--points", str(FIX / "indonesia_selling_points.csv"), "--format", "json"],
                                text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data["reviews"]["total"], 4)
        self.assertEqual(data["selling_points"]["rows"][0]["strength"], "tinggi")

    def test_image_checker_accepts_indonesia_platforms(self):
        try:
            from PIL import Image
        except ImportError:
            self.skipTest("Pillow is not installed")
        script = ROOT / "Agents/04_Product_Image_Agent/scripts/check_main_image.py"
        with tempfile.TemporaryDirectory() as tmp:
            image_path = Path(tmp) / "sample.png"
            Image.new("RGB", (400, 400), "white").save(image_path)
            result = subprocess.run([sys.executable, str(script), str(image_path), "--platform", "shopee_id", "--json"],
                                    text=True, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            data = json.loads(result.stdout)
            self.assertFalse(data["certification"])

    def test_video_timing_has_no_brazil_platform_keys(self):
        script = ROOT / "Agents/05_Product_Video_Agent/scripts/video_timing.py"
        with tempfile.TemporaryDirectory() as tmp:
            script_path = Path(tmp) / "voice.txt"
            script_path.write_text("Produk ini mudah digunakan\nCocok untuk kebutuhan harian", encoding="utf-8")
            result = subprocess.run([sys.executable, str(script), "--script", str(script_path),
                                     "--target", "tiktok_shop_id15", "--format", "json"],
                                    text=True, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            data = json.loads(result.stdout)
            self.assertEqual(data["meta"]["target"], 15)

    def test_platform_fee_config_has_only_two_active_platforms(self):
        config = json.loads((ROOT / "Agents/02_Product_Strategy_Agent/scripts/platform_fees.json").read_text(encoding="utf-8"))
        keys = {key for key in config if not key.startswith("_")}
        self.assertEqual(keys, {"shopee_id", "tiktok_shop_id"})

    def test_ad_diagnosis_rejects_missing_attributed_gmv(self):
        script = ROOT / "Agents/06_Advertising_Optimization_Agent/scripts/ad_metrics.py"
        with tempfile.TemporaryDirectory() as tmp:
            csv_path = Path(tmp) / "missing_gmv.csv"
            csv_path.write_text("nama iklan,tayangan,klik,biaya,pesanan\nCampaign A,1000,20,10000,1\n", encoding="utf-8")
            result = subprocess.run([sys.executable, str(script), "diagnose", "--platform", "shopee_id",
                                     "--file", str(csv_path), "--price", "250000", "--product-cost", "120000",
                                     "--commission", "9", "--tax", "0"], text=True, capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("required columns", result.stderr + result.stdout)

    def test_review_stats_handles_zero_negative_reviews(self):
        script = ROOT / "Agents/07_Review_Analysis_Agent/scripts/review_stats.py"
        with tempfile.TemporaryDirectory() as tmp:
            csv_path = Path(tmp) / "positive_only.csv"
            csv_path.write_text("rating,ulasan\n5,Barang bagus\n4,Sesuai deskripsi\n", encoding="utf-8")
            result = subprocess.run([sys.executable, str(script), "--file", str(csv_path), "--format", "md"],
                                    text=True, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("100.0%", result.stdout)


if __name__ == "__main__":
    unittest.main()
