def greedy_coin_change(denominations, amount):
    """
    Calculates the minimum number of coins for a given amount using a greedy algorithm.

    Args:
        denominations (list): A list of coin denominations, sorted in descending order.
        amount (int): The target amount to make change for.

    Returns:
        dict: A dictionary where keys are coin denominations and values are the
              number of coins used. Returns None if the amount cannot be changed.
    """
    # Sort denominations in descending order to apply the greedy approach
    denominations.sort(reverse=True)
    
    # Dictionary to store the count of each coin used
    coin_count = {}
    
    remaining_amount = amount
    
    # Iterate through each denomination
    for coin in denominations:
        if remaining_amount == 0:
            break
        
        if remaining_amount >= coin:
            # Calculate how many coins of this denomination can be used
            num_coins = remaining_amount // coin
            coin_count[coin] = num_coins
            
            # Update the remaining amount
            remaining_amount -= num_coins * coin
            
    # Check if the exact change was made
    if remaining_amount == 0:
        return coin_count
    else:
        # The greedy algorithm might not find a solution for all denomination sets
        return None

# --- Ejemplo de uso ---
denominations = [25, 10, 5, 1]  # Monedas de 25, 10, 5 y 1 centavos
target_amount = 63  # Cantidad a cambiar

# Ejecutar el algoritmo
change_result = greedy_coin_change(denominations, target_amount)

if change_result:
    print(f"To make change for {target_amount} cents, we need:")
    total_coins = 0
    for coin, count in change_result.items():
        print(f"  {count} coin(s) of {coin} cents")
        total_coins += count
    print(f"\nTotal coins used: {total_coins}")
else:
    print(f"It's not possible to make change for {target_amount} cents with the given denominations.")