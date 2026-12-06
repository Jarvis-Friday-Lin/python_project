def main():
    print('\n'+'='*16+' Q3 六行原题输出 '+'='*16)
    records = [('alpha','Alice',5), ('beta','Bob',3), ('alpha','Carol',4),
               ('gamma','Alice',2), ('alpha','Alice',1)]
    print(records[1:4])
    print(records[::-2])
    totals = {}
    for name, _, hours in records:
        if name in totals:
            totals[name] += hours
        else:
            totals[name] = hours
    print(totals)
    info = ('alpha', [r[1] for r in records if r[0] == 'alpha'])
    info[1].append('Dave')
    print(info)
    print(list(totals.values()))
    print(sum(totals.values()))
    assert list(totals.items()) == [('alpha',10),('beta',3),('gamma',2)]
    assert sum(totals.values()) == sum(r[2] for r in records) == 15

if __name__ == '__main__':
    main()
