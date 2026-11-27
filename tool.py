"""Zero-dependency 2026 China social insurance & individual income tax calculator."""

from __future__ import annotations

import argparse
import json


def calc_payroll(gross: float, insurance_rate: float = 0.105, housing_rate: float = 0.07, special_deduction: float = 0.0) -> dict[str, float]:
    ins = gross * (insurance_rate + housing_rate)
    taxable = max(0.0, gross - ins - 5000.0 - special_deduction)
    tax = taxable * 0.03 if taxable <= 3000 else (taxable * 0.10 - 210.0)
    net = gross - ins - max(0.0, tax)
    return {"gross": round(gross, 2), "insurance": round(ins, 2), "tax": round(max(0.0, tax), 2), "net": round(net, 2)}


def self_test() -> int:
    r = calc_payroll(10000.0, 0.105, 0.07, 1500.0)
    assert r["insurance"] == 1750.0, r
    assert r["tax"] == 52.5, r
    assert r["net"] == 8197.5, r
    print("cn-payroll-tax-calc --self-test PASSED")
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description="China Payroll & Tax Calculator")
    p.add_argument("--gross", type=float, default=10000.0)
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args()
    if args.self_test:
        return self_test()
    print(json.dumps(calc_payroll(args.gross), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
