def test_example_domain_title(page):
    page.goto("https://example.com")
    assert "Example Domain" in page.title()


def test_example_domain_heading(page):
    page.goto("https://example.com")
    heading = page.locator("h1").inner_text()
    assert heading == "Example Domain"