

commenter = "룰루피(112.152) "

if "(" in commenter and ")" in commenter:
    writer_name, rest = commenter.rsplit("(", 1)
    writer_name = writer_name.strip()
    writer_ip = rest.replace(")", "").strip()
else:
    writer_name = commenter
    writer_ip = "IP없음"

print(writer_name)
print(writer_ip)