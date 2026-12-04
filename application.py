import streamlit as st
import joblib
import re
model=joblib.load('sentiment_model.pkl')
tfidf=joblib.load('tf.pkl')
st.set_page_config(page_title="SocialPulse AI",page_icon="📊",layout="wide")
st.title("📊SocialPulse AI")
st.subheader("Live Social Media Sentiment Analyzer")
st.write("Analyze social media posts,tweets and reviews " "using Machine Learning")
st.divider()
st.header("📝 Enter Your Social Media Post")
user_text=st.text_area("Paste a tweet,review or social media post here:",height=150,placeholder="Example:The airline service was excellent and amazing!")
if st.button("Analyze Sentiment"):
    if user_text.strip()=="":
        st.warning("Please enter some text first.")
    else:
        cleaned_text=user_text.lower()
        cleaned_text=re.sub(r'http\S+|www\S+', ' ',cleaned_text)
        cleaned_text=re.sub(r'@\S+',' ',cleaned_text)
        cleaned_text=re.sub(r'[^a-zA-Z\s]',' ',cleaned_text)
        cleaned_text=re.sub(r'\s+',' ',cleaned_text).strip()
        from nltk.corpus import stopwords
        stop_words=set(stopwords.words('english'))
        stop_words=stop_words-{'not','no','nor'}
        words=cleaned_text.split()
        filtered_words=[word for word in words if word not in stop_words]
        cleaned_text=' '.join(filtered_words)
        vectorized_text=tfidf.transform([cleaned_text])
        prediction=model.predict(vectorized_text)
        st.subheader("📈 Sentiment Analysis Result")

        st.success(f"Predicted Sentiment: {prediction[0].upper()}")
import nltk
nltk.download('stopwords',quiet=True)