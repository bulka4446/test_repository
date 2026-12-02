import nltk
from nltk import pos_tag, RegexpParser
from nltk.corpus import gutenberg
nltk.download('gutenberg', quiet=True)
nltk.download('averaged_perceptron_tagger_eng', quiet=True)
nltk.download('punkt_tab', quiet=True) #подключили и скачали ресурсы

sents = gutenberg.sents('chesterton-brown.txt')[3:8] #предложения 3-7 включительно

parser = RegexpParser('NP: {<DT>?<JJ>*<NN.*>+}') #именные группы с необязательным артиклем, 0+ прилагательных и 1+ существительных

print("Найденные именные группы:")

for sent in sents: #каждое предложение
    tagged = pos_tag(sent)          #размечаем часть речи(слово, метка)
    tree = parser.parse(tagged)     #собираем парсером по правилу
    
    for subtree in tree.subtrees(filter=lambda t: t.label() == "NP"): #поиск именных групп внутри дерева
        print(" ".join(word for word, tag in subtree.leaves()))