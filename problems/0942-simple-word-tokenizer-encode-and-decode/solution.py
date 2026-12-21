import re

def encode(text, vocab):
    tokens = re.split(r'([,.:;?_!"()\']|--|\s)', text)
    tokens = [t.strip() for t in tokens if t.strip()]
    return [vocab[t] for t in tokens]

def decode(ids, vocab):
    int_to_str = {i: s for s, i in vocab.items()}
    text = " ".join(int_to_str[i] for i in ids)
    text = re.sub(r'\s+([,.?!"()\'])', r'\1', text)
    return text