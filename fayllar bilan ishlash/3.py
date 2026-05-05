with open("numbers.txt", "r") as file:
    nums = list(map(int, file.read().split()))

print("Sonlar:", nums)
print("Eng katta son:", max(nums))
print("Eng kichik son:", min(nums))
print("Yig'indisi:", sum(nums))
print("O'rtacha qiymat:", sum(nums) / len(nums))