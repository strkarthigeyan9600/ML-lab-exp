import csv

data = [
    ['Sunny', 'Warm', 'Normal', 'Strong', 'Warm', 'Same', 'Yes'],
    ['Sunny', 'Warm', 'High', 'Strong', 'Warm', 'Same', 'Yes'],
    ['Rainy', 'Cold', 'High', 'Strong', 'Warm', 'Change', 'No'],
    ['Sunny', 'Warm', 'High', 'Strong', 'Cool', 'Change', 'Yes']
]

print("Training Data:")
for row in data:
    print(row)

num_attributes = len(data[0]) - 1

S = ['0'] * num_attributes
G = [['?'] * num_attributes]

for i in range(len(data)):
    if data[i][-1] == 'Yes':
        for j in range(num_attributes):
            if S[j] == '0':
                S[j] = data[i][j]
            elif S[j] != data[i][j]:
                S[j] = '?'

        G = [g for g in G if all(g[k] == '?' or g[k] == S[k] for k in range(num_attributes))]

    elif data[i][-1] == 'No':
        new_G = []
        for j in range(num_attributes):
            if S[j] != data[i][j]:
                temp = ['?'] * num_attributes
                temp[j] = S[j]
                new_G.append(temp)
        G = new_G

print("\nFinal Specific Hypothesis:")
print(S)

print("\nFinal General Hypothesis:")
print(G)

