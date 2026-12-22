def custom_collate(batch, pad_token_id=50256, ignore_index=-100, allowed_max_length=None):
    # Your code here
    batch_max_length = max(len(item) + 1 for item in batch)

    for item in batch:
        for i in range(batch_max_length - len(item)):
            item.append(pad_token_id)
    
    result = {}

    result['inputs'] = [item[:-1] for item in batch]
    result['targets'] = [item[1:] for item in batch]

    for item in result['targets']:
        counter = 0
        for ind in range(len(item)):
            num = item[ind]
            if num == pad_token_id:
                counter += 1
            if counter > 1:
                item[ind] = ignore_index
    
    if allowed_max_length:
        for item in result['inputs']:
            while len(item) > allowed_max_length:
                item.pop()
        for item in result['targets']:
            while len(item) > allowed_max_length:
                item.pop()
    return result

