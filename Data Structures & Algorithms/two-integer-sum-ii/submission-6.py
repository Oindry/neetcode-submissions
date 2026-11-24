class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        #This dictionary will hold value-> index+1, 
        #Therefore when we find a value that is here and added to the current value we are working with gives us target, we can then reply with this one index and the current integer's index
        hash=defaultdict(int)

        for i, val in enumerate(numbers):
            remain= target-val
            if remain in hash:
                return [hash[remain], i+1]
            hash[val]=i+1


       
        