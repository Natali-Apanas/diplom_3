import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.options import Options as FirefoxOptions


class WebdriverFactory:
    @staticmethod
    def get_webdriver(browser_name):
        if browser_name == 'firefox':
            options = FirefoxOptions()
            options.set_preference('dom.webnotifications.enabled', False)
            options.set_preference('media.navigator.permission.disabled', True)
            driver = webdriver.Firefox(options=options)
            driver.set_page_load_timeout(60)
            return driver

        elif browser_name == 'chrome':
            options = ChromeOptions()
            options.add_argument('--disable-notifications')
            return webdriver.Chrome(
                options=options,
                service=ChromeService(os.path.abspath('../chrome_drivers/chromedriver-140.exe'))
            )

        else:
            raise ValueError(f'Unsupported browser: {browser_name}')
