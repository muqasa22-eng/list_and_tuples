shopping = ["bread", "milk", "eggs"]

# Add rice at the end
shopping.append("rice")
print("After append:", shopping)

# Insert sugar at index 1
shopping.insert(1, "sugar")
print("After insert:", shopping)

# Remove milk
shopping.remove("milk")
print("After remove:", shopping)

# Remove last item and print it
popped = shopping.pop()

print("Popped:", popped)
print("Final list:", shopping)
