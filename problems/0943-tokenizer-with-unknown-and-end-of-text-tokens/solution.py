import re

def tokenize(vocab, text, mode):
    """
    vocab: dict[str, int] containing '<|unk|>' and '<|endoftext|>'
    text: str (if mode='encode') or list[int] (if mode='decode')
    mode: 'encode' or 'decode'
    """
    if mode == 'encode':
        text = re.split(r'([,.:;?_!"()\']|--|\s)', text)
        stripped = [t.strip() for t in text if t.strip()]
        return [vocab[t] if t in vocab else vocab['<|unk|>'] for t in stripped]

    if mode == 'decode':
        id_to_tokens = {v:k for k,v in vocab.items()}
        texts = ' '.join(id_to_tokens[v] for v in text)
        text = re.sub(r'\s+([,.?!"()\'])', r'\1', texts)
        return text