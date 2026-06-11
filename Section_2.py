    # Section 2 — Exception Handling (8 Marks)

# Q4. Create class AgeVerification: (4 Marks)
# • Method set_age(age):
# fi If age < 0 : raise ValueError
# fi If age < 18 : raise custom UnderAgeError
# fi If age > 100 : raise custom InvalidAgeError
# fi Else : print 'Valid age!'
# Handle all exceptions with finally block

class UnderAgeError:
    pass

class InvalidAgeError:
    pass 

class AgeVerification:
    def set_age(self,age):
        try:
            if age <0:
                raise ValueError("Age cannot be nagative")
            elif age<18:
                raise UnderAgeError("Age is under 18")    
            elif age>100:
                raise InvalidAgeError("Age is not correct")
            else:
                print("Valid Age!")
           
        except ValueError as e:
            print(f"ValueError ,{e}\n")
        except UnderAgeError as e:
            print(f"UnderAgeError ,{e}\n")
        except InvalidAgeError as e:
            print(f"InvalidAgeError,{e}\n")
        finally :
            print(f"Age verification is attempted {age}")

A=AgeVerification()
A.set_age(-15)


# Q5. Create a Login System: (4 Marks)
# • Private variable __password = 'python@123'
# • Private variable __attempts = 3
# • Method login(password):
# fi Wrong password: attempts -= 1, show remaining
# fi If attempts == 0: raise AccountLockedError


