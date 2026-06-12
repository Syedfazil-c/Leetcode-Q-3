nums=[1,2,3,1]
def containsDuplicate(nums):
    seen= set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False
print(containsDuplicate(nums))

