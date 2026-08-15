import streamlit as st
import requests
import os
from dotenv import load_dotenv
from google import genai
# Load API key
load_dotenv()

API_KEY = os.getenv("NEWS_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

gemini_client = genai.Client(api_key=GEMINI_API_KEY)
def summarize_article(title, description, language):
    prompt = f"""
Summarize this news article in 2-3 simple sentences.
write the summary in {language}.
Title:
{title}

Description:
{description}

Keep the summary factual and easy to understand.
"""

    try:
        response = gemini_client.models.generate_content(
            model="gemini-3.7-flash",
            contents=prompt
        )

        return response.text
    except Exception:
        return "⚠️ AI summary temporarily unavailable for this article."
# Page settings
st.set_page_config(
    page_title="AI News Summariser",
    page_icon="📰",
    layout="wide"
)

st.title("📰 AI News Summariser")
st.write("Get the latest news in one place.")

st.divider()

# Search and category
col1, col2 = st.columns([3, 1])

with col1:
    search = st.text_input(
        "🔎 Search News",
        placeholder="Example: Artificial Intelligence"
    )

with col2:
    category = st.selectbox(
        "🗂️ Category",
        ["Technology", "Business", "Sports", "Science", "Entertainment"]
    )
    language = st.selectbox(
    "🌐 Summary Language",
    ["English", "Hindi"]
)

# Search button
if st.button("🔍 Get News"):

    url = "https://newsapi.org/v2/everything"

    params = {
        "q": search if search else category,
        "apiKey": API_KEY,
        "language": "en",
        "pageSize": 10,
        "sortBy": "publishedAt"
    }

    response = requests.get(url, params=params)
    data = response.json()

    if data.get("status") == "ok":

        articles = data.get("articles", [])

        st.subheader(f"📰 Latest {category} News")

        for article in articles[:3]:

            title = article.get("title", "No title")
            description = article.get(
                "description",
                "No description available."
            )
            image = article.get("urlToImage")
            article_url = article.get("url")

            st.markdown("---")

            if image:
                st.image(image, width=400)

            st.subheader(title)

            st.write(description)
            if description:
                st.markdown("### 🤖 AI Summary")

                with st.spinner("Generating summary..."):
                    summary = summarize_article(title, description, language)

                st.write(summary)

            if article_url:
                st.link_button(
                    "🔗 Read Full Article",
                    article_url
                )

    else:
        st.error("Unable to fetch news. Please try again.")

st.divider()

st.caption("AI News Summariser — Mini Project")