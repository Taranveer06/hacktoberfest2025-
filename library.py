
# Your code here
# Input reading
N = int(input())  # Rental duration in days
t = int(input())  # Book type
m = int(input())  # Membership status

# Validate rental duration
if N <= 0:
    print("Invalid rental duration")
else:
    # Determine daily fee based on duration
    if 1 <= N <= 3:
        daily_fee = 1.0
    elif 4 <= N <= 7:
        daily_fee = 0.75
    else:
        daily_fee = 0.5

    total_fee = N * daily_fee

    # Apply book type adjustments
    if t == 1:  # New Release
        total_fee += 2
    elif t == 2:  # Classic
        total_fee -=0.1
    # t == 3: Children’s Book -> No changes

    # Apply membership discount
    if m == 1:  # Premium
        total_fee-=0.1
    # m == 2: Basic -> No changes

    # Print the final fee as integer
    print(int(total_fee))
