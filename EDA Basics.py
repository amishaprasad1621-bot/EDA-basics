#!/usr/bin/env python
# coding: utf-8

# In[8]:


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv('House Price India.csv')
print(df.head())


# In[5]:


df.info()


# In[6]:


df.describe()


# Question 1:

# In[34]:


price_mean = df['Price'].mean()
price_median = df['Price'].median()
price_std = df['Price'].std()
print(f"Mean: {price_mean}, Median: {price_median}, Std Dev: {price_std}")


# Interpretation : The mean is significantly higher than the median, which strongly suggests the presence of very expensive properties (outliers) pulling the average upward.

# Question 2:

# In[14]:


most_common_bedrooms = df['number of bedrooms'].mode()[0]
print(f"Most common bedrooms: {most_common_bedrooms}")


# Interpretation : 3-bedrooms are the most frequently sold, indicating the market's primary target is average-sized families.

# Question 3:

# In[17]:


skewness = df['Price'].skew()
print(f"Skewness: {skewness}")


# Interpretation : A high positive skewness confirms that the price distribution is not normal (bell-shaped). The market is dominated by lower-priced homes with a "long tail" of extremely high-end luxury properties.

# Question 4:

# In[19]:


avg_price_bedrooms = df.groupby('number of bedrooms')['Price'].mean()
print(avg_price_bedrooms)


# Interpretation : Prices generally increase with the number of bedrooms up to a point, but the erratic prices for 9+ bedrooms suggest these homes are either outliers or non-standard properties.

# Question 5:

# In[23]:


df['Area of the basement'] = df['living area'] - df['Area of the basement']
correlation = df[['Area of the basement', 'Price']].corr()
print(correlation)
sns.scatterplot(data=df, x='Area of the basement', y='Price')


# Interpretation : There is a positive but relatively weak correlation. This means living area is a factor in price, but it is not the only major predictor—factors like location and quality likely carry more weight.

# Question 6:

# In[25]:


high_price = df['Price'].quantile(0.90)
low_area = df['Area of the basement'].quantile(0.10)
anomalies = df[(df['Price'] > high_price) & (df['Area of the basement'] < low_area)]
print(anomalies)


# interpretation : No houses met the criteria of "high price" AND "low area." This confirms that, in this dataset, there are no tiny, wildly expensive properties.

# Question 7:

# In[27]:


group_comparison = df.groupby(['number of floors', 'waterfront present'])['Price'].mean()
print(group_comparison)


# Interpretation : The waterfront property group is consistently more expensive across all floor counts, proving that a waterfront view is a premium feature that heavily dictates house value.

# Question 8:

# In[29]:


print(f"Min: {df['Price'].min()}, Max: {df['Price'].max()}")


# Interpretation : This indicates a very diverse market, covering everything from highly affordable starter homes to luxury estates.

# Question 9:

# In[33]:


top_zip = df.groupby('Postal Code')['Price'].mean().idxmax()
print(f"zipcode with highest avg price: {top_zip}")


# Interpretation : This specific zip code is the most exclusive or "expensive" neighborhood in the dataset.
