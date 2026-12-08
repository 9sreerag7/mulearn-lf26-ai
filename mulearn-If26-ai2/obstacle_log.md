
# Obstacle Log – Food Delivery Order Processor

## Challenge 1: Handling Invalid Menu Items
**Problem:** Orders may contain items that are not available in the menu.

**Solution:** Added validation to check whether each item exists in the menu dictionary before calculating the price.

## Challenge 2: Handling Empty Orders
**Problem:** An order may not contain any items.

**Solution:** Added a check to identify empty orders and skip them without stopping the program.

## Challenge 3: Calculating Discounts
**Problem:** Applying different discounts based on order value.

**Solution:** Created a separate function that applies a 5% discount for orders worth Rs. 300 or more and a 10% discount for orders worth Rs. 500 or more.

## Challenge 4: Calculating Delivery Charges
**Problem:** Delivery charges need to depend on the order amount.

**Solution:** Created a function that provides free delivery for orders worth Rs. 500 or more and charges Rs. 40 otherwise.

## Challenge 5: Generating the Sales Report
**Problem:** Summarising daily orders and identifying the highest-value order.

**Solution:** Used Python's max() function to identify the highest-value order and wrote the summary into sales_report.txt.
