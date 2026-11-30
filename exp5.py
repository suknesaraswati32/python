import matplotlib.pyplot as plt
languages=["Java","python","php","c++"]
popularity=[30,40,20,10]
plt.pie(popularity,labels=languages,autopct="%1.1f%%")
plt.title("programming language pie chart")
plt.show()
