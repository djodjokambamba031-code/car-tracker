
# from nltk import word_tokenize

# with open("stop_word_eng.txt","r",encoding="utf-8") as file:
#     lines=[line.rstrip("\n") for line in file.readlines()]
    
    

# text="I am a software developper who has studied in CUEA and i would like to become develper in microsoft"

# tokens=word_tokenize(text)
# # tokens
# # si les items non voulu de tokens sont dans lines
# # print les item voulus
# my_list=[]

# for n in tokens:
#    if n in lines:
#       my_list.append(n)

# my_list_comp=[x for x in tokens if x not in lines]
# print(my_list_comp)

# from nltk.stem import PorterStemmer,WordNetLemmatizer


# porter=WordNetLemmatizer()

# Words = ["playing", "played", "plays","studying", "studies", "studied"]
# for n in Words:

#     print(porter.lemmatize(n,'v'))

# from nltk import word_tokenize,pos_tag

# text="The intelligent student is learning artificial intelligence."

# word_tokenized_v=word_tokenize(text)

# tags=pos_tag(word_tokenized_v)
# print(tags)
 

###########################################################################################
# from nltk import word_tokenize
# from nltk.probability import FreqDist
# import string

# poctuation=list(string.punctuation)

# # print(poctuation)


# with open("paragr.txt","r",encoding="utf-8") as file:
#     value=file.read()
# with open("stop_word_eng.txt","r",encoding="utf-8") as f:
#     lines=f.read().splitlines()
    


# word_tokenizes=word_tokenize(value)

# my_list=[]
# for n in word_tokenizes:
#     my_list_comp=[x for x in word_tokenizes if x not in lines]

#     my_list_comp

# cleaned_data=[z for z in my_list_comp if z not in poctuation]


# for h in cleaned_data:
#     list2=[x.lower() for x in cleaned_data]


# frequence=FreqDist(list2)
# print(frequence.most_common())
    

# # print(cleaned_data.lower())


# import nltk
# from nltk import ne_chunk,word_tokenize,pos_tag

# text="Barak obama was born in Nairobi in 1945 when the wold wide war started"

# word_toke=word_tokenize(text)

# tags=pos_tag(word_toke)
# entities=ne_chunk(tags)
# print(entities)


import nltk
from nltk import word_tokenize,sent_tokenize

positive_moods = [
    "enjoy"
    "good",
    "great",
    "nice",
    "happy",
    "awesome",
    "amazing",
    "fine",
    "cool",
    "wonderful",
    "fantastic",
    "amused",
    "calm",
    "cheerful",
    "confident",
    "content",
    "delighted",
    "determined",
    "ecstatic",
    "energetic",
    "excited",
    "grateful",
    "hopeful",
    "inspired",
    "joyful",
    "jubilant",
    "loving",
    "optimistic",
    "peaceful",
    "playful",
    "pleased",
    "proud",
    "refreshed",
    "relaxed",
    "relieved",
    "thankful",
    "blissful",
    "brave",
    "carefree",
    "elated",
    "enthusiastic",
    "euphoric",
    "fulfilled",
    "glad",
    "harmonious",
    "motivated",
    "passionate",
    "radiant",
    "satisfied",
    "serene",
    "thrilled",
]

negative_moods = [
    "bad",
    "sad",
    "mad",
    "angry",
    "awful",
    "terrible",
    "horrible",
    "upset",
    "hurt",
    "sick",
    "aggravated",
    "annoyed",
    "anxious",
    "apathetic",
    "ashamed",
    "bitter",
    "confused",
    "cranky",
    "depressed",
    "disappointed",
    "embarrassed",
    "envious",
    "exhausted",
    "frustrated",
    "furious",
    "gloomy",
    "guilty",
    "hopeless",
    "jealous",
    "lonely",
    "moody",
    "nervous",
    "overwhelmed",
    "stressed",
    "worried",
    "alienated",
    "apprehensive",
    "bored",
    "defeated",
    "desperate",
    "disgusted",
    "distressed",
    "drained",
    "fearful",
    "helpless",
    "insecure",
    "irritable",
    "miserable",
    "resentful",
    "tense",
]

with open("quest3.txt") as f:
    content_posi=f.readlines()


with open("pos_neg.txt","r",encoding="utf-8") as file:
    value=file.read()

sent_toke=sent_tokenize(value)
list3=[]
for sentences in sent_toke:
    sentences=sentences.lower()
    sentences_word_tok=word_tokenize(sentences)

    list1=[x for x in sentences_word_tok if x not in negative_moods]
    list3.extend(list1)
    print(sentences)

# for y in sent_toke:
#     l=word_tokenize(y)

# my_lis=[x for x in sent_toke if x in content_posi]
# print(l)


