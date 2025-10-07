import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm
from scipy import stats
import warnings
warnings.filterwarnings('ignore')
df=pd.read_csv('C:/Users/HP/Downloads/archive (2)/taxis_cleaned.csv')
df.head()
# converting into datetime
df['pickup']=pd.to_datetime(df['pickup'])
df['dropoff']=pd.to_datetime(df['dropoff'])
# converting duration into minutes
df['duration']=(df.dropoff-df.pickup).dt.total_seconds()/60
# filter the columns required
df=df[['passengers','payment','fare','distance','duration']]
# check the overall contribution percentage of records if its less , drop records else fillna()
df.isnull().sum()
df[df.duplicated()] 
#check distribution
df.passengers.value_counts(normalize=True)
#payment type distribution
df.payment.value_counts(normalize=True)
df=df[(df['passengers']>0)& (df['passengers']<6)]
#check outliers
sns.histplot(df['fare'],kde=True)
plt.boxplot(df['fare'])
# remove outlier 
for col in ['fare','distance','duration']:
    q1=df[col].quantile(0.25)
    q3=df[col].quantile(0.75)
    IQR=q3-q1
    lower_fence=q1-1.5*IQR
    upper_fence=q3+1.5*IQR
    df=df[(df[col]>=lower_fence)&(df[col]<=upper_fence)]

# distribution of fare amount
plt.figure(figsize=(12,5))
plt.subplot(1,2,1)
plt.title('Distribution of fare amount')
plt.hist(df[df['payment']=='credit card']['fare'],histtype='barstacked',bins=20,edgecolor='k',color='#FA643F',label='credit card')
plt.hist(df[df['payment']=='cash']['fare'],histtype='barstacked',bins=20,edgecolor='k',color='#FFBCAB',label='cash')
plt.legend()
plt.show()

plt.subplot(1,2,2)
plt.title('Distribution of trip distance')
plt.hist(df[df['payment']=='credit card']['distance'],histtype='barstacked',bins=20,edgecolor='k',color='#FA643F',label='credit card')
plt.hist(df[df['payment']=='cash']['distance'],histtype='barstacked',bins=20,edgecolor='k',color='#FFBCAB',label='cash')
plt.legend()
plt.show()

df.groupby('payment').agg({'fare':['mean','std'],'distance':['mean','std']})

# payment distribution with pie chart
plt.title('Preference of Payment Type')
plt.pie(df['payment'].value_counts(normalize=True),labels=df['payment'].value_counts().index,
        startangle=90,shadow=True,autopct='%1.1f%%',colors=['#FA643F','#FFBCAB'])
plt.show()

#  distribution
passengers=df.groupby (['payment', 'passengers'])[['passengers']].count()
passengers.rename(columns={'passengers':'count'},inplace=True)
passengers.reset_index(inplace=True)

passengers['perc']=passengers['count']/passengers['count'].sum()*100
#custom dataframe for stacked bar chart
df=pd.DataFrame(columns=['payment',1,2,3,4,5])
df['payment']=['cash','credit card']
df.iloc[0,1:]=passengers.iloc[0:5,-1]
df.iloc[1,1:]=passengers.iloc[5:,-1]
fig, ax=plt.subplots(figsize=(20,6))
df.plot(
    x='payment',
    kind='barh',
    stacked=True,
    ax=ax,
    color=['#FA643F','#FFBCAB','#CBB2B2','#F1F1F1','#FD9F9F'] 
        )
#add percentage test
for p in ax.patches:
    width=p.get_width()
    height=p.get_height()
    x,y=p.get_xy()
    ax.text(x+width/2,
        y+height/2,
        '{:.0f}%'.format(width),
        horizontalalignment='center',
        verticalalignment='center')
# use qq test to check the normal distribution
sm.qqplot(df['fare'],line='45')
plt.show()

# since it is not normally distributed hence t- test will be taken n population isnt known.
card_sample=df[df['payment']=='credit card']['fare']
cash_sample=df[df['payment']=='cash']['fare']

t_stats,p_value=stats.ttest_ind(a=card_sample,b=cash_sample,equal_var=False)
print('T statistic',t_stats,'p-value',p_value)