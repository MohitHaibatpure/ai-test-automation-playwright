
from playwright.sync_api import Page, expect

def test_generated(page):

    # Valid Login
    page.goto('https://practicetestautomation.com/practice-test-login/')
    page.click('#submit')
    page.fill('#username', 'student')
    page.fill('#password', 'Password123')
    page.click('#submit')
    expect(page).to_have_url('https://practicetestautomation.com/logged-in-successfully/')

    # Invalid Login
    page.goto('https://practicetestautomation.com/practice-test-login/')
    page.click('#submit')
    page.fill('#username', 'student')
    page.fill('#password', 'Password123')
    page.click('#submit')
    expect(page).to_have_url('https://practicetestautomation.com/logged-in-successfully/')
