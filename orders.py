import logging

def execute_order(client, symbol, side, order_type, quantity, price=None):

    try:

        logging.info(f"Placing order: {symbol} {side} {order_type}")

        response = client.place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )

        print("\nOrder Response")
        print("--------------")
        print("Order ID:", response.get("orderId"))
        print("Status:", response.get("status"))
        print("Executed Qty:", response.get("executedQty"))
        print("Avg Price:", response.get("avgPrice"))

        logging.info(response)

    except Exception as e:

        logging.error(str(e))
        print("Order failed:", e)