print('welcome to the movie rating progrem! please enter your ratings (1-5). type -1 to finish.')
valid_ratings = 0
low_rate = 0
medium_rate = 0
high_rate = 0
while True:
    rating = int(input('Enter rating: '))
    if rating == -1:
        break
    if not 1 <= int(rating) <= 5:
        print('invalid rating')
        continue
    if rating <= 2:
        low_rate += 1
        continue
    elif rating == 3:
        medium_rate += 1
        continue
    elif rating in [4, 5]:
        high_rate += 1
        continue
valid = low_rate + medium_rate + high_rate
print(f"valid ratings: {valid}")
print(f"low (1-2): {low_rate}")
print(f"medium (3): {medium_rate}")
print(f"high (4-5): {high_rate}")