import csv

with open('employee_data.csv') as csvfile:
	csv_reader = csv.DictReader(csvfile)
	line_count = 0
	for row in csv_reader:
		print(row)
		if line_count == 0:
			print(f"Columns are {', '.join(row)}")
			line_count += 1
		else:
			print(f"\t{row['name']} works in the {row['department']} department, and was born in {row['birthday month']}.")
			line_count += 1
	print(f"Processed {line_count} lines")
