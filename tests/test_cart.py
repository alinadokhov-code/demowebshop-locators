from pages.cart_page import CartPage
from pages.product_page import ProductPage


def test_add_product_to_cart(browser, product):
    product_page = ProductPage(browser, product["path"]).open()
    assert product_page.name() == product["name"]

    product_page.add_to_cart()

    cart_page = CartPage(browser).open()
    assert cart_page.product_names() == [product["name"]]


def test_remove_product_from_cart(browser, cart_with_product):
    cart_page = CartPage(browser).open()
    assert cart_page.has_product(cart_with_product["name"]), "Precondition failed: product is not in the cart"

    cart_page.remove_product(cart_with_product["name"])

    assert not cart_page.has_product(cart_with_product["name"])
