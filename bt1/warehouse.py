from database import Base
from sqlalchemy import Integer,String,Column
from sqlalchemy.orm import relationship
class Warehouse(Base):
    __tablename__ = "warehouses"
    id = Column(Integer,primary_key=True,index=True)
    warehouse_name = Column(String(60))
    location = Column(String(200))
    package=relationship("Package" , back_populates="warehouse")
