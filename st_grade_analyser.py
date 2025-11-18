test_scores=[89,77,65,96,69,83,81,72,90,67]
print(test_scores)
print("Lowest score is:",min(test_scores))
print("Highest score is:",max(test_scores))
avg_score=sum(test_scores)/len(test_scores)
print("Average score is:", avg_score)
c=0
for i in test_scores:
    if i>80:
        c+=1
print("Number of students scored above 80:",c)
new_scores=[]
for i in test_scores:
    if i>avg_score:
        new_scores.append(i)
print("New list:",new_scores)
print("Sorted list is:",sorted(test_scores,reverse=True))
print("Top three scores are:",sorted(test_scores,reverse=True)[:3])


        
