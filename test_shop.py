"""Inventory and cart scenarios for saucedemo.com."""

from pages import CartPage, InventoryPage

BACKPACK = "sauce-labs-backpack"
BIKE_LIGHT = "sauce-labs-bike-light"


def test_products_are_listed(logged_in):
    inventory = InventoryPage(logged_in)
    assert len(inventory.product_names()) >= 6


def test_sort_by_price_low_to_high(logged_in):
    inventory = InventoryPage(logged_in)
    inventory.sort_by("Price (low to high)")
    prices = inventory.product_prices()
    assert prices == sorted(prices)


def test_add_two_items_updates_badge(logged_in):
    inventory = InventoryPage(logged_in)
    inventory.add_to_cart(BACKPACK)
    inventory.add_to_cart(BIKE_LIGHT)
    assert inventory.cart_count() == 2


def test_remove_item_from_cart(logged_in):
    inventory = InventoryPage(logged_in)
    inventory.add_to_cart(BACKPACK)
    inventory.open_cart()

    cart = CartPage(logged_in)
    assert cart.item_names() == ["Sauce Labs Backpack"]

    cart.remove(BACKPACK)
    assert cart.item_names() == []
