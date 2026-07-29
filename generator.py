# with open('./text.txt') as file:
#     paragraph=file.read()

#     paraCount=int(input('paragraph count :'))

#     for count in range(paraCount):
#         with open('./generator.txt','a') as write_file:
#             write_file.write(paragraph+'\n\n')

# with open('./text.txt') as file:
#     paragraph=file.read()

#     paraCount=int(input('paragraph count :'))
#     for count in range(paraCount):
#         with open('./generator.txt','a') as write_file:
#             write_file.write(paragraph+'\n\n');

# words=['apple','orange','lemon','lime','banana']
# from random import randint;
# def randomSentenceGenerator(word):
#     randomIndex=randint(0,len(words)-1)
#     return f'{words[randomIndex]} {word}'

# with open('./text.txt') as file:
#     paragraph=file.read()
#     wordLists=paragraph.split()
#     sentenceLists=list(map(randomSentenceGenerator,wordLists))

#     paraCount=int(input('paragraph count : '))
#     for count in range(paraCount):
#         with open('./generator.txt','a') as write_file:
#             write_file.write(''.join(sentenceLists)+'\n\n');

# words=['apple','orange','lemon','lime','banana']
# from random import randint
# with open('./text.txt') as file:
#     paragraph=file.read()
#     wordLists=paragraph.split()

#     def randomSentenceGenerator(word):
#         wordIndex=randint(0,len(words)-1)
#         return f'{words[wordIndex]} {word}'
    
#     sentenceLists=list(map(randomSentenceGenerator,wordLists))

#     paraCount=int(input('paragraph count :'))
#     for count in range(paraCount):
#         with open('./generator.txt','a') as write_file:
#             write_file.write(''.join(sentenceLists)+'\n\n');

# words=['apple','orange','lemon','lime','banana']
# from random import randint
# with open('./text.txt') as file:
#     paragraph=file.read()
#     wordLists=paragraph.split()

#     def randomSentenceGenerator(word):
#         wordIndex=randint(0,len(words)-1)
#         return f'{words[wordIndex]} {word}'
#     sentenceLists=list(map(randomSentenceGenerator,wordLists))

#     paraCount=int(input('paragraph count :'))
#     for count in range(paraCount):
#         with open('./generator.txt','a') as write_file:
#             write_file.write(''.join(sentenceLists)+'\n\n');

# words=['apple','orange','lemon','lime','banana']
# from random import randint
# with open('./text.txt') as file:
#     paragraph=file.read()
#     wordLists=paragraph.split()

#     def randomSentenceGenerator(word):
#         wordIndex=randint(0,len(words)-1)
#         return f'{words[wordIndex]} {word}'
#     sentenceLists=list(map(randomSentenceGenerator,wordLists))

#     paraCount=int(input('paragraph count :'))
#     for count in range(paraCount):
#         with open('./generator.txt','a') as write_file:
#             write_file.write(''.join(sentenceLists)+'\n\n');


words=['apple','orange','lemon','lime','banana']
from random import randint
with open('./text.txt') as file:
    paragraph=file.read()
    wordLists=paragraph.split()
    
    def randomSentenceGenerator(word):
        wordIndex=randint(0,len(words)-1)
        return f'{words[wordIndex]} {word}'
    sentenceGenerator=list(map(randomSentenceGenerator,wordLists))

    paraCount=int(input('paragraph count :'))
    for count in range(paraCount):
        with open('./generator.txt','a') as write_file:
            write_file.write(''.join(sentenceGenerator)+'\n\n');