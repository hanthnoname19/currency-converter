import requests
import time
import json
import os

# Cache file
CACHE_FILE = 'exchange_rates_cache.json'

# Cache for exchange rates: key=base, value={'rates': {currency: rate}, 'timestamp': time}
rate_cache = {}

def load_cache():
    """
    Loads the cache from file if it exists and is not expired.
    """
    global rate_cache
    if os.path.exists(CACHE_FILE):
        try:
            with open(CACHE_FILE, 'r') as f:
                data = json.load(f)
                for base, info in data.items():
                    if time.time() - info['timestamp'] < 600:  # Still valid
                        rate_cache[base] = info
        except (json.JSONDecodeError, KeyError):
            pass  # Ignore corrupted cache

def save_cache():
    """
    Saves the current cache to file.
    """
    with open(CACHE_FILE, 'w') as f:
        json.dump(rate_cache, f)

def is_valid_currency(code):
    """
    Validates if the currency code is in a valid format (3 uppercase letters).

    Args:
        code (str): The currency code to validate.

    Returns:
        bool: True if valid, False otherwise.
    """
    return len(code) == 3 and code.isupper() and code.isalpha()

def get_exchange_rate(base_currency, target_currency):
    """
    Fetches the exchange rate from base_currency to target_currency using public APIs.
    Uses caching to avoid repeated API calls (cache lasts 10 minutes).
    Tries primary API first, then fallback API if it fails.

    Args:
        base_currency (str): The base currency code (e.g., 'USD').
        target_currency (str): The target currency code (e.g., 'EUR').

    Returns:
        float: The exchange rate.

    Raises:
        ValueError: If the currency codes are invalid or both APIs fail.
    """
    base = base_currency.upper()
    target = target_currency.upper()

    # Check cache first
    if base in rate_cache:
        info = rate_cache[base]
        if time.time() - info['timestamp'] < 600:  # 10 minutes
            rates = info['rates']
            if target in rates:
                return rates[target]

    # Primary API
    primary_url = f"https://open.er-api.com/v6/latest/{base}"
    try:
        response = requests.get(primary_url, timeout=10)
        response.raise_for_status()
        data = response.json()
        if data.get('result') == 'success':
            rates = data.get('rates', {})
            if target in rates:
                rate = rates[target]
                rate_cache[base] = {'rates': rates, 'timestamp': time.time()}
                save_cache()  # Persist cache
                return rate
        # If not success or target not in rates, fall through to fallback
    except requests.RequestException:
        pass  # Try fallback

    # Fallback API
    fallback_url = f"https://api.exchangerate.host/latest?base={base}"
    try:
        response = requests.get(fallback_url, timeout=10)
        response.raise_for_status()
        data = response.json()
        rates = data.get('rates', {})
        if target in rates:
            rate = rates[target]
            rate_cache[base] = {'rates': rates, 'timestamp': time.time()}
            save_cache()  # Persist cache
            return rate
        else:
            raise ValueError(f"Target currency '{target}' not supported by the API.")
    except requests.RequestException as e:
        raise ValueError(f"Unable to fetch exchange rates from both APIs. Please check your internet connection or try again later. Error: {e}")

def convert_currency(amount, exchange_rate):
    """
    Converts the amount using the given exchange rate.

    Args:
        amount (float): The amount to convert.
        exchange_rate (float): The exchange rate.

    Returns:
        float: The converted amount.
    """
    return amount * exchange_rate

def main():
    """
    Main function to run the currency converter in a loop.
    """
    load_cache()  # Load persisted cache on startup

    print("Welcome to the Currency Converter!")
    print("This app fetches real-time exchange rates from public APIs.")
    print("Supported currencies: 3-letter codes like USD, EUR, GBP, JPY, etc.")
    print()

    while True:
        try:
            # Get user inputs
            base_currency = input("Enter the base currency (e.g., USD): ").strip().upper()
            if not is_valid_currency(base_currency):
                print("Invalid base currency code. Please use a 3-letter code (e.g., USD).")
                continue

            target_currency = input("Enter the target currency (e.g., EUR): ").strip().upper()
            if not is_valid_currency(target_currency):
                print("Invalid target currency code. Please use a 3-letter code (e.g., EUR).")
                continue

            amount_str = input("Enter the amount to convert: ").strip()

            # Validate amount
            try:
                amount = float(amount_str)
                if amount < 0:
                    print("Amount cannot be negative.")
                    continue
            except ValueError:
                print("Invalid amount. Please enter a valid number.")
                continue

            # Fetch exchange rate and convert
            rate = get_exchange_rate(base_currency, target_currency)
            converted_amount = convert_currency(amount, rate)

            # Display result with nice formatting
            print(f"\n{amount:.2f} {base_currency} is equal to {converted_amount:.2f} {target_currency}")
            print(f"Exchange rate: 1 {base_currency} = {rate:.4f} {target_currency}")
            print()

        except ValueError as e:
            print(f"Error: {e}")
            print("Please try again with different currencies or check your inputs.")
            print()

        # Ask if user wants to continue
        again = input("Do you want to perform another conversion? (y/n): ").strip().lower()
        if again not in ['y', 'yes']:
            print("Thank you for using the Currency Converter!")
            break
        print()</content>
<parameter name="filePath">c:\Users\Admin\Desktop\VSC\converter.py