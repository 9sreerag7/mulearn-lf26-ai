
# Obstacle Log – API-Powered Travel Intelligence Tool

## Challenge 1: Connecting to a Public API
**Problem:** Retrieving country information from an external REST API.

**Solution:** Used Python's requests library to send HTTP GET requests to the REST Countries API.

## Challenge 2: Handling Unknown Countries
**Problem:** The API returns an error when a country name is not found.

**Solution:** Checked for HTTP 404 responses and displayed a clear message to the user.

## Challenge 3: Handling Network Failures
**Problem:** API requests may fail because of connection problems or timeouts.

**Solution:** Added exception handling for connection errors, timeouts and other request exceptions.

## Challenge 4: Handling Different Data Structures
**Problem:** Some countries may not have a capital, currency, languages or neighbouring countries listed.

**Solution:** Used dictionary get() methods and default values to handle missing information.

## Challenge 5: Retrieving Neighbouring Country Names
**Problem:** The API provides neighbouring country codes instead of their full names.

**Solution:** Made an additional API request to convert country codes into readable country names.

## Challenge 6: Externalizing Configuration
**Problem:** Keeping API settings separate from the main program.

**Solution:** Stored the API base URL and request timeout in config.json and loaded them using Python's JSON module.