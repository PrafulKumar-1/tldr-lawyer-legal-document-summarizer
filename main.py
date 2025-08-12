import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import heapq

def summarize_legal_document(document, num_sentences=5):
    """
    Summarizes a legal document using TF-IDF and cosine similarity.

    Args:
        document (str): The legal document to summarize.
        num_sentences (int): The number of sentences to include in the summary.

    Returns:
        str: A concise summary of the legal document.
    """
    nltk.download('punkt', quiet=True)
    sentences = nltk.sent_tokenize(document)

    vectorizer = TfidfVectorizer()
    sentence_vectors = vectorizer.fit_transform(sentences)

    sentence_similarity_matrix = cosine_similarity(sentence_vectors)

    sentence_scores = sentence_similarity_matrix.sum(axis=1)

    top_sentence_indices = heapq.nlargest(num_sentences, range(len(sentence_scores)), key=lambda i: sentence_scores[i])

    summary_sentences = [sentences[i] for i in sorted(top_sentence_indices)]

    summary = ' '.join(summary_sentences)

    return summary

if __name__ == '__main__':
    # Synthetic legal document
    legal_document = """
    This is a sample legal document. It outlines the terms and conditions of a service agreement.
    The agreement is between Acme Corp and John Doe. Acme Corp provides software services.
    John Doe agrees to pay for these services. The payment terms are net 30 days.
    Late payments will incur a penalty of 1% per month. This agreement is governed by the laws of the State of Delaware.
    Any disputes will be resolved through arbitration. Acme Corp is not liable for consequential damages.
    John Doe is responsible for maintaining the confidentiality of the software. This agreement is effective immediately upon signing.
    Both parties agree to the terms outlined herein. This is a legally binding agreement.
    The agreement can be terminated with 30 days written notice. Acme Corp reserves the right to modify the terms of service.
    """

    summary = summarize_legal_document(legal_document)
    print("Original Document:")
    print(legal_document)
    print("\nSummary:")
    print(summary)