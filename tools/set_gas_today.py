#!/usr/bin/env python3
"""Set the latest gas price marker (analysis/economics.py: GAS_TODAY, GAS_TODAY_DATE, GAS_TODAY_SOURCE).
Usage: python3 tools/set_gas_today.py 68.2 "23 December 2026" "top agrar" https://example.org/article [--force]
Only the marker changes; the long-run price settings (GAS) are never touched by this script.
Refuses a price outside 5-400 EUR/MWh, or one that moved more than 30% since the last value, unless --force is given."""
import re, sys, pathlib
args = [a for a in sys.argv[1:] if a != "--force"]; force = "--force" in sys.argv
if len(args) != 4: sys.exit(__doc__)
price, date, name, url = round(float(args[0])), args[1], args[2], args[3]
if not re.fullmatch(r"\d{1,2} (January|February|March|April|May|June|July|August|September|October|November|December) \d{4}", date): sys.exit("date must look like 23 December 2026")
if not url.startswith("https://") or '"' in name + url: sys.exit("source must be a name and an https URL")
p = pathlib.Path(__file__).resolve().parent.parent / "analysis" / "economics.py"; s = p.read_text()
old = int(re.search(r"^GAS_TODAY = (\d+)", s, re.M).group(1))
if not 5 <= price <= 400: sys.exit(f"refused: {price} is outside 5-400 EUR/MWh")
if abs(price - old) / old > 0.30 and not force: sys.exit(f"refused: {old} -> {price} is a move of more than 30%; check the source, then use --force")
s, a = re.subn(r"^GAS_TODAY = \d+", f"GAS_TODAY = {price}", s, flags=re.M)
s, b = re.subn(r'^GAS_TODAY_DATE = ".*"', f'GAS_TODAY_DATE = "{date}"', s, flags=re.M)
s, c = re.subn(r"^GAS_TODAY_SOURCE = .*", f'GAS_TODAY_SOURCE = ("{name}", "{url}")', s, flags=re.M)
assert a == b == c == 1, "economics.py no longer has the three marker lines"
p.write_text(s); print(f"gas marker: {old} -> {price} EUR/MWh, {date}, {name}")
