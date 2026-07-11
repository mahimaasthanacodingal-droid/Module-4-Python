# Phonebook dictionary (name -> number)
phonebook = {
    "Sara": "9876543210",
    "David": "9123456780",
    "Surya": "9988776655"
}

# 1) Search a contact safely
name = input("Enter a name to search: ")
print("Number:", phonebook.get(name, "Not Found"))

# 2) Delete a contact (only if it exists)
delete_name = input("Enter a name to delete: ")

if delete_name in phonebook:
    del phonebook[delete_name]
    print(delete_name, "deleted successfully.")
else:
    print("Cannot delete. Name not found.")

# 3) Print updated phonebook
print("\nUpdated phonebook:", phonebook)
