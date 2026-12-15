from abc import ABC, abstractmethod
from datetime import datetime

# Abstract Class
class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

# Payment Class
class Payment(PaymentMethod):
    def __init__(self, payment_id, payment_mode, invoice_id):
        self.payment_id = payment_id
        self.payment_date_time = datetime.now()
        self.payment_mode = payment_mode
        self.invoice_id = invoice_id
    def pay(self, amount):
        print("\nPayment Successful!")
        print("Payment ID:", self.payment_id)
        print("Payment Mode:", self.payment_mode)
        print("Invoice ID:", self.invoice_id)
        print("Amount Paid: Rs.", amount)

# Restaurant Class
class Restaurant:
    def __init__(self, restaurant_name, address, menu, timings):
        self.restaurant_name = restaurant_name
        self.address = address
        self.menu = menu
        self.timings = timings
    def take_order(self, order):
        print("\nRestaurant received the order.")
        print("Restaurant:", self.restaurant_name)
    def prepare_food(self):
        print("Food is being prepared...")
    def get_payments(self, payment, amount):
        payment.pay(amount)
    def assign_order_to_delivery_agent(self, agent, order):
        print("Order assigned to delivery agent:", agent.da_name)

# Customer Class
class Customer:
    def __init__(self, customer_name, mobile_no, location):
        self.customer_name = customer_name
        self.mobile_no = mobile_no
        self.location = location
        self.orders = {}
    def place_order(self, restaurant, items):
        order = Order(len(self.orders) + 1, self, restaurant, items)
        self.orders[order.order_id] = order
        restaurant.take_order(order)
        print("\nOrder placed successfully!")
        return order
    def pay(self, payment):
        order = list(self.orders.values())[-1]
        order.payment = payment
        payment.pay(order.total_amount)
    def receive_order(self):
        print("\nCustomer received the food successfully!")

# Order Class
class Order:
    def __init__(self, order_id, customer, restaurant, items):
        self.order_id = order_id
        self.customer = customer
        self.restaurant = restaurant
        self.items = items
        self.payment = None
        self.status = "Pending"
        self.total_amount = sum(
            restaurant.menu[item] * quantity
            for item, quantity in items.items()
        )
    def list_of_orders(self):
        print("\nOrder ID:", self.order_id)
        print("Customer:", self.customer.customer_name)
        print("Restaurant:", self.restaurant.restaurant_name)
        print("Items:", self.items)
        print("Total Amount: Rs.", self.total_amount)
        print("Status:", self.status)

# Delivery Agent Class
class DeliveryAgent:
    def __init__(self, da_name, da_mobile_no):
        self.da_name = da_name
        self.da_mobile_no = da_mobile_no
    def pick_item(self):
        print("\nDelivery agent picked up the food.")
    def delivery(self, customer, order):
        self.pick_item()
        order.status = "Delivered"
        print("Food delivered to:", customer.location)
        customer.receive_order()

# Main Food Delivery Class
class FoodDelivery:
    def main(self):
        # Creating Restaurant Object
        restaurant = Restaurant(
            "Food Palace",
            "Hyderabad",
            {
                "Pizza": 250,
                "Burger": 120,
                "Biryani": 180
            },
            "10 AM - 10 PM"
        )
        # Creating Customer Object
        customer = Customer(
            "Harshith",
            "9876543210",
            "Hyderabad"
        )
        # Creating Delivery Agent Object
        agent = DeliveryAgent(
            "Rahul",
            "9123456780"
        )
        # Customer places order
        items = {
            "Pizza": 2,
            "Burger": 1
        }
        order = customer.place_order(restaurant, items)
        # Restaurant prepares food
        restaurant.prepare_food()
        # Creating Payment Object
        payment = Payment(
            101,
            "UPI",
            "INV101"
        )
        # Customer makes payment
        restaurant.get_payments(payment, order.total_amount)
        # Assigning delivery agent
        restaurant.assign_order_to_delivery_agent(agent, order)
        # Delivery agent delivers order
        agent.delivery(customer, order)
        # Displaying order details
        order.list_of_orders()

f=FoodDelivery()
f.main()




        