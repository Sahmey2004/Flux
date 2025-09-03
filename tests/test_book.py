from hermeslab.core.book import OrderBook

def test_best_quotes():
    ob = OrderBook(levels=5)
    ob.update('B', 100.0, 10)
    ob.update('A', 100.2, 15)
    assert ob.best_bid()[0] == 100.0
    assert ob.best_ask()[0] == 100.2
