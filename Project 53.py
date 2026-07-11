#In this assignment, you will build a Binary Clue Investigator using Python bitwise XOR. They will use XOR identity, XOR cancellation, and rightmost set bit logic to find one or two numbers that occur an odd number of times in a list.
def find_odd_occurring(nums):
    xor_all = 0
    for num in nums:
        xor_all ^= num
    if xor_all == 0:
        return "No numbers occur an odd number of times."
    if nums.count(xor_all) % 2 != 0:
        return f"Found 1 odd-occurring number: {xor_all}"
    rightmost_set_bit = xor_all & -xor_all
    group_1_xor = 0
    group_2_xor = 0

    for num in nums:
        if num & rightmost_set_bit:
            group_1_xor ^= num
        else:
            group_2_xor ^= num 
    return f"Found 2 odd-occurring numbers: {group_1_xor} and {group_2_xor}"

if __name__ == "__main__":
    print("--- Binary Clue Investigator ---")

    case_one = [4, 3, 4, 5, 5, 3, 5]
    print(f"\nAnalyzing List 1: {case_one}")
    print(find_odd_occurring(case_one))

    case_two = [2, 3, 4, 2, 4, 7, 8, 8]
    print(f"\nAnalyzing List 2: {case_two}")
    print(find_odd_occurring(case_two))