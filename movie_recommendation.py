import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

#fix the df for movies details
columns_names=['user_id','item_id','rating','timestamp']
df=pd.read_csv('u.data',sep='\t',names=columns_names)
print(df.head())

#read the movie titles csv and merge them
movie_titles=pd.read_csv('Movie_Id_Titles')
print(movie_titles.head())
df=pd.merge(df,movie_titles,on='item_id')
print(df.head())

#some eda
print(df.groupby('title')['rating'].mean().sort_values(ascending=False).head(10))#see the movies with the best ratings
print(df.groupby('title')['rating'].count().sort_values(ascending=False).head(10))#see the movies with the most ratings

#do them DF's
ratings=pd.DataFrame(df.groupby('title')['rating'].mean())
ratings['num of ratings']=pd.DataFrame(df.groupby('title')['rating'].count())
print(ratings.head(10))

#see the relationship between ratings and num of them
sns.jointplot(x='rating',y='num of ratings',data=ratings,)
plt.show()

#make it pivot table
moviemat=df.pivot_table(index='user_id',columns="title",values='rating')
print(moviemat.head())

#a lot of NaN for a lot of movies,so pick two with the most ratings(Star Wars (1977) ,584,Liar Liar (1997),485 )
starwars_ratings=moviemat['Star Wars (1977)']
Liarliar_ratings=moviemat['Liar Liar (1997)']

#lets see the correlation between those movies with the others
similar_to_starwars=moviemat.corrwith(starwars_ratings)
similar_to_Liarliar=moviemat.corrwith(Liarliar_ratings)

#make them df's and clean them
corr_Liarliar=pd.DataFrame(similar_to_Liarliar,columns=["Correlation"])
corr_Liarliar.dropna(inplace=True)
corr_starwars=pd.DataFrame(similar_to_starwars,columns=['Correlation'])
corr_starwars.dropna(inplace=True)

#add the num of ratings
corr_starwars=corr_starwars.join(ratings['num of ratings'])
corr_Liarliar=corr_Liarliar.join(ratings['num of ratings'])

#remove the same movie out of the top list
corr_starwars = corr_starwars.drop(index='Star Wars (1977)', errors='ignore')
corr_Liarliar = corr_Liarliar.drop(index='Liar Liar (1997)', errors='ignore')

#to be more fair see from the joinmplot the mean number of ratings that is 100 and put it as a limit 
corr_starwars_filtered=corr_starwars[corr_starwars['num of ratings']>100].sort_values('Correlation', ascending=False)
corr_Liarliar_filtered=corr_Liarliar[corr_Liarliar['num of ratings']>100].sort_values('Correlation', ascending=False)

print("\n🎬Top similar movies with Star Wars(1977):")
print(corr_starwars_filtered.head(5))
print("\n🎭Top similar movies with Liar liar(1997):")
print(corr_Liarliar_filtered.head(5))

  
