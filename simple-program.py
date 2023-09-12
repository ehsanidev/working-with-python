sequence = "Introduction to python by behrouz mansoori"
print("Length: ", len(sequence))

s1 = sequence.find("behrouz")

print("teacher: ", s1)

seq_new = sequence[:26] + "B" + sequence[27:34] + "M" + sequence[35:]
print(seq_new)

s2 = sequence[6:len(sequence)-4]
print("s2 is: ", s2)

if "ct" in sequence:
  print("ct exist")
else:
  print("ct not found")