import os
import requests
from bs4 import BeautifulSoup
from datetime import datetime
import json
from concurrent.futures import ThreadPoolExecutor, as_completed
from tqdm import tqdm
import logging
import webbrowser
from http.server import HTTPServer, SimpleHTTPRequestHandler
import threading

# ----------------------------
# CONFIGURATION
# ----------------------------
API_KEY = "01dd6b39-66d5-4ed8-8335-9dd17fe41a3f"
BASE_URL = "https://content.guardianapis.com/technology/artificialintelligenceai"
SAVE_DIR = "Saved_Articles"
MAX_THREADS = 5
MAX_ARTICLES = 10
TEMPLATE_FILE = "template.html"  # Your existing HTML template
PORT = 8000  # Local server port

# ----------------------------
# SETUP LOGGING
# ----------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

# ----------------------------
# HELPER FUNCTIONS
# ----------------------------


def create_save_folder():
    """Create main directory and timestamped subdirectory."""
    current_datetime = datetime.now()
    folder_name = current_datetime.strftime('%H_%M_%d_%m_%Y')
    main_path = os.path.join(SAVE_DIR, folder_name)
    os.makedirs(main_path, exist_ok=True)
    os.makedirs(os.path.join(main_path, "images"), exist_ok=True)
    return main_path


def fetch_article_urls():
    urls = []
    page = 1
    total_pages = 1

    while page <= total_pages and len(urls) < MAX_ARTICLES:
        try:
            url = f"{BASE_URL}?page={page}&api-key={API_KEY}&type=article"
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            results = data['response']['results']
            urls.extend([item['webUrl'] for item in results])
            total_pages = data['response']['pages']
            logging.info(
                f"Fetched page {page} of {total_pages}, {len(results)} URLs.")
            page += 1
        except Exception as e:
            logging.error("Error fetching page %d: %s", page, e)
            break

    urls = urls[:MAX_ARTICLES]
    logging.info(
        f"Total URLs fetched (limited to {MAX_ARTICLES}): {len(urls)}")
    return urls


def download_image(url, folder, index):
    try:
        response = requests.get(url)
        response.raise_for_status()
        ext = url.split('.')[-1].split('?')[0]
        filename = os.path.join(folder, "images", f"img_{index}.{ext}")
        with open(filename, 'wb') as f:
            f.write(response.content)
        return filename
    except:
        return None


def fetch_article_content(url, image_index_start=0):
    try:
        response = requests.get(url)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')

        title_tag = soup.find('h1')
        title = title_tag.text.strip() if title_tag else "No Title"

        paragraphs = [p.text.strip() for p in soup.find_all('p')]
        content = "\n".join(paragraphs)

        images = []
        for idx, img_tag in enumerate(soup.find_all('img')):
            src = img_tag.get('src')
            if src and src.startswith('http'):
                images.append(src)

        return {
            "url": url,
            "title": title,
            "content": content,
            "images": images,
            "image_index_start": image_index_start
        }
    except Exception as e:
        logging.error("Failed to fetch article %s: %s", url, e)
        return None


def save_article_json(article_data, folder, index):
    filename = os.path.join(folder, f"article_{index}.json")
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(article_data, f, ensure_ascii=False, indent=4)


def generate_html_from_template(folder, articles, template_file=TEMPLATE_FILE):
    with open(template_file, 'r', encoding='utf-8') as f:
        template = f.read()

    articles_html = ""
    for idx, article in enumerate(articles):
        articles_html += f"<h2>{article['title']}</h2>\n"
        articles_html += f"<p><a href='{article['url']}' target='_blank'>{article['url']}</a></p>\n"

        # Download images
        for i, img_url in enumerate(article.get("images", [])):
            local_img = download_image(img_url, folder, idx*100 + i)
            if local_img:
                local_img_rel = os.path.relpath(local_img, folder)
                articles_html += f"<img src='{local_img_rel}' style='max-width:100%; height:auto;'><br>\n"

        articles_html += "<p>" + \
            article['content'].replace('\n', '<br>') + "</p><hr>\n"

    html_content = template.replace(
        "<!-- ARTICLES_PLACEHOLDER -->", articles_html)

    output_file = os.path.join(folder, "all_articles.html")
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_content)

    logging.info("HTML page generated: %s", output_file)
    return output_file

# ----------------------------
# LOCAL WEB SERVER
# ----------------------------


def start_web_server(folder, port=PORT):
    os.chdir(folder)  # Serve files from the folder
    handler = SimpleHTTPRequestHandler
    server = HTTPServer(("", port), handler)
    print(f"\n🚀 Web server started at http://localhost:{port}")
    print("Press Ctrl+C to stop the server.")
    webbrowser.open(f"http://localhost:{port}/all_articles.html")
    server.serve_forever()

# ----------------------------
# MAIN FUNCTION
# ----------------------------


def main():
    save_folder = create_save_folder()
    urls = fetch_article_urls()

    if not urls:
        logging.warning("No articles to scrape.")
        return

    articles = []

    with ThreadPoolExecutor(max_workers=MAX_THREADS) as executor:
        futures = {executor.submit(
            fetch_article_content, url, idx*1000): idx for idx, url in enumerate(urls)}
        for future in tqdm(as_completed(futures), total=len(futures), desc="Scraping articles"):
            idx = futures[future]
            article = future.result()
            if article:
                save_article_json(article, save_folder, idx)
                articles.append(article)

    generate_html_from_template(save_folder, articles)

    # Start mini web server in a new thread
    threading.Thread(target=start_web_server, args=(
        save_folder,), daemon=True).start()

    # Keep terminal alive
    input("\n✅ Scraping complete! Press Enter to exit and stop the web server.\n")


# ----------------------------
# ENTRY POINT
# ----------------------------
if __name__ == "__main__":
    main()
