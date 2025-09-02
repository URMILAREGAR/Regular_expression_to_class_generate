import re 
with open("data.txt", "r") as file:
    content = file.read()

pattern=re.compile(r"(800|900)-\d{3}-\d{4}")
# print(pattern.findall(content))
Matches=pattern.finditer(content)
for match in Matches:
    print(match.group(1))
