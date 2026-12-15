import json
from pathlib import Path
import tempfile

from RemoteProcessor import ReportProcessor

def main():
    d = Path(tempfile.mkdtemp("report"))
    (d / "products.json").write_text(json.dumps([
        {"product_name": "Product A", "orders": 10},
        {"product_name": "Product B", "orders": 20},
        {"product_name": "Product C", "orders": 15}
    ]))

    (d / "customers.json").write_text(json.dumps([
        {"customer_name": "Customer X", "orders": 5},
        {"customer_name": "Customer Y", "orders": 8},
        {"customer_name": "Customer Z", "orders": 12}
    ]))

    processor = ReportProcessor()
    processor.generateReport("product", str(d / "products.json"), dest="file")
    processor.generateReport("customer", str(d / "customers.json"), dest="file")
    processor.generateReport("product", str(d / "products.json"), dest="console")
    processor.generateReport("customer", str(d / "customers.json"), dest="console")

if __name__ == "__main__":
    main()