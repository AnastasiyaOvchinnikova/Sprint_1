time = '1h 45m,360s,25m,30m 120s,2h 60s'
minutes = 0
time_list = time.split(',')
for t in time_list:
    time_t = t.split(' ')
    for el in time_t:
        if 'h' in el:
            el = el.replace('h', '')
            minutes += int(el) * 60
        elif 'm' in el:
            el = el.replace('m', '')
            minutes += int(el)
        else:
            el = el.replace('s', '')
            minutes += int(el) / 60
print(int(minutes))
