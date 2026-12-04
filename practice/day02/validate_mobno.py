def is_valid_mobno(mobno):
    number = mobno.strip()
    return (
        len(mobno) == 10 and 
        mobno.isdigit() and 
        mobno[0] in ("6", "7", "8", "9")
    )

print(is_valid_mobno("9876356"))
