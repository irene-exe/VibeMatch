from sklearn.feature_extraction.text import CountVectorizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import json



def main():
    with open("cleaned_data.json", "r", encoding="utf-8") as f:
        file = json.load(f)

    # vectorizer1 = CountVectorizer()
    desc_doc = [sticker.get("description") for sticker in file]
    tags_doc = [" ".join(sticker.get("tags")) for sticker in file]

    # x = vectorizer1.fit_transform(desc_doc)
    
    #ngram_range basically tells you (min, max) no. of elements you should extract
    
    
    # creates the tf_idf vectorizer using the complete list of descriptions
    
    
    selection = int(input("Select method: 1. Keyword, 2. TD-IDF: "))
    ipt = input("Enter a message: ")
    
    if selection == 1:
        vectorizer = CountVectorizer(lowercase=True, ngram_range=(1, 2))
        count_matrix = vectorizer.fit_transform(tags_doc)
        ipt_vec = vectorizer.transform([ipt])
        
        scores = cosine_similarity(ipt_vec, count_matrix)
        top_indices = scores[0].argsort()[::-1][:5]
        
        for index in top_indices:
            
            print(file[index]["id"], scores[0][index])
        
    elif selection == 2:
        vectorizer = TfidfVectorizer(lowercase=True, ngram_range=(1, 2))
        tf_idf_matrix = vectorizer.fit_transform(desc_doc)
        ipt_vec = vectorizer.transform([ipt])
        
        scores = cosine_similarity(ipt_vec, tf_idf_matrix)
        top_indices = scores[0].argsort()[::-1][:5]

        for index in top_indices:
            print(file[index]["id"], scores[0][index])


if __name__ == "__main__":
    main()
