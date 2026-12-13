class Solution:
     def threeSum(self, nums: List[int]) -> List[List[int]]:
        # List ko ascending order mein sort karein
        nums.sort()
        result = []
        n = len(nums)
        
        for i in range(n - 2):
            # Agar current number 0 se bada hai, toh aage sum kabhi 0 nahi ho sakta
            if nums[i] > 0:
                break
                
            # Duplicate first elements ko skip karein
            if i > 0 and nums[i] == nums[i - 1]:
                continue
                
            left = i + 1
            right = n - 1
            
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                
                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    result.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    
                    # Duplicate second elements ko skip karein
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                        
        return result