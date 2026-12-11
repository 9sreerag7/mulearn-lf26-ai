
import json
import os
from urllib.parse import quote

import requests

CONFIG_FILE = "config.json"
OUTPUT_FOLDER = "sample_outputs"



def load_config():
    """Load API configuration and API key securely."""
    try:
        with open(CONFIG_FILE, "r") as file:
            config = json.load(file)

        api_base_url = config.get("api_base_url")
        api_key = os.environ.get("RESTCOUNTRIES_API_KEY")

        if not api_base_url:
            raise ValueError("Missing api_base_url in config.json")

        if not api_key:
            raise ValueError(
                "Missing RESTCOUNTRIES_API_KEY environment variable."
            )

        config["api_key"] = api_key
        return config

    except FileNotFoundError:
        raise ValueError("config.json not found.")

    except json.JSONDecodeError:
        raise ValueError("Invalid JSON in config.json.")


def api_request(url, config):
    """Send an authenticated API request."""

    headers = {
        "Authorization": f"Bearer {config['api_key']}"
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=config.get("timeout", 15)
    )

    response.raise_for_status()
    return response.json()


def fetch_country_data(country_name, config):
    """Fetch country data using its common name."""

    base_url = config["api_base_url"].rstrip("/")
    encoded_name = quote(country_name, safe="")

    url = f"{base_url}/names.common/{encoded_name}"

    try:
        result = api_request(url, config)

        country_list = result.get("data", {}).get("objects", [])

        if not country_list:
            print("Country not found.")
            return None

        return country_list[0]

    except requests.exceptions.Timeout:
        print("Request timed out. Try again.")

    except requests.exceptions.ConnectionError:
        print("Network connection failed. Check your internet.")

    except requests.exceptions.HTTPError as error:
        if error.response is not None:
            if error.response.status_code == 401:
                print("API authentication failed. Check the API key.")
            elif error.response.status_code == 404:
                print("Country not found. Check the country name.")
            else:
                print(f"API error: {error}")
        else:
            print(f"HTTP error: {error}")

    except (ValueError, TypeError, AttributeError):
        print("Unexpected API response.")

    return None


def get_neighbouring_countries(country_data, config):
    """Convert neighbouring country codes into names."""

    borders = country_data.get("borders") or []

    if not borders:
        return ["No neighbouring countries."]

    base_url = config["api_base_url"].rstrip("/")
    neighbours = []

    for code in borders:
        try:
            url = f"{base_url}/codes.alpha_3/{quote(code, safe='')}"
            result = api_request(url, config)

            countries = result.get("data", {}).get("objects", [])

            if countries:
                name = countries[0].get(
                    "names", {}
                ).get("common", code)

                neighbours.append(name)
            else:
                neighbours.append(code)

        except (requests.exceptions.RequestException, ValueError, TypeError):
            neighbours.append(code)

    return neighbours


def organize_country_data(data, config):
    """Extract required country information."""

    name = data.get("names", {}).get("common", "Not available")

    # Capital
    capitals = data.get("capitals") or []

    capital_names = [
        item.get("name", "")
        for item in capitals
        if isinstance(item, dict) and item.get("name")
    ]

    capital = ", ".join(capital_names) if capital_names else "Not available"

    # Currency
    currencies_data = data.get("currencies") or {}
    currencies = []

    if isinstance(currencies_data, dict):
        for code, details in currencies_data.items():
            if isinstance(details, dict):
                currency_name = details.get("name", code)
                symbol = details.get("symbol", "")
                currencies.append(
                    f"{currency_name} ({code}) {symbol}".strip()
                )

    currency = ", ".join(currencies) if currencies else "Not available"

    # Population
    population = data.get("population")

    if isinstance(population, (int, float)):
        population = f"{population:,}"
    else:
        population = "Not available"

    # Languages
    languages_data = data.get("languages") or []
    languages = []

    if isinstance(languages_data, list):
        for language in languages_data:
            if isinstance(language, dict):
                language_name = (
                    language.get("english_name")
                    or language.get("name")
                    or language.get("native_name")
                )

                if language_name:
                    languages.append(language_name)

    elif isinstance(languages_data, dict):
        languages = list(languages_data.values())

    languages_text = (
        ", ".join(languages) if languages else "Not available"
    )

    region = data.get("region") or "Not available"
    subregion = data.get("subregion") or "Not available"

    neighbours = get_neighbouring_countries(data, config)

    return {
        "country": name,
        "capital": capital,
        "currency": currency,
        "population": population,
        "languages": languages_text,
        "region": region,
        "subregion": subregion,
        "neighbouring_countries": neighbours
    }


def generate_summary(country):
    """Generate a readable travel report."""

    return f"""
========================================
       TRAVEL INTELLIGENCE REPORT
========================================

Country       : {country['country']}
Capital       : {country['capital']}
Currency      : {country['currency']}
Population    : {country['population']}
Languages     : {country['languages']}
Region        : {country['region']}
Subregion     : {country['subregion']}

Neighbouring Countries:
{chr(10).join('- ' + n for n in country['neighbouring_countries'])}

========================================
"""


def save_summary(country, summary):
    """Save country information as a text file."""

    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    filename = (
        country["country"].lower().replace(" ", "_") + ".txt"
    )

    filepath = os.path.join(OUTPUT_FOLDER, filename)

    with open(filepath, "w", encoding="utf-8") as file:
        file.write(summary)

    print(f"Summary saved to: {filepath}")


def main():
    print("=" * 40)
    print("API-POWERED TRAVEL INTELLIGENCE TOOL")
    print("=" * 40)

    try:
        config = load_config()
    except ValueError as error:
        print(f"Configuration error: {error}")
        return

    country_name = input("\nEnter a country name: ").strip()

    if not country_name:
        print("Country name cannot be empty.")
        return

    try:
        raw_data = fetch_country_data(country_name, config)

        if raw_data is None:
            return

        country = organize_country_data(raw_data, config)

        summary = generate_summary(country)

        print(summary)
        save_summary(country, summary)

    except (KeyError, TypeError, ValueError, AttributeError) as error:
        print(f"Could not process country information: {error}")


if __name__ == "__main__":
    main()
