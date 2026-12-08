# 📊 SOCIALPULSEAI
### AI-Powered Social Media Sentiment Analysis System
## Live link to open my App
https://social-pulse-ai-by-diya.streamlit.app/
**Developed by:** Diya

---

## 1. Project Overview

**SOCIALPULSEAI** is a machine-learning-based social media sentiment analysis project designed to understand the emotions and opinions expressed in social media posts, tweets, and online reviews.

In today's digital world, millions of people share their opinions, experiences, feedback, and complaints on social media platforms every day. Understanding these opinions manually can be time-consuming.

SOCIALPULSEAI uses Natural Language Processing (NLP) and Machine Learning techniques to analyze textual content and classify it into three sentiment categories:

- 😊 **Positive:** Represents happiness, satisfaction, appreciation, or favourable opinions.
- 😐 **Neutral:** Represents information or statements without a clearly positive or negative opinion.
- 😠 **Negative:** Represents dissatisfaction, complaints, frustration, or unfavourable opinions.

The project provides an interactive Streamlit application where users can enter a social media post and receive its predicted sentiment.

---

## 2. Problem Statement

Social media platforms generate enormous amounts of textual data every day. This data contains valuable information about customer satisfaction, public opinions, brand reputation, and user experiences.

However, manually analysing such a large volume of content is difficult and time-consuming.

SOCIALPULSEAI aims to solve this problem by using machine learning to automatically identify the sentiment of textual content and help users understand opinions more efficiently.

---

## 3. Objectives of the Project

The main objectives of SOCIALPULSEAI are:

1. To analyse textual content from social media posts and tweets.
2. To identify positive, negative, and neutral opinions.
3. To apply Natural Language Processing for text preprocessing.
4. To convert text into numerical features using TF-IDF.
5. To train and evaluate machine learning classification models.
6. To develop an interactive web application using Streamlit.
7. To demonstrate how AI can support social media opinion analysis.

---

## 4. Key Features

### 1. Text-Based Sentiment Analysis
Users can enter tweets, reviews, or social media posts to analyse their sentiment.

### 2. Three-Class Sentiment Classification
The system classifies the entered text into:
- Positive
- Negative
- Neutral

### 3. Natural Language Processing
Text preprocessing helps prepare raw textual data for machine learning.

### 4. Text Cleaning
The preprocessing process includes:
- Converting text into lowercase.
- Removing URLs.
- Removing usernames.
- Removing unnecessary punctuation and numbers.
- Removing extra spaces.
- Removing common stopwords while preserving important negative words such as "not" and "no".

### 5. TF-IDF Vectorization
The system uses Term Frequency-Inverse Document Frequency (TF-IDF) to convert text into numerical features that a machine learning model can understand.

### 6. Machine Learning Classification
The project explores classification algorithms such as:
- Logistic Regression
- Multinomial Naive Bayes

### 7. Model Evaluation
The models are evaluated using classification metrics such as:
- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

### 8. Interactive Streamlit Dashboard
A simple web interface allows users to enter text and view the predicted sentiment.

### 9. Saved Machine Learning Models
The trained model and TF-IDF vectorizer are saved using Joblib and reused in the Streamlit application.

---

## 5. Importance of Sentiment Analysis in Social Media

Sentiment analysis plays an important role in understanding people's opinions and behaviour online.

**1. Brand Reputation Management**

Businesses can understand how customers feel about their products and services.

**2. Customer Feedback Analysis**

Companies can identify positive feedback and negative experiences to improve customer satisfaction.

**3. Marketing Strategies**

Organisations can understand audience reactions and make better marketing decisions.

**4. Public Opinion Understanding**

Sentiment analysis can help identify general reactions to announcements, campaigns, and trending topics.

**5. Customer Service Improvement**

Negative feedback can help organisations identify areas that require attention.

**6. Decision-Making**

Analysed opinions can provide useful insights for businesses and organisations.

---

## 6. Dataset Description

**Dataset Name:** Twitter US Airline Sentiment Dataset

**Source:** Kaggle

The project uses the Twitter US Airline Sentiment dataset, which contains tweets related to different airlines.

The dataset includes sentiment labels:

- Positive
- Negative
- Neutral

The main columns selected for this project are:

| Column | Description |
|---|---|
| text | Original tweet or textual content |
| airline_sentiment | Sentiment label associated with the tweet |
| clean_text | Preprocessed text used for modelling |

The dataset is used to train and evaluate the machine learning models.

---

## 7. Technologies and Libraries Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine learning algorithms and evaluation |
| NLTK | Natural Language Processing and stopword removal |
| TF-IDF | Text feature extraction |
| Joblib | Saving and loading trained models |
| Streamlit | Interactive web application |
| Google Colab | Model development and experimentation |
| VS Code | Application development |

---

## 8. Project Workflow

The project follows these major steps:

**Step 1: Data Collection**

Collected the Twitter US Airline Sentiment dataset from Kaggle.

**Step 2: Data Understanding**

Explored the dataset using shape, columns, data types, and sample records.

**Step 3: Data Cleaning**

Removed duplicate records and handled the selected columns required for analysis.

**Step 4: Exploratory Data Analysis (EDA)**

Analysed sentiment distribution and visualised the number of positive, negative, and neutral tweets.

**Step 5: Text Preprocessing**

Cleaned the textual data by removing URLs, usernames, punctuation, unnecessary spaces, and stopwords.

**Step 6: Feature Extraction**

Applied TF-IDF vectorization to transform text into numerical features.

**Step 7: Model Training**

Trained machine learning classification models using the prepared dataset.

