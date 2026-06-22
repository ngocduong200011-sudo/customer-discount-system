def calculate_discount(current_order, previous_total=0):
   
    total_spending = previous_total + current_order
    
    if total_spending >= 50000000:
        return 0.1
    else:
        return 0