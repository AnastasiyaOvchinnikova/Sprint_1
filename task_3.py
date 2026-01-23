world_champions = {
    2002: 'Бразилия',
    2006: 'Италия',
    2010: 'Испания',
    2014: 'Германия',
    2018: 'Франция',
}

world_champions['2022'] = 'Аргентина'

for key in world_champions.keys():
    print(str(key) + ' ' + '-' + ' ' + world_champions[key])


country = 'Италия'
if country in world_champions.keys() or country in world_champions.values():
    print(country + ' cтановилась чемпионом мира по футболу в 21 веке!')
else:
    print(country + ' не выигрывала чемпионат мира по футболу в 21 веке.')

