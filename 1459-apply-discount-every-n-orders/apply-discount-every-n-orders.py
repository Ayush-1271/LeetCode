class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.customer_count = 0
        self.price_map = {prod: price for prod, price in zip(products, prices)}

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_count += 1
        subtotal = sum(self.price_map[p] * a for p, a in zip(product, amount))
        
        if self.customer_count % self.n == 0:
            return subtotal * ((100 - self.discount) / 100)
        return float(subtotal)




# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)