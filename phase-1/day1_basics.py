n= int(input("Enter a number:"))

def analyze_numbers(n):
    even_count=0
    odd_count=0
    five_divisible=[]
    for i in range(1,n+1):
        if i%2==0:
            even_count+=1
        else:
            odd_count+=1
        if i%5==0:
            five_divisible.append(i)
    return even_count, odd_count, five_divisible

even, odd, divisible_by_five = analyze_numbers(n)
print("Even numbers count:", even)
print("Odd numbers count:", odd)
print("Numbers divisible by 5:", divisible_by_five)