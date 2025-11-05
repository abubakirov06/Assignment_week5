def add_new_orders(orders, new_orders):
    for order in new_orders:
        orders.append(order)
    
def process_orders(orders, num_to_process):
    new_list = []
    if num_to_process >= len(orders):
        return new_list
    else:
        for i in range(num_to_process):
            new_list.append(orders[i])
            
    for element in new_list:
        orders.remove(element)
    
    return new_list  # I was just going to return orders list, but the ruquirement says
                       # Function returns: A new list containing the ticket numbers of the orders that were processed.

def cancel_order(orders, order_id):
    if order_id in orders:
        orders.remove(order_id)
        return True
    else:
        return False

def manage_orders(initial_orders, new_orders_to_add, orders_to_process, order_to_cancel):
    copy_of_initial_orders = initial_orders[:]
    add_new_orders(copy_of_initial_orders, new_orders_to_add)
    cancel_order(copy_of_initial_orders, order_to_cancel)
    processed_orders_list = process_orders(copy_of_initial_orders, orders_to_process)
    final_orders_list = copy_of_initial_orders
    return final_orders_list, processed_orders_list

initial = [101, 102, 103, 104]
new = [105, 106]
process_count = 3
cancel_id = 103

final_state, processed = manage_orders(initial, new, process_count, cancel_id)

print("\n\nTest Case 1 Results:")
print(f"final_state: {final_state}")
print(f"processed: {processed}")

print(f"\nOriginal initial list (should be unchanged): {initial}\n\n")






    