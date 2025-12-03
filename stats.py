def num_of_words(text):
    return len(text.split())

def character_count(text):
    count = {}
    
    for character in text:
        character = character.lower()
        count[character] = count.get(character, 0) + 1
    
    return count

def count_sorted(count_dic):
    count = []
    
    for char in count_dic:
        char_dic = {}
        char_dic["char"] = char
        char_dic["num"] = count_dic[char]
        count.append(char_dic)
    
    count.sort(reverse=True, key=lambda x: x["num"])

    return count