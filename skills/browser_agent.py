# skills/browser_agent.py

from playwright.sync_api import sync_playwright


class BrowserAgent:

    def __init__(self):

        self.playwright = None
        self.browser = None
        self.page = None

    def start(self):

        if self.browser:
            return

        self.playwright = sync_playwright().start()

        self.browser = (
            self.playwright.chromium.launch(
                headless=False
            )
        )

        self.page = (
            self.browser.new_page()
        )

    def open_youtube(self):

        self.start()

        self.page.goto(
            "https://youtube.com"
        )

        return "Opening YouTube"

    def search_youtube(
        self,
        query
    ):

        self.start()

        self.page.goto(
            "https://youtube.com"
        )

        self.page.wait_for_timeout(
            2000
        )

        self.page.fill(
            "input[name='search_query']",
            query
        )

        self.page.keyboard.press(
            "Enter"
        )

        return (
            f"Searching {query}"
        )
    

    def close(self):

        if self.browser:

            self.browser.close()

            self.playwright.stop()

    def search_and_play(
        self,
        query
    ):

        self.play_first_video(
            query
        )

        return (
            f"Playing {query}"
        )
    
    def skip_ad(self):

        try:

            button = self.page.locator(
                ".ytp-ad-skip-button"
            )

            if button.count():

                button.first.click()

                return "Advertisement skipped"

        except:

            pass

        return "No advertisement"
    
    def fullscreen(self):

        self.page.keyboard.press("f")

        return "Fullscreen enabled"
    def click_first_video(self):

        videos = self.page.locator(
            "ytd-video-renderer a#video-title"
        )

        if videos.count():

            videos.first.click()

            return "Playing video"

        return "No video found"
    def search_current_youtube(
        self,
        query
    ):

        self.page.fill(
            "input[name='search_query']",
            query
        )

        self.page.keyboard.press(
            "Enter"
        )
    
        return (
            f"Searching {query}"
        )
    
    def play_first_video(
        self,
        query
    ):

        self.search_youtube(
            query
        )

        self.page.wait_for_timeout(
            3000
        )

        videos = self.page.locator(
            "a#video-title"
        )

        if videos.count():

            videos.first.click()

            self.page.wait_for_timeout(
                2000
            )

            return (
                f"Playing {query}"
            )

        return (
            "No video found"
        )