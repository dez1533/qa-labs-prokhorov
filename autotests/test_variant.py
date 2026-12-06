from playwright.sync_api import Page, expect
from test_smoke import login


def test_adding_three_items_updates_cart_badge_to_three(page: Page):
    """Варіант 8, Тест 1: Додавання трьох товарів дає лічильник «3»."""
    # Arrange
    login(page)
    items_to_add = [
        "add-to-cart-sauce-labs-backpack",
        "add-to-cart-sauce-labs-bike-light",
        "add-to-cart-sauce-labs-bolt-t-shirt",
    ]

    # Act
    for test_id in items_to_add:
        page.get_by_test_id(test_id).click()

    # Assert
    badge = page.locator(".shopping_cart_badge")
    expect(badge, "Лічильник кошика має показувати «3» після додавання трьох товарів").to_have_text("3")


def test_cart_displays_exact_added_items(page: Page):
    """Варіант 8, Тест 2: У кошику відображаються саме додані товари."""
    # Arrange
    login(page)
    expected_items = [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
    ]

    # Act
    page.get_by_test_id("add-to-cart-sauce-labs-backpack").click()
    page.get_by_test_id("add-to-cart-sauce-labs-bike-light").click()
    page.locator(".shopping_cart_link").click()

    # Assert
    cart_items = page.locator(".cart_item")
    expect(cart_items, "У кошику має бути рівно 2 додані товари").to_have_count(2)
    actual_names = page.locator(".inventory_item_name").all_text_contents()
    assert actual_names == expected_items, (
        f"Очікувалися товари {expected_items}, але в кошику відображено {actual_names}"
    )
