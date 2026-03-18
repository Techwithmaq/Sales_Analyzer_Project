# ------SALES ANALYZER------


# Function to load data from a file and return a list of sales records
def load_data(filename):
    data =[]

    
    with open(filename, 'r') as file:
        for line in file:
            record= line.strip().split(',')
            
            sales_record = {
                "id":int(record[0]),
                "product":record[1],
                "quantity":int(record[2]),
                "price":float(record[3]),
            }
            data.append(sales_record)
    return data

# function to calculate the total revenue from the sales data 
def calc_revenue(data):
    total_revenue=0.0
    for record in data:
        total_revenue += record['quantity'] *record['price']
    return total_revenue

# function to calculate the sales per product from the sales data
def sales_per_product(data):
    sales={}
    for record in data:
        product=record['product']
        quantity=record['quantity']
        if product in sales:
            sales[product] += quantity
        else:
            sales[product] = quantity
    return sales

# function to find the highest selling product from the sales data
def highest_selling_product(data):
    sales = sales_per_product(data)
    highest_product = max(sales, key=sales.get)
    return highest_product

# function to generate a sales report from the sales data and write it into a file name "sales_report.txt"
def generate_report(data):
    total_revenue= calc_revenue(data)
    sales= sales_per_product(data)
    highest_product= highest_selling_product(data)
    
    with open("sales_report.txt", 'w') as file:
        file.write(f"Total Revenue: ${total_revenue:.2f}\n")
        file.write("Sales per Product:\n")
        for product, quantity in sales.items():
            file.write(f"{product}: {quantity} units\n")
        file.write(f"Highest Selling Product: {highest_product}\n")


def main():

    filename = "sales.csv"

    data = load_data(filename)

    revenue = calc_revenue(data)
    sales = sales_per_product(data)
    top = highest_selling_product(data)

    generate_report(data)

    print("Sales report generated successfully!")
    
if __name__== "__main__":
    main()