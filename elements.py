class PairElement:
    def twoSum(self,num,target):
        lookUp = {}
        for i,num in enumerate(num):
            if target - num in lookUp:
                return(lookUp[target-num],i)
            lookUp[num] = i
value = int(input("Enter the sum for which you want to make this search:"))
print("Index1=%d,Index2=%d" % PairElement().twoSum((10,20,30,40,50,60,70),value))