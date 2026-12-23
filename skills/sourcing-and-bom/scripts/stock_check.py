"""Print maker number, package, stock, minimum order and price of LCSC order codes.

Usage: python stock_check.py C25804 C1525 [--need 100] [--json]
Reads the public product data of lcsc.com. It is not an official interface and may change.
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

URL = "https://wmsc.lcsc.com/ftps/wm/product/detail?productCode="
TIMEOUT_S = 20
PARALLEL = 4


def read_part(code):
    if not re.fullmatch(r"C\d+", code):
        return {"code": code, "error": "not an LCSC order code"}
    request = urllib.request.Request(URL + code, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT_S) as answer:
            part = json.load(answer).get("result")
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as error:
        return {"code": code, "error": f"could not be read: {error}"}
    if not part or not part.get("productModel"):
        return {"code": code, "error": "no such product"}
    return {
        "code": code,
        "maker_number": part.get("productModel"),
        "maker": part.get("brandNameEn"),
        "package": part.get("encapStandard"),
        "stock": part.get("stockNumber"),
        "minimum": part.get("minBuyNumber"),
        "step": part.get("split"),
        "price_usd": [(p["ladder"], p["usdPrice"]) for p in part.get("productPriceList") or []],
        "description": part.get("productIntroEn") or "",
    }


def line(part, need):
    if "error" in part:
        return f"{part['code']:<11} ERROR: {part['error']}"
    stock = part["stock"]
    state = "stock unknown" if stock is None else "LOW" if stock < need else "ok"
    price = f"{part['price_usd'][0][1]} USD from {part['price_usd'][0][0]}" if part["price_usd"] else "no price"
    return f"{part['code']:<11} {state:<4} stock {stock} | min {part['minimum']} step {part['step']} | {price} | {part['maker']} {part['maker_number']} | {part['package']} | {part['description'][:60]}"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("codes", nargs="+")
    parser.add_argument("--need", type=int, default=100, help="mark parts with less stock than this")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    # Windows consoles default to a code page that cannot print ohm or micro signs.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    with ThreadPoolExecutor(PARALLEL) as pool:
        parts = list(pool.map(read_part, args.codes))
    if args.json:
        print(json.dumps(parts, indent=2, ensure_ascii=False))
    else:
        for part in parts:
            print(line(part, args.need))
    return 1 if any("error" in part for part in parts) else 0


if __name__ == "__main__":
    sys.exit(main())
