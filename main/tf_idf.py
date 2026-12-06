from sklearn.feature_extraction.text import CountVectorizer
from sklearn.feature_extraction.text import TfidfVectorizer
import json



def main():
    with open("cleaned_data.json", "r", encoding="utf-8") as f:
        file = json.load(f)

    # vectorizer1 = CountVectorizer()
    desc_doc = [sticker.get("description") for sticker in file]

    # x = vectorizer1.fit_transform(desc_doc)
    
    #ngram_range basically tells you (min, max) no. of elements you should extract
    vectorizer = TfidfVectorizer(lowercase=True, ngram_range=(1, 2))
    
    # creates the tf_idf vectorizer using the complete list of descriptions
    tf_idf_matrix = vectorizer.fit_transform(desc_doc)
    #feature_names = vectorizer.get_feature_names_out()
    print(tf_idf_matrix, vectorizer.transform(["happy cat"]))
    
        

if __name__ == "__main__":
    main()