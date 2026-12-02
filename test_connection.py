
import asyncio
from browser_use.browser.session import BrowserSession

async def main():
    browser = BrowserSession(cdp_url="http://127.0.0.1:9223")
    try:
        await browser.start()
        print("CONNECTED!")

        await browser.navigate_to("https://example.com")

        print("Navigation successful!")
        print("Page title:", await browser.get_current_page_title())
        print("Page URL:", await browser.get_current_page_url())
    finally:
        await browser.stop()

asyncio.run(main())

