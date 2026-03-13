import numpy as np

np.random.seed(42)

puppies=np.array([1,0,1,1,1,1,1,1,0,0,0,0,1,1,1,1])

#Finding the propotion of puppies with blue eyes in the above array.
#storing this value in variable p

p=puppies
print("Mean",p)
print("Standard Deviation",puppies.std())
print("Varance",puppies.var)

#Using numpys random.choice to stimulate 5 draws from the puppies array.
np.random.choice(puppies,size=(1,5),replace=True)
np.random.choice(puppies,size=(1,5),replace=True).mean()

print("\nSampling Distribution with size 5\n")
sample_props=[]
for i in range(10000):
    sample=np.random.choice(puppies,5,replace=True)
    sample_props.append(sample.mean())
sample_props=np.array(sample_props)
sm=sample_props.mean()
print("Mean",sample_props.mean())
print("Standard Deviation ",sample_props.std())
print("Variance",sample_props.var())
print("\nSampling Distribution with size 20\n")
twenty_sample_probs=[]
for i in range(10000):
    sample=np.random.choice(puppies,20,replace=True)
    twenty_sample_probs.append(sample.mean())
twenty_sample_probs=np.array(twenty_sample_probs())
print("New Mean",twenty_sample_probs.mean())
print("New standard Deviation",twenty_sample_probs.std())
print("New Variance",twenty_sample_probs.var())