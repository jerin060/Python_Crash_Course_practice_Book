invited_people = ['Fahim', 'Anni', 'Jui', 'Jannat','Nawmi']
print(invited_people)

message = 'Sorry, i got table for only two people.'

uncomming_list = invited_people.pop()
print(f'hi dear, {uncomming_list}. {message}')
print(invited_people)

invited_people.pop()
print(f'hi dear, {uncomming_list}. {message}')
print(invited_people)

invited_people.pop()
print(f'hi dear, {uncomming_list}. {message}')
print(invited_people)

print(f'Hi {invited_people[0]}, You are still invited')
print(f'Hi {invited_people[1]}, You are still invited')

del invited_people[1]
print(invited_people)

del invited_people[0]
print(invited_people)