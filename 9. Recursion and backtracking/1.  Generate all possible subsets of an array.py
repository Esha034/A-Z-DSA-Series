def subsets(nums):
    
    res=[]
    def backtrack(index,current):
        
        if index==len(nums):
            res.append(current.copy())
            return
            
        current.append(nums[index])
        backtrack(index+1,current)

        current.pop()

        backtrack(index+1,current)
        
    backtrack(0,[])
    return res
print(subsets([1,2,3]))
