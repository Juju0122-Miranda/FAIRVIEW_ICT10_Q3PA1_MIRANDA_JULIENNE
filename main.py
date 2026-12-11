from pyscript import display, document

def OrderSummary(e):

    document.getElementById("result").innerHTML = ""

    price = document.getElementById("price")
    quantity = document.getElementById("quantity")

    try:
        price = float(price.value)
        quantity = int(quantity.value)

        if quantity <= 0:
            display("Quantity must be at least 1.", target="result")

        else:
            total = price * quantity

            if total >= 200:
                discount = total * 0.10

            else:
                if total >= 100:
                    discount = total * 0.05
                else:
                    discount = 0

            total = total - discount

            display(f"Final Total: ₱{round(total, 2):.2f}", target="result")

    except ValueError:
        display("Please enter numbers only.", target="result")
