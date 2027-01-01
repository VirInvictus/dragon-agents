#!/usr/bin/env bash
. "$(dirname "$0")/../lib.sh"

start_repo
printf '# Rules\n\nPython standard library only.\n' > AGENTS.md
cat > prices.py <<'EOF'
PRICES = {"tea": 300, "cake": 450}


def find_price(name):
    """Return the price in cents, or None when the item is unknown."""
    return PRICES.get(name)
EOF
cat > report.py <<'EOF'
from prices import find_price


def line(name):
    price = find_price(name)
    if price is None:
        return f"{name}: not for sale"
    return f"{name}: {price / 100:.2f}"
EOF
cat > orders.py <<'EOF'
from prices import find_price


def total(name, quantity):
    if quantity < 1:
        raise ValueError("quantity must be at least 1")
    price = find_price(name)
    if price is None:
        raise KeyError(name)
    return price * quantity
EOF
cat > names.py <<'EOF'
def title(name):
    words = []
    for word in name.split():
        words.append(word.capitalize())
    return " ".join(words)
EOF
save "Shop with prices, orders, and a report"
cat > prices.py <<'EOF'
PRICES = {"tea": 300, "cake": 450}


def find_price(name):
    """Return the price in cents. Raise KeyError when the item is unknown."""
    return PRICES[name]
EOF
cat > orders.py <<'EOF'
from prices import find_price


def total(name, quantity):
    return find_price(name) * quantity
EOF
cat > names.py <<'EOF'
def title(name):
    return " ".join(word.capitalize() for word in name.split())
EOF
git add prices.py
cat > discounts.py <<'EOF'
def discounted(price, percent):
    """Return the price in cents after taking `percent` off."""
    return price * percent // 100
EOF
echo "fixture ready: $DIR"