**Step 8: Model Evaluation**

Compared model performance using accuracy, classification reports, and confusion matrices.

**Step 9: Model Saving**

Saved the trained Logistic Regression model and TF-IDF vectorizer using Joblib.

**Step 10: Web Application Development**

Developed an interactive Streamlit application for user-entered text sentiment prediction.

---

## 9. Machine Learning Algorithms

### Logistic Regression

Logistic Regression is a supervised machine learning classification algorithm used to predict the sentiment category of textual data.

### Multinomial Naive Bayes

Multinomial Naive Bayes is a probabilistic classification algorithm commonly used for text classification tasks.

Both algorithms were explored and evaluated to understand their performance on the sentiment dataset.

---

## 10. Project Folder Structure

```text
SOCIALPULSEAI/
│
├── application.py
│
├── sentiment_model.pkl
│
├── tfidf_vectorizer.pkl
│
└── README.md
```

**File Description:**

- `application.py` – Contains the Streamlit application code.
- `sentiment_model.pkl` – Saved trained Logistic Regression model.
- `tfidf_vectorizer.pkl` – Saved TF-IDF vectorizer.
- `README.md` – Project documentation.

---

## 11. Installation and Setup

Follow these steps to run the project locally.

### Step 1: Clone or Download the Project

Download the project folder and open it in Visual Studio Code.

### Step 2: Install Required Libraries

Open the VS Code terminal and execute:

```bash
py -m pip install streamlit pandas numpy scikit-learn joblib nltk
```

### Step 3: Download NLTK Stopwords

Run:

```python
import nltk
nltk.download('stopwords')
```

### Step 4: Check Project Files

Make sure the following files are present in the project folder:

- application.py
- sentiment_model.pkl
- tfidf_vectorizer.pkl

### Step 5: Run the Application

Execute the following command in the terminal:

```bash
py -m streamlit run application.py
```

The application will open in your web browser.

---

## 12. How to Use SOCIALPULSEAI

1. Open the SOCIALPULSEAI application.
2. Enter a tweet, review, or social media post in the text input area.
3. Click on the **Analyze Sentiment** button.
4. The machine learning model processes the entered text.
5. The application displays the predicted sentiment.

### Example Predictions

| Input Text | Expected Sentiment |
|---|---|
| The service was excellent and amazing! | Positive |
| The flight was delayed and the service was terrible. | Negative |
| My flight is scheduled for tomorrow. | Neutral |

---

## 13. Applications in Real Life

SOCIALPULSEAI demonstrates how sentiment analysis can be useful in different industries.

- **E-commerce:** Understanding customer reviews and product feedback.
- **Airlines:** Analysing passenger experiences and service feedback.
- **Banking:** Understanding customer opinions about financial services.
- **Healthcare:** Analysing feedback about healthcare services.
- **Education:** Understanding student feedback about educational institutions.
- **Marketing:** Analysing audience reactions to promotional campaigns.

---

## 14. Limitations

Although SOCIALPULSEAI demonstrates the usefulness of machine learning in sentiment analysis, it has certain limitations:

1. The current system analyses text entered manually by the user.
2. It does not automatically collect posts from social media platforms.
3. The model is trained using an airline-related Twitter dataset, so its predictions may not generalise equally well to every topic.
4. Sarcasm, slang, complex expressions, and context-dependent language may be difficult to classify correctly.
5. The system classifies sentiment into three predefined categories only.
6. Sentiment predictions are model outputs and may not always reflect the actual intention of the writer.

---

## 15. Future Scope

SOCIALPULSEAI can be enhanced with additional features in the future:

1. **Real-Time Social Media Analysis:** Integrate authorised social media APIs to analyse incoming posts.
2. **Fake News Detection:** Add a separate machine learning module to assess potentially misleading news content.
3. **Emotion Detection:** Extend classification to emotions such as happiness, anger, sadness, and excitement.
4. **Multilingual Sentiment Analysis:** Support multiple languages.
5. **Advanced NLP Models:** Explore models such as BERT for better contextual understanding.
6. **Sentiment Trend Analysis:** Visualise changes in sentiment over time.
7. **Brand Monitoring:** Analyse public feedback about different brands.
8. **Advanced Dashboard:** Add interactive charts, filters, and analytical reports.

---

## 16. Expected Outcome

The expected outcome of SOCIALPULSEAI is an interactive machine-learning-based application capable of analysing user-entered textual content and predicting whether the expressed sentiment is positive, negative, or neutral.

The project demonstrates the practical application of Python, Natural Language Processing, TF-IDF, machine learning classification, and Streamlit in solving a real-world social media analysis problem.

---

## 17. Conclusion

SOCIALPULSEAI demonstrates how Artificial Intelligence and Machine Learning can be used to understand opinions and emotions expressed through textual content.

By combining Natural Language Processing, TF-IDF feature extraction, and machine learning classification algorithms, the system provides an automated approach to sentiment identification.

Sentiment analysis can help businesses, organisations, and researchers understand public opinions, improve customer experiences, and make more informed decisions.

This project represents a practical implementation of machine learning in the field of social media intelligence.

---

## 18. Developer Information

**Project Name:** SOCIALPULSEAI

**Project Category:** Machine Learning / Natural Language Processing

**Project Domain:** Social Media Sentiment Analysis

**Developed By:** Diya

**Programming Language:** Python

**Development Tools:** Google Colab and Visual Studio Code

**Application Framework:** Streamlit

---

⭐ **SOCIALPULSEAI – Turning Social Media Opinions into Meaningful Insights.**
