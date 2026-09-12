print("Please make sure that the 'oto.txt' file is in the program folder and press 'enter'", end='')
k_ = input()

oto = open('oto.txt')
s = [str(x) for x in oto.readlines()]

print("Do you want to add, replace or delete?", "add/rep/del")
answer_add_del = input()
not_found_counter = 0
while answer_add_del != 'add' and answer_add_del != 'del' and answer_add_del != 'rep':
    print("Incorrect command, please enter again")
    answer_add_del = input()

if answer_add_del == 'del':
    del_ = '_del_'
elif answer_add_del == 'add':
    del_ = '_'
else:
    del_ = '_rep_with_'

if answer_add_del == 'add' or answer_add_del == 'del':
    print("Enter suffix/prefix")
    n = input()
    oto_new = open('oto' + del_ + n + '.txt', "a")

elif answer_add_del == 'rep':
    print("Needs to be replaced")
    n = input()
    print("with")
    rep = input()
    oto_new = open('oto' + del_ + rep + '.txt', "a")

print("Suffix or prefix?", "s/p")
answer_s_p = input()

while answer_s_p != 's' and answer_s_p != 'p':
    print("Incorrect command, please enter again")
    answer_s_p = input()

if answer_add_del == "add":

    if answer_s_p == "s":
        for i in range(len(s)):
            index = int(s[i].find(','))
            s[i] = s[i][0:index] + n + s[i][index:]
            print(str(i // (len(s) / 100)) + "%")
            oto_new.write(s[i])

    elif answer_s_p == "p":
        for p in range(len(s)):
            s[p] = s[p].replace("=", "=" + n)
            print(str(p // (len(s) / 100)) + "%")
            oto_new.write(s[p])
else:
    for d in range(len(s)):
        if s[d].count(n) >= 2:
            if answer_s_p == 's':
                if answer_add_del == 'del':
                    index_2 = int(s[d].find(','))
                    s[d] = s[d][0:index_2 - len(n)] + s[d][index_2:]
                    oto_new.write(s[d])
                else:
                    index_2 = int(s[d].find(','))
                    s[d] = s[d][0:index_2 - len(n)] + rep + s[d][index_2:]
                    oto_new.write(s[d])
            else:
                if answer_add_del == 'del':
                    index_3 = int(s[d].find('='))
                    s[d] = s[d] = s[d][0:index_3] + s[d][index_3 + len(n):]
                else:
                    index_3 = int(s[d].find('='))
                    s[d] = s[d] = s[d][0:index_3] + rep + s[d][index_3 + len(n):]

        elif s[d].count(n) == 1:
            if answer_add_del == 'del':
                s[d] = s[d].replace(n, '')
                print(str(d // (len(s) / 100)) + "%")
                oto_new.write(s[d])
            else:
                s[d] = s[d].replace(n, rep)
                print(str(d // (len(s) / 100)) + "%")
                oto_new.write(s[d])

        elif s[d].count(n) == 0:
            not_found_counter += 1
            oto_new.write(s[d])

print("Done!")
if not_found_counter >= 1:
    print("Suffix/prefix was not found in " + str(not_found_counter) + " lines")
else:
    print("")

o = input()
