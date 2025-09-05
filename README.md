# Sentiment Analysis on Hotel Reviews  
### Scraping & Machine Learning Project
I scraped real hotel reviews from TripAdvisor and built a Naive Bayes model to predict their sentiment.
This project was done during my internship at Hotel Bella Vista in Corfu as a personal project.  
The main goal was to do sentiment analysis on hotel reviews using Machine Learning.  


### What I did
- Trained and tested a Naive Bayes classifier on a Kaggle dataset of TripAdvisor hotel reviews (20k reviews, each with rating 1–5).  
- Converted ratings into 3 classes:  
  - Negative -> 1–2  
  - Neutral -> 3  
  - Positive -> 4–5  
- Used Laplace smoothing in training.  
- Results on Kaggle dataset:  
  - Training accuracy: 87.56%  
  - Test accuracy: 83.12%  
  - Precision/Recall/F1: strong for positive, weaker for neutral.  

### Real-world test  
Later I scraped the first page of reviews from my hotel (TripAdvisor) and ran the trained model on them.  
The model worked quite well — for example:  

For this review model predicted positive and was correct.
![Positive review prediction example](PositiveExample.png)

For this review model predicted negative and was correct.
![Negative review prediction example](NegativeExample.png)

(In the Colab notebook you can see predictions for all scraped reviews.)  

### Files in repo
- scraping_trip_advisor.py -> scraper with BeautifulSoup + Selenium  
- data_preprocessing.ipynb -> preprocessing Kaggle dataset, splitting into train/test  
- Naive_Bayes_Hotel_Reviews.ipynb -> Naive Bayes implementation, training/testing, running on scraped data  
- tripadvisor_reviews.csv -> scraped reviews from trip advisor site 
- stopwords.txt -> for building vocabulary for NB that is meaningful (used in Naive_Bayes_Hotel_Reviews.ipynb)
- tripadvisor_predictions.csv -> outcomes of predictions for reviews scraped from tripadvisor
(https://www.tripadvisor.com/Hotel_Review-g776025-d549052-Reviews-Bella_Vista_Hotel_Studios-Benitses_Corfu_Ionian_Islands.html)

Before running notebooks, put the dataset in Google Drive and update absolute paths.

### Tools & Libraries  
- Python  
- Pandas
- PyTorch  
- NLTK (stopwords, stemming)  
- Scikit-learn (metrics)  
- Selenium, BeautifulSoup  


### Future work  
I want to extend this project with Transformers to make it more powerful and also to learn how to implement transformer models for sentiment analysis.  
