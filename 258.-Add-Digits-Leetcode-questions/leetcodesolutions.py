class Solution(object):
    def addDigits(self, num):
        """
        :type num: int
        :rtype: int
        """
        index=0
        total=0 
        num_length=len(str(num))
        for index in range(num_length):
             num=str(num)
             current_num=num[index]
             current_num=int(current_num)
             total=current_num + total
            
        return total
    
number=int(input("enter a number "))
solutionclass=Solution()
total=solutionclass.addDigits(number)
if total >9:
    while total >9:
        total=solutionclass.addDigits(total)
    

print(total)

       


