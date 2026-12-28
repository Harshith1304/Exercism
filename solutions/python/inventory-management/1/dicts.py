"""Functions to keep track and alter inventory."""


def create_inventory(items):
    """Create a dict that tracks the amount (count) of each element on the `items` list.

    Parameters:
        items (list): Items to create an inventory from.

    Returns:
        dict: The inventory dictionary.
    """
    resultant_items = dict()
    for i in items:
        if i in resultant_items:
            resultant_items[i] = resultant_items[i] + 1
        else:
            resultant_items[i] = 1
    return resultant_items

def add_items(inventory, items):
    """Add or increment items in inventory using elements from the items `list`.

    Parameters:
        inventory (dict): Dictionary of existing inventory.
        items (list): List of items to update the inventory with.

    Returns:
        dict: The inventory updated with the new items.
    """
    resultant_items = create_inventory(items)
    for key in resultant_items:
        if key in inventory:
            inventory[key] = inventory[key] + resultant_items[key]
        else:
            inventory[key] = resultant_items[key]
    return inventory


def decrement_items(inventory, items):
    """Decrement items in inventory using elements from the `items` list.

    Parameters:
        inventory (dict): Inventory dictionary.
        items (list): List of items to decrement from the inventory.

    Returns:
        dict: Updated inventory with items decremented.
    """

    for i in items:
        if i in inventory and inventory[i] > 0:
            inventory[i] -= 1
    return inventory


def remove_item(inventory, item):
    """Remove item from inventory if it matches `item` string.

    Parameters:
        inventory (dict): Inventory dictionary.
        item (str): Item to remove from the inventory.

    Returns:
        dict: Updated inventory with item removed. Current inventory if item does not match.
    """
    resultant_inventory = inventory.pop(item, "not found")
    return inventory


def list_inventory(inventory):
    """Create a list containing only available (item_name, item_count > 0) pairs in inventory.

    Parameters:
        inventory (dict): An inventory dictionary.

    Returns:
        list[tuple]: List of key, value tuples from the inventory dictionary.
    """
    available_items = []
    for key in inventory:
        if inventory[key] > 0:
            available_items.append((key, inventory[key]))
    return available_items