from hermeslab.core.book import OrderBook
from hermeslab.core.exec_sim import ExecSim

def test_taker_fill():
    ob = OrderBook()
    ob.update('B', 100.0, 10)
    ob.update('A', 100.2, 10)
    sim = ExecSim()
    f = sim.take_liquidity(0.0, 'B', 1, ob)
    assert f is not None
