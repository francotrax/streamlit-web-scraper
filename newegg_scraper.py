import re
import streamlit as st
import pandas as pd
import requests
import traceback
from bs4 import BeautifulSoup

# Page Title
st.title("🛒 Newegg Catalog Scraper")

# Input box
url = st.text_input("Enter Newegg URL:")

if st.button("Scrape"):
    if url and re.search("newegg.com", url):

        headers = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64)"}
        try:
            # Make HTTP request and parse response
            response = requests.get(url, headers=headers)
            soup = BeautifulSoup(response.text, "html.parser")

            # Initialize empty dict
            products = []

            # Data extraction logic
            products_list = soup.find_all(class_="item-cell")

            i = 0
            while i < len(products_list):

                def get_title(product):
                    title = product.find(class_="item-title")
                    cleaned_title = ""
                    if title:
                        cleaned_title = title.get_text(strip=True)
                    else:
                        cleaned_title = "N/A"
                    return cleaned_title
                
                def get_price(product):
                    price = product.find(class_="price-current")
                    cleaned_price = ""
                    if price:
                        cleaned_price = price.get_text(strip=True)
                        if cleaned_price.endswith("–"):
                            cleaned_price = cleaned_price[:-1]
                    else:
                        cleaned_price = "N/A"
                    return cleaned_price

                product = products_list[i]

                product_data = {
                    "title": get_title(product),
                    "price": get_price(product),
                }
                products.append(product_data)
                
                i += 1

            # Display scraped data
            st.subheader("Scraped products info")
            df = pd.DataFrame(products)
            st.table(df)

        except Exception as e:
            st.error(f"Error: {e}")
            st.code(traceback.format_exc())
    else:
        st.warning("Please enter a valid Newegg URL.")