try:
    units=int(input("Enter units: "))
    if units<0:
        raise ValueError("negative units are not allowed!!")
except ValueError as e:
    print("invalid input",e)
else:
    if units<=100:
        bill=units*5
    elif units<=200:
        bill=100*5 +(units-100)*6
    else:
        bill=100*5 + 100*6 +(units-200)*7
    print("Total bill Rs.",bill)
finally:
    print("Thank you!")
