new = open('countfiles.txt', 'r')
count = int(new.read())
new.close()
if count < 10:
    count += 1
new = open('countfiles.txt', 'w')
new.write(str(count) + '\n')
new.close()
