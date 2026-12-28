def main():
    basic=float(input("enter your basic salary: "))
    allowances=float(input("enter your allowances: "))
    deductions=float(input("enter your deductions: "))
    net_outcome=salary(basic,allowances,deductions)
    print(f"Net Salary: {net_outcome:.2f} AED")

def salary(basic,allowances,deductions):
    return (basic+allowances)-deductions


main()