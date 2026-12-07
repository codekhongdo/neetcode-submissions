class StockSpanner:

    def __init__(self):
        self.ds_price=[]

    def next(self, price: int) -> int:
        self.ds_price.append(price)
        n=len(self.ds_price)
        for i in range(n-1,-1,-1):
            if self.ds_price[i]>self.ds_price[n-1]:
                return n-1-i
        return n


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)