# 🗞️ News Explorer

**News Explorer** is a simple, responsive Flask web application that allows users to browse the latest news headlines by category, powered by the [NewsAPI](https://newsapi.org/). With a clean interface and real-time data fetching, this app helps users stay informed with just a few clicks. Whether you're interested in technology, business, sports, health, or entertainment, News Explorer delivers the top stories straight to your browser.

---

## 📌 Features

- 🔍 Browse top headlines by category (general, business, entertainment, health, science, sports, technology)
- 🧭 Clean and responsive UI with HTML/CSS
- 🌐 Real-time news fetched using NewsAPI
- ⚙️ Built using Flask and Jinja2 templating
- ⚡ Graceful error handling for failed API calls or no results
- 💡 Simple architecture, easy to extend and customize

---

## 🚀 Getting Started

Follow the instructions below to run this project locally on your machine.

###  Clone the Repository

```bash
git clone https://github.com/your-username/news-explorer.git
cd news-explorer
```

###  Install Required Dependencies

```bash
pip install Flask requests
```

###  Get Your NewsAPI Key

1. Go to [https://newsapi.org]
2. Create a free account and obtain an API key
3. Open `app.py` and replace the value of the `API_KEY` variable:

```python
API_KEY = "your_api_key_here"
```

###  Run the Flask App

```bash
python app.py
```

Now, open your browser and go to [http://127.0.0.1:5000]

---

## 🧠 How It Works

- The homepage (`/`) displays a set of buttons, each representing a valid news category.
- When a button is clicked, a POST request is sent to the `/news` route with the selected category.
- The backend sends a request to NewsAPI, fetches the top 20 headlines in that category, and renders them using a template.
- Each article includes a title, description, image (if available), and a link to the full story.
- The user can then return to the homepage and explore another category.

---

## 🗂️ Project Structure

```
news-explorer/
├── app.py               # Main Flask application
├── templates/
│   ├── index.html       # Homepage with category buttons
│   └── news.html        # Displays news articles
└── README.md            # This file
```

---

## 🌍 Supported Categories

The app supports the following categories via NewsAPI:

- general
- business
- entertainment
- health
- science
- sports
- technology

These categories are rendered as buttons on the homepage. Clicking any one of them fetches relevant news articles dynamically.

---

## ✅ Example Usage

1. Launch the app and open it in your browser.
2. Click on any category, such as “Technology” or “Health”.
3. View the top 20 latest headlines with images and brief descriptions.
4. Click “Read more” to open the full article in a new tab.
5. Click “⬅️ Back to Categories” to explore more.

---

## 💡 Customization Ideas

Want to take this project further? Here are some ideas:

- 🔎 Add a search input for custom keywords
- 🗓️ Allow filtering by date range or source
- 🌐 Add a country selector for international news
- 🧠 Integrate user preferences or saved articles
- 📱 Improve mobile responsiveness with Bootstrap or Tailwind CSS
- 💾 Cache responses using Flask-Caching or Redis
- 🧪 Add tests and CI/CD for deployment

---

## 🐛 Error Handling

The app includes basic error handling for:

- API request failures (e.g., network issues or bad API key)
- Empty results (no articles found)
- Missing article fields (image, description, etc.)

When errors occur, the app avoids crashing and gives a fallback message or skips incomplete entries.

---

## 🧱 Tech Stack
- Python
- Flask
- Jinja2
- Requests
- NewsAPI

---

## 🔐 Environment Variables

This project uses environment variables to store API keys.

Create a `.env` file:

NEWS_API_KEY=your_api_key_here
