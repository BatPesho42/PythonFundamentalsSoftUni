import re
number_of_barcodes = int(input())
pattern = r"(@{1}#+)([A-Z][a-z0-9A-Z]{4,}[A-Z])(@{1}#+)"

for _ in range(number_of_barcodes):
    barcode = input()
    match = re.search(pattern, barcode)
    if match:
        product_group = ""
        for char in match.group(2):
            if char.isdigit():
                product_group += char
        if not product_group:
            product_group = "00"
        print(f"Product group: {product_group}")
    else:
        print("Invalid barcode")