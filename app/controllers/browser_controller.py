from playwright.sync_api import sync_playwright, Page, expect, ViewportSize
from ..config import CONFIG
from random import randint, choice
import fake_useragent
import logging
from ..exceptions import NotFoundAccountException


class BrowserController:
    def __init__(self):
        logging.info("BrowserController has been initialized")

    def run(self, browser):
        logging.info("BrowserController is running")

        with sync_playwright() as pl:
            browser_config = CONFIG["browser"]
            browser = pl.chromium.launch(
                headless=False,
                slow_mo=randint(900, 1200),
                args=[
                    "--disable-extensions"
                ]
            )
            context = browser.new_context(
                viewport=ViewportSize(*browser_config["viewport"]),
                user_agent=fake_useragent.UserAgent().random
            )
            page = context.new_page()
            self.make_actions(page)

    def make_actions(self, page: Page):
        accounts = CONFIG["accounts"]

        for account in accounts:
            try:
                logging.info(f"Running account: {account['login']}")
                self.account_actions(account, page)
            except BaseException as e:
                logging.error(e)

    def account_actions(self, account_data: dict, page: Page):
        page.goto(CONFIG["url"])
        self.register(account_data, page)
        self.unregister(account_data, page)

    def register(self, account_data: dict, page: Page):
        page.get_by_role("button", name="Войти").click()
        page.get_by_text("Ученик").click()
        page.get_by_role("button", name="Далее").click()

        page.get_by_role("textbox", name="Введите логин / телефон").type(
            account_data["login"],
            delay=randint(100, 200)
        )
        page.get_by_role("textbox", name="Введите пароль").type(
            account_data["password"],
            delay=randint(100, 200)
        )

        page.get_by_role("button", name="Войти").click()

        avatar = page.get_by_role("button").filter(has=page.locator(".lk-header-menu__authorized-activator"))
        if expect(avatar).not_to_be_empty():
            logging.info(f"Account {account_data['login']} has been registered.")
        else:
            raise NotFoundAccountException(account_data["login"])

    def unregister(self, account_data: dict, page: Page):
        (page.get_by_role("button")
         .filter(has=page.locator(".lk-header-menu__authorized-activator")).click())
        page.get_by_text("Выйти").click()
        logging.info(f"Account {account_data['login']} has been unregistered.")

