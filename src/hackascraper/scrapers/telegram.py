from playwright.sync_api import sync_playwright

#Channels: officialnau, 

def scrape_tg_channel_posts(*, channel_name: str):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        channel_link = f"https://t.me/s/{channel_name}"
        page.goto(channel_link)
        messages = page.locator(".tgme_widget_message").all()
        posts = []
        for post in messages:
            post_id = post.get_attribute("data-post")[12:]
            post_link = f"{channel_link}/{post_id}"
            post_text = post.locator(".tgme_widget_message_text").all_inner_texts()
            post_photo = post.locator(".tgme_widget_message_photo_wrap").first
            if post_photo:
                try:
                    post_photo_url = post_photo.evaluate("el => getComputedStyle(el).backgroundImage", timeout=100)
                except:
                    post_photo_url = None
                finally:
                    posts.append((post_link, post_text, post_photo_url))
        browser.close()
        return posts

    

print(scrape_tg_channel_posts(channel_name="officialnau"))
            