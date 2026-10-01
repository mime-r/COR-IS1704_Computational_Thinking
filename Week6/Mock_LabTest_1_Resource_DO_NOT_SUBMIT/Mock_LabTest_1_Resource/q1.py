# =====
# q1.py
# =====
# Name: Samuel Cheng
# Email ID: samuelcheng.2026

def get_hashtags(post_list):
    # modify the code below
    hashtag_word_list = []
    for element in post_list:
        for word in element.split(' '):
            if word[0] == "#":
                hashtag_word_list.append(word)
    return hashtag_word_list
