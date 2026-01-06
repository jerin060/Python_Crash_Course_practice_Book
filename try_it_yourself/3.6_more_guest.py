invited_people = ['Fahim', 'Anni', 'Jui', 'Jannat','Nawmi']
print(invited_people)


print(f'\nGood Morning, {invited_people[0]} I\'m hosting a dinner at my house on my birthday on feb 6. Please visit my house.')
print(f'\nGood Morning, {invited_people[1]} I\'m hosting a dinner at my house on my birthday on feb 6. Please visit my house.')
print(f'\nGood Morning, {invited_people[2]} I\'m hosting a dinner at my house on my birthday on feb 6. Please visit my house.')
#print(f'\nGood Morning, {invited_people[3]} I\'m hosting a dinner at my house on my birthday on feb 6. Please visit my house.')

decline_invitation = 'Nawmi'
invited_people.remove(decline_invitation)
print(f'\nUnfortunately, {decline_invitation} won\'t make it.')

invited_people.append('Sadia')
print(invited_people)
print(f'\nCome to my dinner party, {invited_people[0]}.')
print(f'\nCome to my dinner party, {invited_people[1]}.')
print(f'\nCome to my dinner party, {invited_people[2]}.')
print(f'\nCome to my dinner party, {invited_people[3]}.')
print(f'\nCome to my dinner party, {invited_people[4]}.')

message = 'I found a bigger table.'
invited_people.insert(0, 'Ammu')
invited_people.insert(3, 'Mama')
invited_people.append('Mami')

print(f'\n{message} {invited_people[0]}')
print(f'\n{message} {invited_people[1]}')
print(f'\n{message} {invited_people[2]}')   
print(f'\n{message} {invited_people[3]}')
print(f'\n{message} {invited_people[4]}')
print(f'\n{message} {invited_people[5]}')
print(f'\n{message} {invited_people[6]}')
print(f'\n{message} {invited_people[7]}')

