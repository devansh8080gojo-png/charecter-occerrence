#take input from user
string=input("enter a word, sentence or paraghraph:")
#take input of a charecter
chr=input("input a letter to be checked:")
i=0
count=0
#loop will to find the occerince of charecter 
while (i <len(string)): #string operator
    if (string [i] == chr): #conditionn 1
        count=count+1 

    i=i+1
#display theh resalts
print ("the total number of times", chr, "had occurred is...", count)