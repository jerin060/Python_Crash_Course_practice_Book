person_name = "  Ada Lovelace  "
print(f"Original name: '{person_name}'")
print(person_name.lstrip())
print(person_name.rstrip())
print(person_name.strip())

print("Trimmed tab:", "\tAda Lovelace".lstrip())
print("Trimmed newline:", "Ada Lovelace\n".rstrip())
print(f'\nTrimmed both sides: \n"{person_name.strip()}"')
print(f'\n"{person_name}"')
