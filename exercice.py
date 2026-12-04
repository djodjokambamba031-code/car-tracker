## Used to transform text into number
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np


### cosine similarity of two vectors 
from sklearn.metrics.pairwise import cosine_similarity

##### The item lost and found
# sentences1=["I love python programming language"]

# sentence2=["I love python programming language"]

lost_items=["i lost my black HP laptop in the library",
            "I lost my samsung galaxy phone near cafeteria",
            "I lost my blue school backpack",
            "I lost my silver wristwatch in classroom",
            "I lost my black leather wallet"
            ]


found_item=["I found a dark HP laptop inside the university library",
            "I found a samsung phone near the cafeteria",
            "i found a red school bag",
            "I found a silver watch in the classroom",
            "I found a black wallet near the university gate"]



vectorizer=TfidfVectorizer()
vectors_found=vectorizer.fit_transform(found_item)

vectors_lost=vectorizer.transform(lost_items)
all_vectors_list=[vectors_found,vectors_lost]

similar_list=[]
similar=cosine_similarity(all_vectors_list[0],all_vectors_list[1])

similar_list.append(similar)
my_array=np.array(similar_list)
##Implement Ranking methods
my_rank_list=[]
my_ranking=my_array.argsort()[::-1]

print(found_item[my_ranking])
# my_rank_list.append(my_ranking)
# print(my_ranking)

##################################################################################
### Create an object from TfidVec class and calculate Cosine similarity
# vectorizer=TfidfVectorizer()
# vectors1=vectorizer.fit_transform(sentences1)
# vectors3=vectors1.toarray()

# vectors2=vectorizer.transform(sentence2)
# vectors4=vectors2.toarray()

# trans=[vectors1,vectors2]
# cos=[]

# sim=cosine_similarity(trans[0],trans[1])
# cos.append(sim)


# ### let's define our threshold

# ths=0.70

# for n in cos:
#     if n >=ths:
#         print(n)
#########################################################