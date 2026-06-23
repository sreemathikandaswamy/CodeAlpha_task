with open("email.txt", "r") as file:
    email_content = file.read()
with open("copy_email.txt", "w") as file:
    file.write(email_content)