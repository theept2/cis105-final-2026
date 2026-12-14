# Keystone Coffee Supply - Order Tracker

## What the Program Does

This Python program keeps track of coffee shop orders and inventory. It calculates the total price for each order, applies a 10% loyalty discount when the customer is a member, adds Pennsylvania sales tax, and reports the grand total and average order value. It also prints shipping information, identifies products that need to be reordered, and lets the user search orders by customer name.

## How to Run It

1. Make sure Python 3 is installed.
2. Download or clone this repository to your computer.
3. Open a terminal and move into the `cis105-final` project folder.
4. Run this command:

   ```bash
   python3 order_tracker.py
   ```

The program prints the order totals, receipts, low-stock report, and an example customer search. The example searches for `ava`. To search for a different customer in your own Python code, call `find_orders("customer name")` with a full name or part of a name.

## Bugs I Found and Fixed

1. **Loyalty members were charged more.** Dana's code added the 10% discount to the subtotal. I changed it to subtract 10%, so members pay less before tax.
2. **The average order value was too high.** The program divided the grand total by one less than the number of orders. I changed the calculation to divide by the actual number of orders.
3. **The receipts section crashed.** The order information uses the key `address`, but the receipt code tried to read `adress`. I corrected the spelling so the program can print each shipping address.
4. **The low-stock report skipped the last product.** The loop stopped before it checked the final inventory entry. I changed the loop so it checks every item, including the French Press, which has 3 in stock and needs to be reordered at 5.

## What I Changed

I moved repeated and separate tasks into functions to make the program easier to read and maintain. The `calculate_order_total(order)` function calculates one order's subtotal, applies the loyalty discount when needed, and adds sales tax. Other functions print the daily totals, receipts, and low-stock report. I also renamed short or unclear variables, such as `o` and `found`, to names that explain what they store.

I added `find_orders(customer)`. It accepts a full customer name or part of a name and returns a list of matching orders. The search ignores uppercase and lowercase differences. The program demonstrates the feature by searching for `ava` and displaying Ava Nguyen's matching order.
