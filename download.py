# from urllib.request import urlretrieve
# link=input('image download link : ')

# fileName=input('file name :')

# urlretrieve(link,'image/'+fileName+'.jpg')

# from urllib.request import urlretrieve

# link=input('image link : ')

# fileName=input('file name :')

# urlretrieve(link,'image/'+fileName+'.jpg')

from urllib.request import urlretrieve

link=input('image link : ')
fileName=input('file name : ')

urlretrieve(link,'image/'+fileName+'.jpg')
