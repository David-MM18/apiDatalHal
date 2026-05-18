from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class LightAIProcessor:
    def __init__(self):
        # Base de conocimientos para equipos locales
        self.target_fields = {
            'product_name': ['nombre', 'articulo', 'producto', 'item', 'description', 'designacion'],
            'price': ['precio', 'costo', 'valor', 'monto', 'price', 'unitario', 'rate', 'p.v.p']
        }
        self.vectorizer = TfidfVectorizer(analyzer='char_wb', ngram_range=(2, 4))
        corpus = []
        self.labels = []
        for field, synonyms in self.target_fields.items():
            for s in synonyms:
                corpus.append(s)
                self.labels.append(field)
        self.target_vectors = self.vectorizer.fit_transform(corpus)

    def predict_mappings(self, file_columns):
        mappings = {}
        col_vectors = self.vectorizer.transform([str(c).lower() for c in file_columns])
        similarity = cosine_similarity(col_vectors, self.target_vectors)
        
        for i, col_original in enumerate(file_columns):
            best_match_idx = similarity[i].argmax()
            if similarity[i][best_match_idx] > 0.35: # Umbral de confianza
                field = self.labels[best_match_idx]
                if field not in mappings:
                    mappings[field] = col_original
        return mappings