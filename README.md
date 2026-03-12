# 📊 E-Wallet Transaction Analysis

This project aims to analyze public opinions and issues related to e-wallet services (such as DANA, OVO, GoPay, etc.) by collecting and analyzing user-generated content from multiple online platforms.

The collected data includes:
- Instagram comments
- X (Twitter) posts
- Google Play Store reviews
- Online news articles


These datasets are used to perform text preprocessing and sentiment analysis to identify common problems, complaints, and user experiences related to e-wallet transactions.

## 🎯 Project Objectives
The goals of this project are:
- Collect public opinions about e-wallet services
- Identify transaction-related issues (fraud, failed transactions, account problems)
- Analyze user sentiment toward e-wallet platforms
- Provide insights from social media and public discussions

## 🗂️ Project Structure

```
e-wallet-transaction-analysis
│
├── data
│   ├── raw                # Raw scraped data
│   └── processed          # Cleaned dataset
│
├── src                    # Data collection scripts
│   ├── scrape_instagram.py
│   ├── scrape_x.py
│   ├── scrape_googleplay.py
│   └── scrape_berita.py
│
├── utils                  # Helper scripts
│   └── excel_exporter.py
│
├── analysis               # Data analysis notebooks
│   └── sentiment_analysis.ipynb
│
├── requirements.txt       # Python dependencies
└── README.md
```

## 🔎 Data Sources
The data used in this project comes from several platforms:
### 1️⃣ Instagram
User comments collected from Instagram posts discussing e-wallet services.
### 2️⃣ X (Twitter)
Public tweets mentioning e-wallet platforms.
### 3️⃣ Google Play Store
User reviews from e-wallet mobile applications.
### 4️⃣ Online News
Articles discussing e-wallet usage, fraud cases, and digital payment trends.

## ⚙️ Installation
Clone this repository:
```
git clone https://github.com/yourusername/e-wallet-transaction-analysis.git
```
Move into the project directory:
```
cd e-wallet-transaction-analysis
```
Install required libraries:
```
pip install -r requirements.txt
```

## 🚀 How to Run Scrapers
Example: run Instagram scraper
```
python src/scrape_instagram.py <post_url> <scroll_count>
```
Example:
```
python src/scrape_instagram.py https://www.instagram.com/p/POST_ID/ 50
```
This will:
1. Open Instagram login page
2. Ask the user to login manually
3. Scrape comments from the selected post
4. Export the results to Excel

## 📈 Data Analysis
After collecting the data, the next steps include:
- Text preprocessing
- Cleaning and filtering comments
- Sentiment analysis
- Visualization of public opinion trends
These steps can be found in:
```
notebooks/Analisis_Pengguna_Dana.ipynb
```

## 🛠️ Technologies Used
This project uses several Python libraries:
- Selenium
- Webdriver Manager
- Pandas
- BeautifulSoup
- Requests
- Openpyxl
- Scikit-learn
- NLTK
- Matplotlib
- Seaborn

## 📊 Expected Insights
From the analysis, we aim to identify:
- Frequent complaints about e-wallet transactions
- Fraud or scam reports
- User satisfaction levels
- Common problems faced by users

## ⚠️ Disclaimer
This project is intended for academic and research purposes only.
All data collected comes from publicly available sources.

## 👩‍💻 Author
Created as part of a research project on digital payment systems and public sentiment analysis.