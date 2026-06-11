class Solution(object):
    """
    LeetCode #1: Two Sum
    Finds two numbers in an array that add up to a specific target.
    Time Complexity: O(n) - One pass loop with average O(1) dictionary lookups.
    Space Complexity: O(n) - Storing elements in the hash map.
    """
    def twoSum(self, nums, target):
        # Create an empty dictionary to store {number: index} pairs
        seen = {}
        
        # Iterate through the array tracking both index and value
        for i, num in enumerate(nums):
            # Calculate the required partner number
            complement = target - num
            
            # If the partner exists in our map, we found the solution
            if complement in seen:
                return [seen[complement], i]
                
            # Otherwise, save the current number and its index for future lookup
            seen[num] = i
            
        # Return an empty list if no pair is found
        return []

# --- Local Testing Setup ---
if __name__ == "__main__":
    nums = [12, 11, 15, 7, 8, 9]
    target = 16
    
    # Initialize the solution class object
    sol = Solution()
    result = sol.twoSum(nums, target)
    
    # Print the final output
    print("Result Indices:", result)  # Output: [3, 5] (Since 7 + 9 = 16)
