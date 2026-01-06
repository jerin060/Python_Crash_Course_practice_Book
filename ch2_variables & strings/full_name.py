first_name = "ada"
last_name = "lovelace"
full_name = f"{first_name} {last_name}"
print(full_name)

print(f"Hello, {full_name.title()}!")

message = f"Hello, {full_name.title()}!"
print(message)

# Adding Whitespace to Strings with Tabs or Newlines
print("python")
print("\tpython")
print("Languages:\nPython\nC\nJavaScript")
print("Languages:\n\tPython\n\tC\n\tJavaScript")

# Stripping Whitespace
fav_language = "  python  "
print(fav_language)
print(fav_language.rstrip())
print(fav_language.lstrip())
print(fav_language.strip())


#Removing Prefixes
nonstarch_url = "https://www.nonstarch.com"
print(nonstarch_url)
print(nonstarch_url.removeprefix('https://'))