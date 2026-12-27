class Solution:
    def reverse(self, x: int) -> int:
        xStr= list(str(x))
        sign= "-" if x<0 else ""
        
        if sign == "-":
            xStr= xStr[1:]
            print(xStr)
        l=0; r= len(xStr)-1
        while l<r:
            temp = xStr[l]
            temp2= xStr[r]
            xStr[l] = temp2
            xStr[r]= temp
            l +=1
            r -=1
        intmin32= list(str(2147483648))
        intmax32= intmin32
        intmax32[-1]="7"
        intmax32 = "".join(intmax32)
        intmin32=  "".join(intmin32)
        xStr= "".join(xStr)
        print(xStr)
        print(intmax32)
        print(len(xStr))
        print(len(intmax32))
        if  (sign and len(xStr) >= len(intmin32) and (xStr >intmin32)) or  ( len(xStr) >= len(intmax32) and (xStr > intmax32)) :
            return 0
            



        if sign=='-' :
            return int("-" + xStr)
       

        return int(xStr)
        
    




        

        
        