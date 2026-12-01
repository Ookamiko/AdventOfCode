#!/usr/bin/python

def level1(input):
	#input = '57\n57\n55\n57\n76\n78\n57\n45\n43\n78\n43\n76\n43\n78\n57\n45\n57\n76\n43\n43\n76\n'

	table = {}

	for id in [int(x) for x in input.strip().split('\n')]:
		if (not(id) in table.keys()):
			table[id] = 0

		table[id] += 1

	sort_table = [k for k, v in sorted(table.items(), key=lambda item: item[1], reverse=True)]

	return sort_table[0] * sort_table[1] * sort_table[2]

def level2(input):
	#input = '57\n57\n55\n57\n76\n78\n57\n45\n43\n78\n43\n76\n43\n78\n57\n45\n57\n76\n43\n43\n76\n'

	table = {}

	for id in [int(x) for x in input.strip().split('\n')]:
		if (not(id) in table.keys()):
			table[id] = 0

		table[id] += 1

	sort_table = [k for k, v in sorted(table.items(), key=lambda item: item[1])]

	return sort_table[0] * sort_table[1] * sort_table[2]