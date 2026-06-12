class Solution(object):
    """
    LeetCode #121: Best Time to Buy and Sell Stock
    Finds the maximum profit possible by buying and selling a stock on different days.
    Time Complexity: O(n) - Single pass through the prices array.
    Space Complexity: O(1) - Constant space used by tracking variables.
    """
    def maxProfit(self, prices):
        # Handle edge case where the array is empty
        if not prices:
            return 0
            
        # Initialize min_price with the first day's stock price
        min_price = prices[0]
        # Max profit starts at 0 since we can choose not to transact
        max_profit = 0
        
        # Iterate through each price day by day
        for price in prices:
            # Step 1: Check if we found a new cheaper price to buy the stock
            if price < min_price:
                min_price = price
                
            # Step 2: Calculate profit if we sold at the current price
            profit = price - min_price
            
            # Step 3: Update max_profit if the current transaction yields more money
            if profit > max_profit:
                max_profit = profit
                
        # Return the overall maximum profit achieved
        return max_profit

# --- Local Testing Setup ---
if __name__ == "__main__":
    prices = [7, 1, 5, 3, 6, 4]
    
    # Initialize the solution class object
    sol = Solution()
    result = sol.maxProfit(prices)
    
    # Print the final output
    print("Maximum Profit:", result)  # Output: 5 (Buy at 1, Sell at 6)
