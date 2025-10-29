#simple_interest.py
#program to calculate simple interest
import sys

def calculate_simple_interest(principle,rate,time):
    """calculate simple interest given principle, rate, and time."""
    return (principle*rate*time)/100

if __name__=="__main__":
    print("===Simple interest calculator===")
    try:
        if len(sys.argv) == 4:
            #case1: Arguments passed (for jenkins or CLI)
            p =float(sys.argv[1])
            r =float(sys.argv[2])
            t =float(sys.argv[3])
        else:
            #case2:no arguments passed (for console use)
            p=float(input("Enter the principle amount:"))
            r=float(input("Enter the rate of interest:"))
            t=float(input("Enter the time(in years)"))
            print("===Program parameters===")
            print("Principle amount:",p)
            print("Rate of interest:",r)
            print("Time in years:",t)
            interest=calculate_simple_interest(p, r, t)
            print(f"\nSimple interest = {interest:.2f}")
    except ValueError:
            print("invalid input! please enter numeric values.")
        
            