try:
    st=int(input('Please enter the starting number of the range: '))
    en=int(input('Please enter the ending number of the range: '))
    
    if st>en: 
        print("The starting number should be less than or equal to the ending number.")
    else:
        even=[]    
        odd=[]
        all=[]
        
        for num in range(st,en+1):
           squ= num**2
           all.append(squ)

           if squ%2==0:
               even.append(squ)
           else:
               odd.append(squ)     
        print("\n--- Results ---")
        print(f"All square values: {all}")
        print(f"Even square values: {even}")
        print(f"Odd square values: {odd}")   

               

except ValueError:
            print("Please enter valid integers.")