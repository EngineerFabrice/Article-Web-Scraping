<<<<<<< HEAD
# Article-Web-Scraping

## About The Project

This Python script is designed to scrape articles from **The Guardian’s technology section** using the Guardian Open Platform API. It fetches article data (title, content, and images), saves each article locally, and generates an HTML page that displays all the scraped articles.

Once scraping is complete, the script also launches a **local web server** so you can view the articles in your browser at `http://localhost:8000/all_articles.html`.

---

## Built With

- Python 3.x
- **Beautiful Soup** – for HTML parsing
- **Requests** – for making HTTP requests
- **TQDM** – for progress bars
- **HTTPServer** – for local web preview

---

## Getting Started

Follow these steps to install and run the project locally on your machine:

### Installation from GitHub

1. **Clone the Repository**

   ```
   git clone https://github.com/EngineerFabrice/Article-Web-Scraping.git
   ```

2. **Create a Virtual Environment** (recommended)

   ```
   python -m venv venv
   ```

3. **Activate the Virtual Environment**

   - **Windows**

     ```
     .\venv\Scripts\activate
     ```

   - **macOS/Linux**

     ```
     source venv/bin/activate
     ```

4. **Install Dependencies**

   ```
   pip install -r requirements.txt
   ```

5. **Run the Project**

   ```
   python app.py
   ```

6. **View Scraped Articles**
   After running, the script will automatically open your default browser at:

   ```
   http://localhost:8000/all_articles.html
   ```

---

## Usage and Configuration

### Guardian API Key

This project requires an API key from **The Guardian API**:

1. Visit the [Guardian API Developer Portal](https://open-platform.theguardian.com/access/)
2. Sign up or log in.
3. Create an application and copy the API key you receive.

### Update Your API Key

In `app.py`, replace the placeholder with your actual API key:

```python
API_KEY = "YOUR_GUARDIAN_API_KEY"
```

---

## Folder Structure

After running the script, the project creates a structured output inside `Saved_Articles`:

```
Saved_Articles/
├── 18_26_02_01_2026/
│   ├── images/
│   │   └── img_*.jpg
│   ├── article_0.json
│   ├── article_1.json
│   └── all_articles.html
```

- **images/** – All downloaded article image files
- **article\_\*.json** – Individual article data in JSON
- **all_articles.html** – Combined HTML showing all scraped articles

---

## Contributing

Contributions are **welcome and appreciated**!

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to your branch
5. Open a Pull Request

---

## License

This project is distributed under the **MIT License**. See `LICENSE` for more information.

---

## Contact

**Fabrice Ndayisaba**
📧 [fabricendayisaba16@gmail.com](mailto:fabricendayisaba16@gmail.com)
GitHub: [https://github.com/EngineerFabrice](https://github.com/EngineerFabrice)

---

## Acknowledgements

A special thanks to **The Guardian** for providing the open API, and to everyone who contributed ideas and feedback in making this project better.
=======
# Article-Web-Scraping
>>>>>>> cc21085a076f85cdc1f3032279a51d3498248483
