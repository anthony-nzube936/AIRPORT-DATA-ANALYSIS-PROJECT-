
import matplotlib.pyplot as plt
from scipy.stats import pearsonr


students = ['collins','prince','hamid','mmonica','stephen','eugenia','hiya']
hours  = [2,4,5,7,3,1,6]
scores = [58,32,63,87,67,45,68]

def graph(x,y):
    plt.plot(x,y)
    plt.show()

def percorr(x,y):
    r,p_val = pearsonr(x,y)
    print(f"corr: {r:.2f}\np_val: {p_val:.2f}")


#call this function to see correlation
# percorr(hours,scores)

#call this function to get a grapical repressentation of the data
# graph(hours,scores) 
