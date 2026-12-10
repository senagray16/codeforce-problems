n = int(input())
ans = (n//100)
ans1 = n%100
ans2 = ans1//20
ans3 = ans1%20
ans4 = ans3//10
ans5 = ans3%10
ans6 = ans5//5
ans7 = ans5%5

total = ans + ans2 + ans4 + ans6 + ans7
print(total)