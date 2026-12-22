from sklearn.feature_extraction.text import CountVectorizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer
import hashlib
from pathlib import Path
import json

project_dir = Path(__file__).resolve().parent.parent
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
model = SentenceTransformer(MODEL_NAME)

def is_json(file_path):
    try:
        # opens the file_path, so information can be extracted
        with open(file_path, "r", encoding="utf-8", errors="strict") as f:
            file = json.load(f)
        return file
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError):
        return False

def save_embeddings(desc, ids, embeddings):
    emb_path = project_dir / "embeddings.json"
    saved = []
    for i in range (len(ids)):
        saved.append([ids[i], desc[i]])
        
    # dump saves to a file, dumps returns a JSON string
    saved = json.dumps(saved)
        
    with emb_path.open("w", encoding="utf-8") as f:
            json.dump({
                        "modelName" : MODEL_NAME,
                        "stamp" : hashlib.sha256(saved.encode("utf-8")).hexdigest(),
                        "ids": ids,
                        "embeddings": embeddings.tolist()
                        }, f, indent=4)
    

def saved_embeddings_match(stickers, MODEL_NAME):
    emb_path = project_dir / "embeddings.json"
    emb_data = is_json(emb_path)
    if not emb_data and not isinstance(emb_data, dict):
        return False
    
    desc_doc = [sticker.get("description") for sticker in stickers]
    id_doc = [sticker.get("id") for sticker in stickers]
    fg = []
    for i in range (len(id_doc)):
        fg.append([id_doc[i], desc_doc[i]])
    fg = json.dumps(fg)
    fg = hashlib.sha256(fg.encode("utf-8")).hexdigest()
    
    if (fg == emb_data.get("stamp") and MODEL_NAME == emb_data.get("modelName")):
        return True
    else:
        return False
        
def load_saved_embeddings():
    emb_path = project_dir / "embeddings.json"
    emb_data = is_json(emb_path)
    if not emb_data and not isinstance(emb_data, dict):
        return None
    
    return emb_data.get("embeddings")


def load_or_build_embeddings(stickers, MODEL_NAME):
    if (saved_embeddings_match(stickers, MODEL_NAME)):
        return load_saved_embeddings()
    
    desc_doc = [sticker.get("description") for sticker in stickers]
    ids = [sticker.get("id") for sticker in stickers]
    embeddings = model.encode(desc_doc)
    save_embeddings(desc_doc, ids, embeddings)
    return embeddings


def main():
    with open("cleaned_data.json", "r", encoding="utf-8") as f:
        file = json.load(f)

    # vectorizer1 = CountVectorizer()
    desc_doc = [sticker.get("description") for sticker in file]
    tags_doc = [" ".join(sticker.get("tags")) for sticker in file]

    # x = vectorizer1.fit_transform(desc_doc)
    
    #ngram_range basically tells you (min, max) no. of elements you should extract
    
    
    # creates the tf_idf vectorizer using the complete list of descriptions
    
    
    ipt = input("Enter a message: ")
    
    vectorizer = CountVectorizer(lowercase=True, ngram_range=(1, 2))
    count_matrix = vectorizer.fit_transform(tags_doc)
    ipt_vec = vectorizer.transform([ipt])
    
    scores = cosine_similarity(ipt_vec, count_matrix)
    top_indices = scores[0].argsort()[::-1][:5]
    
    print("Using Keyword Matching:")
    for index in top_indices:
        print(file[index]["id"], scores[0][index])
        
        
        
        

    vectorizer = TfidfVectorizer(lowercase=True, ngram_range=(1, 2))
    tf_idf_matrix = vectorizer.fit_transform(desc_doc)
    ipt_vec = vectorizer.transform([ipt])
    
    scores = cosine_similarity(ipt_vec, tf_idf_matrix)
    top_indices = scores[0].argsort()[::-1][:5]

    print("Using TF-IDF:")
    for index in top_indices:
        print(file[index]["id"], scores[0][index])
        
        
        
        
        
        
    sticker_embeddings = load_or_build_embeddings(file, MODEL_NAME)
    message_embedding = model.encode([ipt])
    
    scores = cosine_similarity(message_embedding, sticker_embeddings)
    top_indices = scores[0].argsort()[::-1][:5]
    
    print("Using Sentence Transformers:")
    for index in top_indices: 
        print(file[index]["id"], scores[0][index])
        


if __name__ == "__main__":
    main()
