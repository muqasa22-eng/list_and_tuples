
votes = ("A", "B", "A", "C", "A", "B")

a_votes = votes.count("A")
b_votes = votes.count("B")
c_votes = votes.count("C")

first_c = votes.index("C")

print("A =", a_votes)
print("B =", b_votes)
print("C =", c_votes)
print("First C at index", first_c)
