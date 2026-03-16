from models import FuelDispenser, CarWash

# ── Create a list of station assets ──────────────────────────────────────────
assets = [
    FuelDispenser("Pump 1",  litres_sold=800,  price_per_litre=1.65),
    FuelDispenser("Pump 2",  litres_sold=1200, price_per_litre=1.65),
    CarWash("Basic Wash",    customers=45,     price_per_wash=8.00),
    CarWash("Premium Wash",  customers=20,     price_per_wash=15.00),
]

# ── Loop and calculate total revenue ─────────────────────────────────────────
print("=" * 45)
print("        Station Manager — Daily Report")
print("=" * 45)

total_revenue = 0

for asset in assets:
    revenue = asset.calculate_revenue()
    asset_type = type(asset).__name__
    print(f"  [{asset_type}] {asset.name}: ${revenue:,.2f}")
    total_revenue += revenue

print("-" * 45)
print(f"  💰 Total Station Revenue: ${total_revenue:,.2f}")
print("=" * 45)
