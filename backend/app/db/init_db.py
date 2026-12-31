from backend.app.db.base import Base 
from backend.app.db.session import engine 
from backend.app.models import Customer, Order, OrderItem, Product 

def create_tables()->None:
    """create all registered database tables."""
    Base.metadata.create_all(bind=engine)