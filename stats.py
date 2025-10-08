def get_num_words(book: list)-> int: 
    num_words = len(book)
    return num_words

def get_character_count(book: str) -> dict:
    char_count = {}
    for i in book:
        try:
            char_count[i.lower()] += 1
        except KeyError:
            char_count[i.lower()]  = 1
    return char_count

def helper_func(e:dict):
    return e["num"]

def sort_dict(input_dict: dict)->dict:
    sorted_dict = []
    for i in input_dict:
        if i.isalpha():
            sorted_dict.append({"char": i , "num": input_dict[i]})
    sorted_dict.sort(reverse=True, key=helper_func)
    return sorted_dict