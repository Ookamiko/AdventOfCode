#!/usr/bin/python

def level1(input):
	#input = "vvvvvv\n"

	ruban = ['r', 'o', 'y', 'g', 'b', 'v']
	pos = 0
	travel = 0

	for next_waypoint in input.strip():
		new_pos = ruban.index(next_waypoint)

		if (new_pos > pos):
			travel += new_pos - pos
		else:
			travel += (len(ruban) - pos) + new_pos

		pos = new_pos

	return travel

def level2(input):
	#input = "roygbvroygbvroygbv\n"

	program = [x for x in input.strip()]

	ruban = ['r', 'o', 'y', 'g', 'b', 'v']
	pos = 0
	travel = 0

	while len(program) > 0:

		color = ruban[pos]

		if (color in program):
			travel += program.count(color) * 6
			program = [x for x in program if x != color]
		else:
			new_pos = (pos + len(ruban) - 1) % len(ruban)
			while not(ruban[new_pos] in program) and new_pos > 0:
				new_pos -= 1

			if new_pos == 0:
				return "Error"

			program.remove(ruban[new_pos])

			if (new_pos > pos):
				travel += new_pos - pos
			else:
				travel += (len(ruban) - pos) + new_pos

			pos = new_pos

	return travel