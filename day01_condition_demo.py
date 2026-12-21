print("===if ===")
token = "token1";

if token is not None and token.strip() != "":
    print(f"Valid token: '{token}'")
else:
    print(f"Invalid token: '{token}'")
print("===================================================================")

print("===if elif else demo===")
status = 201

if status >=200 and status < 300:
    print(f"Success: {status}")
elif status >= 400 and status < 500:
    print(f"Client error: {status}")
else:
    print(f"Other status: {status}")

print("===================================================================")

print("===conditional if demo===")
status = 400
a = "Success" if status == 200 else "Error"

print(f"Status: {status}, Result: {a}")

print("===================================================================")

print("===for if else demo===")
rawToken = ["token1", "token2", "token3", "", " ", "token4",None]

for token in rawToken:
    if token is not None and token.strip() != "":
        print(f"Valid token: '{token}'")
    else:
        print(f"Invalid token: '{token}'")
print("===================================================================")
print("===for else demo===")
newToken = [];
for token in newToken:
    if token is not None and token.strip() != "":
        print(f"Valid token: '{token}'")
else:
    print("No tokens found")
print("===================================================================")

