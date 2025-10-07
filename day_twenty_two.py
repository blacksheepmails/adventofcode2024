def get_input():
    seeds = []
    with open('day_twenty_two_input.txt','r') as f:
        for line in f:
            seeds.append(int(line.strip()))
    return seeds

class secret_number:
    def __init__(self, x):
        self.x = x
        self.prices = [x % 10]
        self.changes = [None]
        self.map = {}

    def mix(self, n):
        self.x = n ^ self.x

    def prune(self):
        self.x = self.x % 16777216

    def next(self):
        self.mix(self.x*64)
        self.prune()
        self.mix(self.x/32)
        self.prune()
        self.mix(self.x*2048)
        self.prune()
        self.prices.append(self.x % 10)
        self.changes.append(self.prices[-1] - self.prices[-2])
        return self.x

    def calc_n_steps(self, n):
        for i in xrange(n):
            self.next()
        return self.x

    def create_map(self):
        for i in xrange(1, len(self.changes) - 4):
            window = tuple(self.changes[i:i+4])
            price = self.prices[i+3]
            if window not in self.map:
                self.map[window] = price
        return self.map

def day_one():
    buyers = [secret_number(seed) for seed in get_input()]
    return sum([buyer.calc_n_steps(2000) for buyer in buyers])

def day_two():
    buyers = [secret_number(seed) for seed in get_input()]
    windows = set()
    for buyer in buyers:
        buyer.calc_n_steps(2000)
        windows.update(buyer.create_map().keys())
    max_price = 0
    for window in windows:
        price = 0
        for buyer in buyers:
            if window in buyer.map:
                price += buyer.map[window]
        max_price = max([price, max_price])
    return max_price


print day_two()
